<template>
  <section id="form" class="mt-8">
    <v-container>
      <ValidationObserver v-slot="{ valid, validate }">
        <v-card class="elevation-12" img="@/assets/img/bgHero.jpg">
          <v-toolbar dark color="#1A213D">
            <v-toolbar-title>{{
              formStep === 0
                ? "Upload Dataset"
                : formStep === 1
                ? "Data Preprocessing"
                : formStep === 2
                ? "Algoritma Genetika"
                : "K Nearest Neighbor"
            }}</v-toolbar-title>
          </v-toolbar>

          <div v-if="formStep === 0">
            <v-card-title>Input Dataset</v-card-title>
            <v-card-text>
              <v-form class="pt-4">
                <ValidationProvider
                  name="Dataset"
                  rules="required|mimes:text/csv|size:5000"
                  v-slot="{ errors, valid }"
                >
                  <v-file-input
                    v-model="file"
                    color="#1A213D"
                    counter
                    label="Dataset"
                    placeholder="Pilih File"
                    prepend-icon="mdi-paperclip"
                    outlined
                    :show-size="1000"
                    accept=".csv"
                    :error-messages="errors"
                    :success="valid"
                  ></v-file-input>
                </ValidationProvider>
              </v-form>
            </v-card-text>
          </div>

          <!-- Data Preprocessing -->
          <div v-else-if="formStep === 1">
            <v-card-title>Ubah Nama Kolom</v-card-title>
            <v-card-subtitle><i>(*) Opsional</i></v-card-subtitle>
            <v-card-text>
              <v-row>
                <v-col cols="12" sm="6">
                  <ValidationProvider
                    name="Nama Kolom"
                    vid="Nama Kolom"
                    :rules="`optional_if:${
                      selectedRenameColumns.length === 0
                    }|validColumnNames:${form.fileColumns}`"
                    v-slot="{ errors, valid }"
                  >
                    <v-combobox
                      v-model="selectedRenameColumns"
                      :items="form.fileColumns"
                      label="Nama Kolom"
                      outlined
                      multiple
                      chips
                      clearable
                      color="#1A213D"
                      :error-messages="errors"
                      :success="valid"
                    >
                      <template
                        v-slot:selection="{
                          item,
                          attrs,
                          selected,
                          disabled,
                          parent,
                          index,
                        }"
                      >
                        <v-chip
                          :key="JSON.stringify(item)"
                          v-bind="attrs"
                          close
                          :input-value="selected"
                          :disabled="disabled"
                          @click:close="parent.selectItem(item)"
                        >
                          {{ index + 1 }} - <strong>{{ item }}</strong>
                        </v-chip>
                      </template></v-combobox
                    >
                  </ValidationProvider>
                </v-col>
                <v-col cols="12" sm="6">
                  <ValidationProvider
                    name="Input Kolom"
                    :rules="`optional_if:${
                      selectedRenameColumns.length === 0
                    }|sameLength:Nama Kolom`"
                    v-slot="{ errors, valid }"
                  >
                    <v-combobox
                      v-model="inputedRenameColumns"
                      chips
                      clearable
                      label="Input Kolom"
                      multiple
                      outlined
                      :error-messages="errors"
                      :success="valid"
                    >
                      <template
                        v-slot:selection="{
                          attrs,
                          item,
                          select,
                          selected,
                          index,
                        }"
                      >
                        <v-chip
                          v-bind="attrs"
                          :input-value="selected"
                          close
                          @click="select"
                          @click:close="removeTransformValueItem(item)"
                        >
                          {{ index + 1 }} - <strong>{{ item }}</strong>
                        </v-chip>
                      </template>
                    </v-combobox>
                  </ValidationProvider>
                </v-col>
              </v-row>
            </v-card-text>

            <v-card-title>Ubah Nilai</v-card-title>
            <v-card-subtitle
              ><i
                >(*) Opsional jika seluruh nilai pada dataset berupa angka</i
              ></v-card-subtitle
            >
            <v-card-text>
              <ValidationProvider
                name="Nama Kolom yang dipilih"
                :rules="`optional_if:${
                  selectedTransformValueColumns.length === 0
                }|validColumnNames:${form.fileColumns}`"
                v-slot="{ errors, valid }"
              >
                <v-combobox
                  v-model="selectedTransformValueColumns"
                  :items="form.fileColumns"
                  label="Pilih Kolom"
                  outlined
                  multiple
                  chips
                  clearable
                  color="#1A213D"
                  :error-messages="errors"
                  :success="valid"
                >
                  <template
                    v-slot:selection="{
                      item,
                      attrs,
                      selected,
                      disabled,
                      parent,
                      index,
                    }"
                  >
                    <v-chip
                      :key="JSON.stringify(item)"
                      v-bind="attrs"
                      close
                      :input-value="selected"
                      :disabled="disabled"
                      @click:close="parent.selectItem(item)"
                    >
                      {{ index + 1 }} - <strong>{{ item }}</strong>
                    </v-chip>
                  </template></v-combobox
                >
              </ValidationProvider>
            </v-card-text>
            <v-card-text v-show="selectedTransformValueColumns.length">
              <v-row
                v-for="(column, index) in selectedTransformValueColumns"
                :key="index"
              >
                <v-col cols="12" sm="6">
                  <ValidationProvider
                    :name="`Input Nilai ${column}`"
                    :vid="`Input Nilai ${column}`"
                    rules="required"
                    v-slot="{ errors, valid }"
                  >
                    <v-combobox
                      :label="`Input Nilai ${column}`"
                      :value="form.transformValues[1][column]"
                      outlined
                      multiple
                      chips
                      clearable
                      color="#1A213D"
                      @change="
                        handleFormTransformValueOriginalValueChange(
                          $event,
                          column
                        )
                      "
                      :error-messages="errors"
                      :success="valid"
                    >
                      <template
                        v-slot:selection="{
                          item,
                          attrs,
                          selected,
                          disabled,
                          parent,
                          index,
                        }"
                      >
                        <v-chip
                          :key="JSON.stringify(item)"
                          v-bind="attrs"
                          close
                          :input-value="selected"
                          :disabled="disabled"
                          @click:close="parent.selectItem(item)"
                        >
                          {{ index + 1 }} - <strong>{{ item }}</strong>
                        </v-chip>
                      </template></v-combobox
                    >
                  </ValidationProvider>
                </v-col>
                <v-col cols="12" sm="6">
                  <ValidationProvider
                    :name="`Ubah Nilai ${column}`"
                    :vid="`Ubah Nilai ${column}`"
                    :rules="`required|sameLength:Input Nilai ${column}`"
                    v-slot="{ errors, valid }"
                  >
                    <v-combobox
                      :label="`Ubah Nilai ${column}`"
                      :value="form.transformValues[2][column]"
                      outlined
                      multiple
                      chips
                      clearable
                      color="#1A213D"
                      @change="
                        handleFormTransformValueReplaceValueChange(
                          $event,
                          column
                        )
                      "
                      :error-messages="errors"
                      :success="valid"
                    >
                      <template
                        v-slot:selection="{
                          item,
                          attrs,
                          selected,
                          disabled,
                          parent,
                          index,
                        }"
                      >
                        <v-chip
                          :key="JSON.stringify(item)"
                          v-bind="attrs"
                          close
                          :input-value="selected"
                          :disabled="disabled"
                          @click:close="parent.selectItem(item)"
                        >
                          {{ index + 1 }} - <strong>{{ item }}</strong>
                        </v-chip>
                      </template></v-combobox
                    >
                  </ValidationProvider>
                </v-col>
              </v-row>
            </v-card-text>

            <v-card-title>Train Test Split</v-card-title>
            <v-card-text>
              <v-card-subtitle class="font-weight-bold"
                >Training : {{ trainTestSplitValues }}&emsp;|&emsp;Testing :
                {{ 100 - trainTestSplitValues }}</v-card-subtitle
              >
              <ValidationProvider name="Train Test Split" rules="required">
                <v-slider
                  v-model="trainTestSplitValues"
                  track-color="grey"
                  always-dirty
                  min="1"
                  max="99"
                />
              </ValidationProvider>
            </v-card-text>
          </div>

          <!-- Algoritma Genetika -->
          <div v-else-if="formStep === 2">
            <v-card-title>Besar Populasi</v-card-title>
            <v-card-text>
              <ValidationProvider
                name="Besar Populasi"
                rules="required|positive_exclude_0"
                v-slot="{ errors, valid }"
              >
                <v-text-field
                  v-model="populationSize"
                  label="Input Besar Populasi"
                  outlined
                  color="#1A213D"
                  :error-messages="errors"
                  :success="valid"
                  type="number"
                ></v-text-field>
              </ValidationProvider>
            </v-card-text>

            <v-card-title>Probabilitas</v-card-title>
            <v-card-text>
              <v-row>
                <v-col cols="12" sm="6">
                  <v-card-subtitle class="font-weight-bold"
                    >Probabilitas Crossover
                    {{ crossoverProbability / 100 }}</v-card-subtitle
                  >
                  <ValidationProvider name="Crossover" rules="required">
                    <v-slider
                      v-model="crossoverProbability"
                      track-color="grey"
                      always-dirty
                      min="1"
                      max="99"
                    />
                  </ValidationProvider>
                </v-col>
                <v-col cols="12" sm="6">
                  <v-card-subtitle class="font-weight-bold"
                    >Probabilitas Mutasi
                    {{ mutationProbability / 100 }}</v-card-subtitle
                  >
                  <ValidationProvider name="Mutasi" rules="required">
                    <v-slider
                      v-model="mutationProbability"
                      track-color="grey"
                      always-dirty
                      min="1"
                      max="99"
                    />
                  </ValidationProvider>
                </v-col>
              </v-row>
            </v-card-text>
          </div>

          <!-- K Nearest Neighbor -->
          <div v-else>
            <v-card-title>Euclidean Distance</v-card-title>
            <v-card-text>
              <ValidationProvider
                name="Kolom Euclidean Distance"
                :rules="`required|validColumnNames:${form.fileColumns}`"
                v-slot="{ errors, valid }"
              >
                <v-combobox
                  v-model="euclideanDistanceColumns"
                  :items="form.fileColumns"
                  label="Pilih Kolom"
                  outlined
                  multiple
                  chips
                  clearable
                  color="#1A213D"
                  :error-messages="errors"
                  :success="valid"
                >
                  <template
                    v-slot:selection="{
                      item,
                      attrs,
                      selected,
                      disabled,
                      parent,
                      index,
                    }"
                  >
                    <v-chip
                      :key="JSON.stringify(item)"
                      v-bind="attrs"
                      close
                      :input-value="selected"
                      :disabled="disabled"
                      @click:close="parent.selectItem(item)"
                    >
                      {{ index + 1 }} - <strong>{{ item }}</strong>
                    </v-chip>
                  </template></v-combobox
                >
              </ValidationProvider>
            </v-card-text>

            <v-card-title>Target</v-card-title>
            <v-card-text>
              <ValidationProvider
                name="Target Kolom"
                :rules="`required|validColumnNames:${form.fileColumns}`"
                v-slot="{ errors, valid }"
              >
                <v-combobox
                  v-model="columnTarget"
                  :items="form.fileColumns"
                  label="Pilih Kolom"
                  outlined
                  chips
                  clearable
                  color="#1A213D"
                  :error-messages="errors"
                  :success="valid"
                />
              </ValidationProvider>
            </v-card-text>

            <v-card-title>Data Baru</v-card-title>
            <v-card-text>
              <ValidationProvider
                v-for="(fileColumn, index) in form.fileColumns"
                :key="`new-data-${fileColumn}-${index}`"
                :name="fileColumn"
                rules="must_numeric"
                v-slot="{ errors, valid }"
                v-show="fileColumn != columnTarget"
              >
                <v-text-field
                  v-model="newDataForm[fileColumn]"
                  :label="fileColumn"
                  outlined
                  color="#1A213D"
                  :error-messages="errors"
                  :success="valid"
                  type="number"
                ></v-text-field>
              </ValidationProvider>
            </v-card-text>
          </div>

          <v-card-actions>
            <v-row class="justify-end mb-2">
              <v-btn
                v-show="formStep > 0"
                color="error"
                class="mr-4"
                @click="goBack"
              >
                Kembali
              </v-btn>
              <v-btn
                :disabled="formStep === 0 ? file === null : !valid"
                color="success"
                class="mr-4"
                @click="submit(validate)"
              >
                {{ formStep !== 3 ? "Lanjut" : "Submit" }}
              </v-btn>
            </v-row>
          </v-card-actions>
        </v-card>
      </ValidationObserver>
    </v-container>
  </section>
</template>

<style scoped>
#form {
  z-index: 0;
}
</style>

<script>
import {
  computed,
  defineComponent,
  reactive,
  ref,
  toRefs,
  watch,
} from "@vue/composition-api";
import { extend } from "vee-validate";
import { difference } from "underscore";

extend("validColumnNames", {
  validate: (value, columns) => {
    return (
      difference(Array.isArray(value) ? value : [value], columns).length == 0
    );
  },
  message: "{_field_} harus valid",
});

extend("sameLength", {
  params: [{ name: "target", isTarget: true }],
  validate: (value, { target }) => {
    return value.length === target.length;
  },
  message: "Panjang {_field_} harus sama dengan {target}",
});

extend("optional_if", {
  params: [{ name: "condition" }],
  validate: (value, { condition }) => {
    return condition ? (Array.isArray(value) ? value.length > 0 : value) : true;
  },
  message: "{_field_} harus diisi",
});

extend("positive_exclude_0", {
  validate: (value) => {
    return !isNaN(Number(value)) && Number(value) > 0;
  },
  message: "{_field_} harus lebih besar dari 0",
});

extend("must_numeric", {
  validate: (value) => {
    if (!value || value.length === 0) return true;

    return !isNaN(Number(value));
  },
  message: "{_field_} harus berupa angka",
});

export default defineComponent({
  name: "FormSection",
  props: {
    form: {
      required: true,
      type: Object,
    },
    formStep: {
      required: true,
      type: Number,
    },
  },
  setup(props, { emit }) {
    const { formStep, form } = toRefs(props);

    const newDataForm = reactive({});

    const file = computed({
      get: () => props.form.file,
      set: (value) => {
        emit("formFileChanged", value);
      },
    });

    const selectedRenameColumns = computed({
      get: () => props.form.renameColumns[0],
      set: (value) => {
        emit("formRenameSelectedColumnChanged", value);
      },
    });

    const inputedRenameColumns = computed({
      get: () => props.form.renameColumns[1],
      set: (value) => {
        emit("formRenameInputedColumnChanged", value);
      },
    });

    const removeTransformValueItem = (item) => {
      emit("formTransformValueRemoveInputedColumn", item);
    };

    const selectedTransformValueColumns = computed({
      get: () => props.form.transformValues[0],
      set: (value) => {
        emit("formTransformValueSelectedColumnChanged", value);
      },
    });

    const trainTestSplitValues = computed({
      get: () => props.form.trainTestSplitValues,
      set: (value) => {
        emit("formTrainTestSplitValueChange", value);
      },
    });

    const euclideanDistanceColumns = computed({
      get: () => props.form.euclideanDistanceColumns,
      set: (value) => {
        emit("formEuclideanDistanceColumnValueChange", value);
      },
    });

    const columnTarget = computed({
      get: () => props.form.columnTarget,
      set: (value) => {
        emit("formColumnTargetChange", value);
      },
    });

    const populationSize = computed({
      get: () => props.form.populationSize,
      set: (value) => {
        emit("formPopulationSizeChange", value.length === 0 ? 0 : value);
      },
    });

    const crossoverProbability = computed({
      get: () => props.form.crossoverProbability,
      set: (value) => {
        emit("formCrossoverProbabilityChange", value);
      },
    });

    const mutationProbability = computed({
      get: () => props.form.mutationProbability,
      set: (value) => {
        emit("formMutationProbabilityChange", value);
      },
    });

    const handleFormTransformValueOriginalValueChange = (value, key) => {
      emit("formTransformValueOriginalValueChange", {
        value,
        key,
      });
    };

    const handleFormTransformValueReplaceValueChange = (value, key) => {
      emit("formTransformValueReplaceValueChange", {
        value,
        key,
      });
    };

    const submit = async (validateFn) => {
      if (formStep.value !== 3) {
        emit("goNext");
      } else {
        const isValid = await validateFn();

        Object.keys(newDataForm).forEach((key) => {
          if (key === form.value.columnTarget) {
            delete newDataForm[columnTarget]
          }
        })

        if (isValid) {
          emit("submitForm", {
            newDataForm,
          });
        }
      }
    };

    const goBack = () => {
      emit("goBack");
    };

    watch(form.value, (newValue) => {
      if (newValue && newValue.fileColumns?.length) {
        newValue.fileColumns.forEach((value) => {
          newDataForm[value] = null;
        });
      }
    });

    return {
      file,
      selectedRenameColumns,
      inputedRenameColumns,
      removeTransformValueItem,
      selectedTransformValueColumns,
      trainTestSplitValues,
      handleFormTransformValueOriginalValueChange,
      handleFormTransformValueReplaceValueChange,
      euclideanDistanceColumns,
      columnTarget,
      populationSize,
      crossoverProbability,
      mutationProbability,
      submit,
      goBack,
      newDataForm,
    };
  },
});
</script>
