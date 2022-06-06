<template>
  <v-data-table
    :headers="headers"
    :items="items"
    item-key="generation"
    hide-default-footer
    disable-pagination
    class="elevation-1"
  />
</template>

<script>
import { defineComponent } from "@vue/composition-api";

export default defineComponent({
  name: "GenerationTable",
  props: {
    data: {
      type: Array,
      required: true,
    },
  },
  setup(props) {
    const headers = [
      {
        text: "Generasi",
        align: "center",
        sortable: false,
        value: "generation",
      },
      {
        text: "Populasi",
        align: "center",
        sortable: false,
        value: "population",
      },
      {
        text: "Fitness",
        align: "center",
        sortable: false,
        value: "fitness",
      },
      {
        text: "Seleksi",
        align: "center",
        sortable: false,
        value: "selection",
      },
      {
        text: "Crossover",
        align: "center",
        sortable: false,
        value: "crossover",
      },
      {
        text: "Mutasi",
        align: "center",
        sortable: false,
        value: "mutation",
      },
      { text: "", value: "data-table-expand" },
    ];

    const items = props.data.map((value, index) => {
      return {
        generation: index + 1,
        population: value.population.join(" , "),
        fitness: value.fitness.join(" , "),
        selection: value.selection.join(" , "),
        crossover: value.crossover.join(" , "),
        mutation: value.mutation.join(" , "),
      };
    });

    return {
      headers,
      items,
    };
  },
});
</script>
