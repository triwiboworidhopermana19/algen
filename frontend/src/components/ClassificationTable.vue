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
  name: "ClassificationTable",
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
          text: key === 'classification' ? 'Klasifikasi' : key,
          align: "center",
          sortable: false,
          value: key.toLowerCase(),
        };
      }),
    ];

    const items = [];

    // Because it is dataframe which is 2 dimensional data structure,
    // we know that each columns has same length for each row
    Object.keys(props.data[Object.keys(props.data)[0]]).forEach(
      (key, index) => {
        const item = {};

        Object.keys(props.data).forEach((k) => {
          item[k.toLowerCase()] = props.data[k][key];
        });

        item["no"] = index + 1;

        items.push(item);
      }
    );

    return {
      headers,
      items,
    };
  },
});
</script>
