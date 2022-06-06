<template>
  <section id="result-tab" class="ma-10">
    <v-tabs
      v-model="model"
      centered
      dark
      icons-and-text
      background-color="#1A213D"
      slider-size="5"
      slider-color="rgba(0, 111, 184, .65)"
    >
      <v-tab v-for="item in items" :key="item">
        {{ item }}
      </v-tab>

      <v-tabs-items v-model="model">
        <v-tab-item v-for="item in items" :key="item">
          <slot />
        </v-tab-item>
      </v-tabs-items>
    </v-tabs>
  </section>
</template>

<script>
import { computed, defineComponent, ref } from "@vue/composition-api";

export default defineComponent({
  name: "ResultTabSection",
  props: {
    activeTab: {
      type: Number,
      required: true,
    },
    items: {
      type: Array,
      required: true,
    },
  },
  setup(props, { emit }) {
    const model = computed({
      get: () => props.activeTab,
      set: (value) => {
        emit("tabChanged", value);
      },
    });

    return {
      model,
    };
  },
});
</script>
