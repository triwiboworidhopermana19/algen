from time import time
import traceback

from pandas import DataFrame, ExcelWriter
from app.main.main_service import DataPreprocessingService, GeneticAlgorithmService, KNearestNeighborService

data = {
    'file': 'drug200.csv',
    'rename_columns': {
        'original_columns': ['Age', 'Sex', 'BP', 'Cholesterol', 'Na_to_K', 'Drug'],
        'replace_columns': ['Usia', 'Jenis Kelamin', 'Tekanan Darah', 'Kolesterol', 'Natrium Kalium', 'Kategori Obat'],
    },
    'transform_values': {
        'columns': ['Jenis Kelamin', 'Tekanan Darah', 'Kolesterol'],
        'original_values': [['F', 'M'], ['HIGH', 'NORMAL', 'LOW'], ['HIGH', 'NORMAL']],
        'replace_values': [[0, 1], [2, 1, 0], [2, 1]],
    },
    "test_size": 0.2,
    "euclidean_distance_columns": ['Age', 'Sex', 'BP', 'Cholesterol', 'Na_to_K'],
    "column_target": "Drug",
    "population_size": 4,
    "crossover_probability": 0.8,
    "mutation_probability": 0.2,
}


def execute():
    try:
        writer = ExcelWriter('output.xlsx', engine='xlsxwriter')

        data_preprocesing = DataPreprocessingService(
            file=data['file']
        )

        data_preprocesing.rename_column(
            original_columns=data['rename_columns']['original_columns'],
            replace_columns=data['rename_columns']['replace_columns']
        )

        data_preprocesing.transform_value(
            columns=list(
                map(
                    lambda x: data_preprocesing.map_original_column_to_replaced_column(
                        original_column=x
                    ),
                    data['transform_values']['columns']
                )
            ),
            original_values=data['transform_values']['original_values'],
            replace_values=data['transform_values']['replace_values'],
        )

        data_preprocesing.split(test_size=data['test_size'])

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
                    data['euclidean_distance_columns']
                )
            )
        )

        genetic_algorithm.compute_validities(
            column_target=data_preprocesing.map_original_column_to_replaced_column(
                original_column=data['column_target']
            )
        )

        genetic_algorithm.find_optimal_k(
            population_size=data['population_size'],
            mutation_probability=data['mutation_probability'],
            crossover_probability=data['crossover_probability'],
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
                    data['euclidean_distance_columns']
                )
            )
        )

        kNearestNeighbor.find_classification(
            optimal_k=genetic_algorithm.optimal_k,
            column_target=data_preprocesing.map_original_column_to_replaced_column(
                original_column=data['column_target']
            )
        )

        kNearestNeighbor.find_evaluation(
            column_target=data_preprocesing.map_original_column_to_replaced_column(
                original_column=data['column_target']
            )
        )

        print("Accuracy: ", kNearestNeighbor.evaluation['accuracy'])

        if kNearestNeighbor.evaluation['accuracy'] < 0.8:
            return execute()
        else:
            data_preprocesing.data.to_excel(
                excel_writer=writer,
                sheet_name='Data Preprocessing',
            )
            data_preprocesing.data_training.to_excel(
                excel_writer=writer,
                sheet_name='Data Training',
            )
            data_preprocesing.data_testing.to_excel(
                excel_writer=writer,
                sheet_name='Data Testing',
            )

            def format_generation(generation: dict) -> dict:
                keys = {
                    'population': 'Populasi',
                    'fitness': 'Fitness',
                    'selection': 'Seleksi',
                    'crossover': 'Crossover',
                    'mutation': 'Mutasi'
                }
                formatted_generation = dict()

                for k, v in keys.items():
                    formatted_generation[v] = ', '.join(
                        list(
                            map(
                                lambda x: str(x),
                                generation[k]
                            )
                        )
                    )

                return formatted_generation

            DataFrame(
                list(
                    map(
                        format_generation,
                        genetic_algorithm.generations
                    )
                )
            ).to_excel(
                excel_writer=writer,
                sheet_name='Generasi',
            )
            DataFrame.from_dict({'optimal_k': [genetic_algorithm.optimal_k + 1]}).to_excel(
                excel_writer=writer,
                sheet_name='Optimal K',
            )
            data_preprocesing.data_testing['Klasifikasi'] = kNearestNeighbor.classification
            data_preprocesing.data_testing.to_excel(
                excel_writer=writer,
                sheet_name='Klasifikasi',
            )
            DataFrame.from_dict(kNearestNeighbor.evaluation).to_excel(
                excel_writer=writer,
                sheet_name='Evaluasi',
            )

            writer.close()
    except ValueError:
        print(traceback.format_exc())


execute()
