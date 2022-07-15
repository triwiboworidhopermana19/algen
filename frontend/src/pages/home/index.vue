<template>
  <div>
    <home-section
      @onNextButtonClicked="$vuetify.goTo('#features')"
      :title="title"
      :subtitle="subtitle"
      :features="features"
    />
    <step-to-use-app-section
      @onNextButtonClicked="
        result ? $vuetify.goTo('#result-tab') : $vuetify.goTo('#form')
      "
      :stepper="stepper"
    />
    <div v-show="loading" class="text-center mt-8 mb-8">
      <v-progress-circular
        :size="100"
        :width="20"
        color="#1A213D"
        indeterminate
      ></v-progress-circular>
    </div>

    <div :key="componentKey">
      <div v-show="!loading && !result">
        <form-section
          :form="form"
          :formStep="formStep"
          @formFileChanged="handleFormFileChanged"
          @formRenameSelectedColumnChanged="
            handleFormRenameSelectedColumnChanged
          "
          @formRenameInputedColumnChanged="handleFormRenameInputedColumnChanged"
          @formTransformValueRemoveInputedColumn="
            handleFormTransformValueRemoveInputedColumn
          "
          @formTransformValueSelectedColumnChanged="
            handleFormTransformValueSelectedColumnChanged
          "
          @formTransformValueOriginalValueChange="
            handleFormTransformValueOriginalValueChanged
          "
          @formTransformValueReplaceValueChange="
            handleFormTransformValueReplaceValueChanged
          "
          @formTrainTestSplitValueChange="handleFormTrainTestSplitValueChange"
          @formEuclideanDistanceColumnValueChange="
            handleFormEuclideanDistanceColumnValueChange
          "
          @formColumnTargetChange="handleFormColumnTargetChange"
          @formPopulationSizeChange="handleFormPopulationSizeChange"
          @formCrossoverProbabilityChange="handleFormCrossoverProbabilityChange"
          @formMutationProbabilityChange="handleFormMutationProbabilityChange"
          @goNext="handleGoNext"
          @goBack="handleGoBack"
          @submitForm="handleSubmit"
        />
      </div>

      <div v-show="!loading && result">
        <result-tab-section
          v-if="result"
          :activeTab="activeTab"
          :items="tabItems"
          @tabChanged="handleTabChanged"
        >
          <v-card elevation="12" color="#1A213D">
            <v-card-text v-if="activeTab === 0">
              <data-preprocessing-table :data="result.data_preprocessing" />
            </v-card-text>
            <v-card-text v-if="activeTab === 1">
              <data-training-table :data="result.data_training" />
            </v-card-text>
            <v-card-text v-if="activeTab === 2">
              <data-testing-table :data="result.data_testing" />
            </v-card-text>
            <v-card-text v-if="activeTab === 3">
              <generation-table :data="result.generations" />
            </v-card-text>
            <v-card-title v-show="activeTab === 4">
              <v-row class="justify-start mb-2 ml-0 white--text">
                Optimal K = {{ result.optimal_k + 1 }}
              </v-row>
            </v-card-title>
            <v-card-text v-if="activeTab === 4">
              <classification-table :data="result.classification" />
            </v-card-text>
            <v-card-text v-if="activeTab === 5">
              <new-classification-table :data="result.new_classification" />
            </v-card-text>
            <v-card-text v-if="activeTab === 6">
              <evaluation-table
                :data="result.evaluation"
                :executionTime="result.execution_time"
              />
            </v-card-text>
            <v-card-actions>
              <v-row class="justify-end mb-2">
                <v-btn
                  color="rgba(0, 111, 184, .65)"
                  class="mr-4 white--text"
                  @click="removeData"
                >
                  Kembali
                </v-btn>
              </v-row>
            </v-card-actions>
          </v-card>
        </result-tab-section>
      </div>
    </div>

    <v-snackbar v-model="error">
      {{ errorMessage }}.
      <template v-slot:action="{ attrs }">
        <v-btn color="pink" text v-bind="attrs" @click="error = false">
          Tutup
        </v-btn>
      </template>
    </v-snackbar>
  </div>
</template>

<script>
import {
  defineComponent,
  onMounted,
  reactive,
  readonly,
  toRefs,
  watch,
} from "@vue/composition-api";

import HomeSection from "@/components/HomeSection.vue";
import StepToUseAppSection from "@/components/StepToUseAppSection.vue";
import FormSection from "@/components/FormSection.vue";
import ResultTabSection from "@/components/ResultTabSection.vue";
import DataPreprocessingTable from "@/components/DataPreprocessingTable.vue";
import DataTrainingTable from "@/components/DataTrainingTable.vue";
import DataTestingTable from "@/components/DataTestingTable.vue";
import GenerationTable from "@/components/GenerationTable.vue";
import ClassificationTable from "@/components/ClassificationTable.vue";
import EvaluationTable from "@/components/EvaluationTable.vue";
import { useFormPost } from "@/api";
import NewClassificationTable from "@/components/NewClassificationTable.vue";

