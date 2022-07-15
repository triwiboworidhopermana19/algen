
from collections import Counter
from heapq import nsmallest
from typing import Any, List
from typing_extensions import Self
from numpy import binary_repr, ndarray
from numpy.random import rand, randint
from pandas import DataFrame, Series, read_csv
from scipy.spatial.distance import pdist, squareform, cdist
from sklearn.metrics import classification_report
from sklearn.model_selection import train_test_split
from werkzeug.datastructures import FileStorage
from ast import literal_eval


class DataPreprocessingService:
    def __init__(self: Self, file: Any) -> None:
        self._data: DataFrame = read_csv(file)
        self._training_indices: ndarray | None = None
        self._testing_indices: ndarray | None = None
        self._data_training: Series | None = None
        self._data_testing: Series | None = None
        self._replaced_column: dict = dict()

    @property
    def data(self: Self) -> DataFrame:
        return self._data

    @property
    def training_indices(self: Self) -> ndarray:
        return self._training_indices

    @property
    def testing_indices(self: Self) -> ndarray:
        return self._testing_indices

    @property
    def data_training(self: Self) -> Series:
        return self._data_training

    @property
    def data_testing(self: Self) -> Series:
        return self._data_testing

    @property
    def has_replaced_column(self: Self) -> bool:
        return False if not self._replaced_column else True

    @property
    def replaced_column(self: Self) -> dict:
        return self._replaced_column

    def rename_column(self: Self, original_columns: List[str], replace_columns: List[str]) -> None:
        columns = dict()

        for index in range(len(original_columns)):
            original_column = original_columns[index]
            replace_column = replace_columns[index]
            columns[original_column] = replace_column
            self._replaced_column[original_column] = replace_column

        self._data = self._data.rename(columns=columns)

    def get_columns_name(self: Self):
        return self._data.columns.values.tolist();

    def transform_value(self: Self, columns: List[str], original_values: List[Any], replace_values: List[Any]) -> None:
        if len(columns) != len(original_values) or len(columns) != len(replace_values) or len(original_values) != len(replace_values):
            raise ValueError("Columns and values must have a same length")

        for index in range(len(columns)):
            column = self.map_original_column_to_replaced_column(
                original_column=columns[index]
            )

            self._data[column] = self._data[column].replace(
                original_values[index],
                list(
                    map(
                        lambda x: literal_eval(x) if isinstance(x, str) else x,
                        replace_values[index]
                    )
                ),
            )

    def split(self: Self, test_size: Any) -> None:
        all_indices = range(len(self._data))

        self._training_indices, self._testing_indices = train_test_split(
            all_indices,
            test_size=literal_eval(test_size) if isinstance(
                test_size,
                str
            ) else test_size,
        )

        self._data_training = self._data.iloc[self._training_indices, :]
        self._data_testing = self._data.iloc[self._testing_indices, :]

    def map_original_column_to_replaced_column(self: Self, original_column: str) -> str:
        return self._replaced_column[original_column] if self.has_replaced_column and original_column in self._replaced_column else original_column


