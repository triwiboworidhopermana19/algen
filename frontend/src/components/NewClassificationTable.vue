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
  name: "NewClassificationTable",
  props: {
    data: {
      type: Object,
      required: true,
    },
  },
  setup(props) {
    const headers = [
      {
        text: "No",
        align: "center",
        sortable: false,
        value: "no",
      },
      ...Object.keys(props.data).map((key) => {
        return {
          text: key,
          align: "center",
          sortable: false,
          value: key,
        };
      }),
    ];

    const items = [{ ...props.data, no: 1 }];

    return {
      headers,
      items,
    };
  },
});
</script>