export default defineComponent({
  name: "Home",
  components: {
    HomeSection,
    StepToUseAppSection,
    FormSection,
    ResultTabSection,
    DataPreprocessingTable,
    DataTrainingTable,
    DataTestingTable,
    GenerationTable,
    ClassificationTable,
    EvaluationTable,
    NewClassificationTable,
  },
  setup(_, { root }) {
    const router = root.$router;
    const state = reactive({
      title: "Optimasi Algoritma Genetika",
      subtitle: "Optimasi Parameter K pada K-Nearest Neighbor",
      features: [
        {
          img: require("@/assets/img/cromosome.svg"),
          title: "Algoritma Genetika",
          text: "Algoritma yang memanfaatkan proses seleksi alamiah yang dikenal dengan proses evolusi.",
        },
        {
          img: require("@/assets/img/speedometer.svg"),
          title: "Optimasi",
          text: "Optimasi dilakukan untuk mendapatkan nilai solusi optimal terhadap suatu permasalahan yang mempunyai banyak kemungkinan solusi.",
        },
        {
          img: require("@/assets/img/door.svg"),
          title: "K Nearest Neighbor",
          text: "Mengklasifikasikan data baru yang belum diketahui kelasnya dengan cara mencari tetangga terdekat dari data tersebut.",
        },
      ],
      stepper: {
        title: "Langkah Penggunaan Aplikasi",
        steps: [
          "Menginputkan Dataset",
          "Melakukan Preprocessing data",
          "Menginputkan Kebutuhan pada Algoritma Genetika",
        ],
      },
      activeTab: 0,
      tabItems: [
        "Data Preprocessing",
        "Data Training",
        "Data Testing",
        "Generasi",
        "Klasifikasi",
        "Klasifikasi Baru",
        "Evaluasi",
      ],
      form: {
        file: null,
        fileColumns: [],
        renameColumns: [[], []],
        transformValues: [[], {}, {}],
        trainTestSplitValues: 40,
        populationSize: 1,
        crossoverProbability: 20,
        mutationProbability: 10,
        columnTarget: null,
        euclideanDistanceColumns: [],
      },
      formStep: 0,
      loading: false,
      error: null,
      errorMessage: "",
      result: null,
      componentKey: 0,
    });

    const formPost = useFormPost("/optimize-k-parameter");

    const handleFormFileChanged = (file) => {
      // File already selected before, reset all form state
      if (state.form.file !== null) {
        state.form = {
          fileColumns: [],
          renameColumns: [[], []],
          transformValues: [[], {}, {}],
          trainTestSplitValues: 40,
          populationSize: 1,
          crossoverProbability: 20,
          mutationProbability: 10,
          columnTarget: null,
          euclideanDistanceColumns: [],
        };
      }

      state.form.file = file;

      if (file) {
        const fileReader = new FileReader();

        fileReader.readAsText(file);

        fileReader.onload = (evt) => {
          const csv = evt.target.result;
          const rows = csv.split("\n");
          state.form.fileColumns = rows[0].replace(/[\r]/g, "").split(",");
        };
      }
    };

    const handleFormRenameSelectedColumnChanged = (values) => {
      const replaceColumns = state.form.renameColumns[1];
      state.form.renameColumns = [values, replaceColumns];
    };

    const handleFormRenameInputedColumnChanged = (values) => {
      const originalColumns = state.form.renameColumns[0];
      state.form.renameColumns = [originalColumns, values];
    };

    const handleFormTransformValueRemoveInputedColumn = (item) => {
      const originalColumns = state.form.renameColumns[0];
      const replaceColumns = state.form.renameColumns[1];
      state.form.renameColumns = [
        originalColumns,
        replaceColumns.filter((v) => v !== item),
      ];
    };

    const handleFormTransformValueSelectedColumnChanged = (values) => {
      const originalValues = state.form.transformValues[1];
      const replaceValues = state.form.transformValues[2];

      if (values.length === 0) {
        state.form.transformValues = [values, {}, {}];

        return;
      }

      values.forEach((v) => {
        if (!originalValues[v]) {
          originalValues[v] = [];
        }

        if (!replaceValues[v]) {
          replaceValues[v] = [];
        }
      });

      Object.keys(originalValues).forEach((v) => {
        if (!values.includes(v)) {
          delete originalValues[v];
        }
      });

      Object.keys(replaceValues).forEach((v) => {
        if (!values.includes(v)) {
          delete replaceValues[v];
        }
      });

      state.form.transformValues = [values, originalValues, replaceValues];
    };

    const handleFormTransformValueOriginalValueChanged = ({ value, key }) => {
      const columns = state.form.transformValues[0];
      const originalValues = state.form.transformValues[1];
      const replaceValues = state.form.transformValues[2];
      originalValues[key] = value;
      state.form.transformValues = [columns, originalValues, replaceValues];
    };

    const handleFormTransformValueReplaceValueChanged = ({ value, key }) => {
      const columns = state.form.transformValues[0];
      const originalValues = state.form.transformValues[1];
      const replaceValues = state.form.transformValues[2];
      replaceValues[key] = value;
      state.form.transformValues = [columns, originalValues, replaceValues];
    };

    const handleFormTrainTestSplitValueChange = (value) => {
      state.form.trainTestSplitValues = value;
    };

    const handleFormEuclideanDistanceColumnValueChange = (values) => {
      state.form.euclideanDistanceColumns = values;
    };

    const handleFormColumnTargetChange = (value) => {
      state.form.columnTarget = value;
    };

    const handleFormPopulationSizeChange = (value) => {
      state.form.populationSize = value;
    };

    const handleFormCrossoverProbabilityChange = (value) => {
      state.form.crossoverProbability = value;
    };

    const handleFormMutationProbabilityChange = (value) => {
      state.form.mutationProbability = value;
    };

    const handleTabChanged = (value) => {
      state.activeTab = value;
    };

    const handleGoNext = () => {
      state.formStep += 1;
    };

    const handleGoBack = () => {
      state.formStep -= 1;
    };

    const handleResetForm = () => {
      state.form = {
        file: null,
        fileColumns: [],
        renameColumns: [[], []],
        transformValues: [[], {}, {}],
        trainTestSplitValues: 40,
        populationSize: 1,
        crossoverProbability: 20,
        mutationProbability: 10,
        columnTarget: null,
        euclideanDistanceColumns: [],
      };
    };

    const handleSubmit = async ({ newDataForm }) => {
      const formData = new FormData();

      formData.append("file", state.form.file);

      if (
        state.form.renameColumns[0].length &&
        state.form.renameColumns[1].length
      ) {
        formData.append(
          "rename_columns",
          JSON.stringify({
            original_columns: state.form.renameColumns[0],
            replace_columns: state.form.renameColumns[1],
          })
        );
      }

      if (state.form.transformValues[0].length) {
        formData.append(
          "transform_values",
          JSON.stringify({
            columns: state.form.transformValues[0],
            original_values: Object.values(state.form.transformValues[1]),
            replace_values: Object.values(state.form.transformValues[2]),
          })
        );
      }

      state.form.euclideanDistanceColumns.forEach((v) => {
        formData.append("euclidean_distance_columns[]", v);
      });

      formData.append(
        "test_size",
        (100 - state.form.trainTestSplitValues) / 100
      );
      formData.append("column_target", state.form.columnTarget);
      formData.append("population_size", state.form.populationSize);
      formData.append(
        "crossover_probability",
        state.form.crossoverProbability / 100
      );
      formData.append(
        "mutation_probability",
        state.form.mutationProbability / 100
      );

      if (Object.values(newDataForm).some((v) => v.length > 0)) {
        Object.values(newDataForm).forEach((value) => {
          if (value) formData.append("new_data_testing[]", value);
        });
      }

      await formPost.execute(formData);
    };

    const removeData = () => {
      localStorage.removeItem("result");
      state.loading = false;
      state.error = null;
      state.errorMessage = null;
      state.result = null;
      state.componentKey += 1;
    };

    watch(formPost.loading, (value) => {
      state.loading = value;
    });

    watch(formPost.error, (value) => {
      state.error = value;
    });

    watch(formPost.errorMessage, (value) => {
      state.errorMessage = value;
    });

    watch(formPost.result, (value) => {
      state.result = value;

      if (value) {
        localStorage.setItem("result", JSON.stringify(value));
      }
    });

    onMounted(() => {
      if (!state.result) {
        state.result = JSON.parse(localStorage.getItem("result"));
      }
    });

    return {
      ...readonly(toRefs(state)),
      handleFormFileChanged,
      handleFormRenameSelectedColumnChanged,
      handleFormRenameInputedColumnChanged,
      handleFormTransformValueSelectedColumnChanged,
      handleFormTransformValueRemoveInputedColumn,
      handleFormTransformValueOriginalValueChanged,
      handleFormTransformValueReplaceValueChanged,
      handleFormTrainTestSplitValueChange,
      handleFormEuclideanDistanceColumnValueChange,
      handleFormColumnTargetChange,
      handleFormPopulationSizeChange,
      handleFormCrossoverProbabilityChange,
      handleFormMutationProbabilityChange,
      handleTabChanged,
      handleGoNext,
      handleGoBack,
      handleSubmit,
      removeData,
    };
  },
});
</script>