class GeneticAlgorithmService:
    def __init__(self: Self, data: DataFrame, data_training: Series, data_testing: Series, training_indices: ndarray, testing_indices: ndarray) -> None:
        self._data = data
        self._data_training = data_training
        self._data_testing = data_testing
        self._training_indices = training_indices
        self._testing_indices = testing_indices
        self._euclidean_distances: ndarray | None = None
        self._validites: DataFrame | None = None
        self._generations = list()
        self._optimal_k: int | float | None = None

    @property
    def validities(self: Self) -> DataFrame:
        return self._validites

    @property
    def generations(self: Self) -> list:
        return self._generations

    @property
    def optimal_k(self: Self) -> Any:
        return self._optimal_k

    def compute_euclidean_distance(self: Self, columns: List[str]) -> None:
        self._euclidean_distances = squareform(
            pdist(
                self._data_training[columns].values,
                metric='euclidean'
            )
        )

    def compute_validities(self: Self, column_target: str) -> None:
        validity = dict()

        for column, row in DataFrame(self._euclidean_distances).iteritems():
            k = 0
            n = 1
            values = list()

            for index, value in row.items():
                if (value == 0.0):
                    target_value = self._data.iloc[index][column_target]

            for index, _ in row.items():
                actual_value = self._data.iloc[index][column_target]

                if target_value == actual_value:
                    k += 1

                values.append(k / n)

                n += 1

            validity[column] = values

        self._validites = DataFrame.from_dict(validity)

    def find_optimal_k(self: Self, population_size: Any, mutation_probability: Any, crossover_probability: Any) -> None:
        fitness = self.__find_fitness()
        global_maximum = self.__find_global_max(fitness=fitness)
        population = self.__initialize_population(
            fitness=fitness,
            population_size=literal_eval(population_size) if isinstance(
                population_size,
                str
            ) else population_size
        )

        while True:
            selection = self.__selection(population=population)
            crossover = self.__crossover(
                crossover_probability=literal_eval(crossover_probability) if isinstance(
                    crossover_probability,
                    str
                ) else crossover_probability,
                selection=selection
            )
            mutation = self.__mutation(
                children_list=crossover,
                mutation_probability=literal_eval(mutation_probability) if isinstance(
                    mutation_probability,
                    str
                ) else mutation_probability
            )

            local_maximum = self.__find_local_max(
                children_list=list(map(lambda x: int(x, 2), mutation)),
                fitness=fitness
            )

            if local_maximum >= global_maximum:
                fitness_max = 0

                for index in range(len(mutation)):
                    fitness_value = fitness.iloc[int(mutation[index], 2)]

                    if fitness_value > fitness_max:
                        fitness_max = fitness_value
                        self._optimal_k = int(mutation[index], 2)
                break

            population = self.__next_population(
                fitness=fitness,
                parent=selection.index.values.tolist(),
                child=list(map(lambda x: int(x, 2), mutation))
            )

    def __find_fitness(self: Self) -> Series:
        return self._validites.mean(axis=1).apply(lambda x: round(x, 5))

    def __find_global_max(self: Self, fitness: Series) -> Any:
        return fitness.max()

    def __find_local_max(self: Self, fitness: Series, children_list: list) -> int:
        local_max = 0

        for index in range(len(children_list)):
            fitness_value = fitness.iloc[children_list[index]]

            if fitness_value > local_max:
                local_max = fitness_value

            return local_max

    def __initialize_population(self: Self, fitness: Series, population_size: int) -> Series:
        population = fitness.sample(n=population_size)
        self._generations.append({
            'population': population.index.tolist(),
            'fitness': fitness.iloc[population.index].values.tolist()
        })

        return population

    def __next_population(self: Self, fitness: Series, parent: list, child: list) -> Any:
        next_population = fitness.iloc[parent + child]
        self._generations.append({
            'population': next_population.index.tolist(),
            'fitness': fitness.iloc[next_population.index].values.tolist()
        })

        return next_population

    def __selection(self: Self, population: Series) -> Series:
        selection = population.sort_values(ascending=False).iloc[:2]
        generation = self._generations[len(self._generations) - 1]
        generation['selection'] = selection.index.tolist()
        self._generations[len(self._generations) - 1] = generation

        return selection

    def __crossover(self: Self, selection: Series, crossover_probability: float) -> List[str]:
        parent_one, parent_two = selection.index

        # binary encoding
        parent_one = binary_repr(parent_one, 4)
        parent_two = binary_repr(parent_two, 4)

        # children are copies of parents by default
        children_one = parent_one
        children_two = parent_two

        # check for recombination
        if rand() < crossover_probability:
            # select crossover point that is not on the end of the string

            pt = randint(1, len(parent_one) - 2)

            # perform crossover
            children_one = parent_one[:pt] + parent_two[pt:]
            children_two = parent_two[:pt] + parent_one[pt:]

        children_list = list((children_one, children_two))
        generation = self._generations[
            len(self._generations) - 1
        ]
        generation['crossover'] = children_list
        self._generations[len(self._generations) - 1] = generation

        return children_list

    def __mutation(self: Self, children_list: List[str], mutation_probability: float):
        mutation = list()

        for index in range(len(children_list)):
            mutation_str = ''

            while True:
                for j in range(len(children_list[index])):
                    # check for a mutation
                    if rand() < mutation_probability:
                        # flip the bit
                        if children_list[index][j] == '1':
                            mutation_str += '0'
                        else:
                            mutation_str += '1'
                    # keep the original bit
                    else:
                        mutation_str += children_list[index][j]

                if int(mutation_str, 2) <= len(self._validites.index) - 1:
                    mutation.append(mutation_str)
                    break
                else:
                    mutation_str = ''

        generation = self._generations[len(self._generations) - 1]
        generation['mutation'] = mutation
        self._generations[len(self._generations) - 1] = generation

        return mutation


