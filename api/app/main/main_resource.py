from json import loads
from re import U
from typing_extensions import Self
from flask import request
from flask_restful import Resource
import numpy as np
from pandas import DataFrame
from app.main.main_service import DataPreprocessingService, GeneticAlgorithmService, KNearestNeighborService
from werkzeug.exceptions import UnprocessableEntity
from time import time


class MainResource(Resource):
    def __init__(self) -> None:
        super().__init__()

    def post(self: Self):
        try:
            start_time = time()

            data_preprocesing = DataPreprocessingService(
                file=request.files.get('file')
            )

            if 'rename_columns' in request.form:
                rename_columns = loads(request.form.get('rename_columns'))

                data_preprocesing.rename_column(
                    original_columns=rename_columns.get('original_columns'),
                    replace_columns=rename_columns.get('replace_columns')
                )

            if 'transform_values' in request.form:
                trasnsofrm_values = loads(request.form.get('transform_values'))

                data_preprocesing.transform_value(
                    columns=list(
                        map(
                            lambda x: data_preprocesing.map_original_column_to_replaced_column(
                                original_column=x
                            ),
                            trasnsofrm_values['columns']
                        )
                    ),
                    original_values=trasnsofrm_values['original_values'],
                    replace_values=trasnsofrm_values['replace_values'],
                )

            data_preprocesing.split(test_size=request.form.get('test_size'))

            genetic_algorithm = GeneticAlgorithmService(
                data=data_preprocesing.data,
                data_training=data_preprocesing.data_training,
                data_testing=data_preprocesing.data_testing,
                training_indices=data_preprocesing.training_indices,
                testing_indices=data_preprocesing.testing_indices
            )

            genetic_algorithm.compute_euclidean_distance(
                columns=list(
                    map(
                        lambda x: data_preprocesing.map_original_column_to_replaced_column(
                            original_column=x
                        ),
                        request.form.getlist('euclidean_distance_columns[]')
                    )
                )
            )

            genetic_algorithm.compute_validities(
                column_target=data_preprocesing.map_original_column_to_replaced_column(
                    original_column=request.form.get('column_target')
                )
            )

            genetic_algorithm.find_optimal_k(
                population_size=request.form.get('population_size'),
                mutation_probability=request.form.get('mutation_probability'),
                crossover_probability=request.form.get(
                    'crossover_probability'
                ),
            )

            kNearestNeighbor = KNearestNeighborService(
                data_training=data_preprocesing.data_training,
                data_testing=data_preprocesing.data_testing,
            )

            kNearestNeighbor.compute_euclidean_distance(
                columns=list(
                    map(
                        lambda x: data_preprocesing.map_original_column_to_replaced_column(
                            original_column=x
                        ),
                        request.form.getlist('euclidean_distance_columns[]')
                    )
                )
            )

            kNearestNeighbor.find_classification(
                optimal_k=genetic_algorithm.optimal_k,
                column_target=data_preprocesing.map_original_column_to_replaced_column(
                    original_column=request.form.get('column_target')
                )
            )

            classification_result = data_preprocesing.data_testing
            classification_result['classification'] = kNearestNeighbor.classification

            kNearestNeighbor.find_evaluation(
                column_target=data_preprocesing.map_original_column_to_replaced_column(
                    original_column=request.form.get('column_target')
                )
            )

            if 'new_data_testing' in request.form or 'new_data_testing[]' in request.form:
                new_data_testing = list()

                request_new_data_testing = request.form.getlist(
                    'new_data_testing[]')

                for index in range(len(request_new_data_testing)):

                    if "." not in request_new_data_testing[index]:
                        new_data_testing.append(
                            int(request_new_data_testing[index]))
                    else:
                        new_data_testing.append(
                            float(request_new_data_testing[index]))

                np_array_new_data_testing = np.array([new_data_testing])

                new_euclidean_distance = kNearestNeighbor.compute_new_euclidean_distance(
                    columns=list(
                        map(
                            lambda x: data_preprocesing.map_original_column_to_replaced_column(
                                original_column=x
                            ),
                            request.form.getlist(
                                'euclidean_distance_columns[]')
                        )
                    ),
                    data_testing=np_array_new_data_testing
                )

                result_new_classification = kNearestNeighbor.find_new_classification(
                    optimal_k=genetic_algorithm.optimal_k,
                    column_target=data_preprocesing.map_original_column_to_replaced_column(
                        original_column=request.form.get('column_target')
                    ),
                    euclidean_distance=new_euclidean_distance
                )

                new_classification = dict()

                column_names = data_preprocesing.get_columns_name()

                column_names.remove(
                    data_preprocesing.map_original_column_to_replaced_column(
                        original_column=request.form.get('column_target')
                    )
                )

                for index in range(len(column_names)):
                    new_classification[column_names[index]
                                       ] = new_data_testing[index]

                new_classification['Hasil Klasifikasi'] = result_new_classification[0]

            end_time = time()

            return {
                'data_preprocessing': data_preprocesing.data.to_dict(),
                'data_training': data_preprocesing.data_training.to_dict(),
                'data_testing': data_preprocesing.data_testing.to_dict(),
                'generations': genetic_algorithm.generations,
                'optimal_k': genetic_algorithm.optimal_k,
                'classification': classification_result.to_dict(),
                'new_classification': new_classification,
                'evaluation': kNearestNeighbor.evaluation,
                'execution_time': end_time - start_time,
            }

        except ValueError as err:
            print(err)
            raise UnprocessableEntity(str(err))
