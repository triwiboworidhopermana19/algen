<template>
  <v-data-table
    :headers="headers"
    :items="items"
    hide-default-footer
    disable-pagination
    class="elevation-1"
  />
</template>

<script>
import { defineComponent } from "@vue/composition-api";

export default defineComponent({
  name: "EvaluationTable",
  props: {
    data: {
      type: Object,
      required: true,
    },
    executionTime: {
      type: Number,
      required: true,
    },
  },
  setup(props) {
    const headers = [
      {
        text: "Akurasi",
        align: "center",
        sortable: false,
        value: "accuracy",
      },
      {
        text: "Waktu Eksekusi",
        align: "center",
        sortable: false,
        value: "execution_time",
      },
    ];

    const items = [
      {
        accuracy: props.data.accuracy,
        precision: props.data["macro avg"].precision,
        recall: props.data["macro avg"].recall,
        "f1-score": props.data["macro avg"]["f1-score"],
        support: props.data["macro avg"].support,
        execution_time: props.executionTime,
      },
    ];

    return {
      headers,
      items,
    };
  },
});
</script>