class KNearestNeighborService:
    def __init__(self: Self, data_training: Series, data_testing: Series) -> None:
        self._data_training: Series = data_training
        self._data_testing: Series = data_testing
        self._euclidean_distances: ndarray | None = None
        self._classification: list = list()
        self._evaluation: dict = dict()

    @property
    def euclidean_distances(self: Self) -> ndarray:
        return self._euclidean_distances

    @property
    def classification(self: Self) -> list:
        return self._classification

    @property
    def evaluation(self: Self) -> dict:
        return self._evaluation

    def compute_euclidean_distance(self: Self, columns: List[str]) -> None:
        self._euclidean_distances = cdist(
            self._data_training[columns].values,
            self._data_testing[columns].values,
            metric='euclidean',
        )

    def compute_new_euclidean_distance(self: Self, columns: List[str], data_testing: Any) -> Any:
        return cdist(
            self._data_training[columns].values,
            data_testing,
            metric='euclidean'
        )

    def find_classification(self: Self, optimal_k: Any, column_target: str) -> None:
        for _, row in DataFrame(self._euclidean_distances).iteritems():

            nsmallest = row.nsmallest(optimal_k + 1).index.values.tolist()
            nsmallest_value = self._data_training.iloc[nsmallest][column_target].values.tolist(
            )

            while True:
                # kalau ada yang kembar
                if len(nsmallest_value) != len(set(nsmallest_value)):
                    duplicates = Counter(nsmallest_value).most_common()

                    # Panjang data hanya 1 (Semua telah tereliminasi)
                    if len(duplicates) == 1:
                        self._classification.append(duplicates[0][0])
                        break

                    # Kembar terbanyak sama
                    if duplicates[0][1] == duplicates[1][1]:
                        nsmallest_value.pop()

                    # Kembar terbanyak dapat
                    if duplicates[0][1] != duplicates[1][1] and duplicates[0][1] > duplicates[1][1]:
                        self._classification.append(duplicates[0][0])
                        break

                # Kalau tidak ada yang kembar
                else:
                    self._classification.append(nsmallest_value[0])
                    break

    def find_new_classification(self: Self, optimal_k: Any,  euclidean_distance: Any, column_target: str) -> None:
        classification = list()

        for _, row in DataFrame(euclidean_distance).iteritems():
            nsmallest = row.nsmallest(optimal_k + 1).index.values.tolist()
            nsmallest_value = self._data_training.iloc[nsmallest][column_target].values.tolist(
            )

            while True:
                # kalau ada yang kembar
                if len(nsmallest_value) != len(set(nsmallest_value)):
                    duplicates = Counter(nsmallest_value).most_common()

                    # Panjang data hanya 1 (Semua telah tereliminasi)
                    if len(duplicates) == 1:
                        classification.append(duplicates[0][0])
                        break

                    # Kembar terbanyak sama
                    if duplicates[0][1] == duplicates[1][1]:
                        nsmallest_value.pop()

                    # Kembar terbanyak dapat
                    if duplicates[0][1] != duplicates[1][1] and duplicates[0][1] > duplicates[1][1]:
                        classification.append(duplicates[0][0])
                        break

                # Kalau tidak ada yang kembar
                else:
                    classification.append(nsmallest_value[0])
                    break

        return classification

    def find_evaluation(self: Self, column_target: str) -> None:
        y_true = self._data_testing[column_target].values.tolist()

        self._evaluation = classification_report(
            y_true=y_true,
            y_pred=self._classification,
            output_dict=True,
        )
