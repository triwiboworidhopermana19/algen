<template>
  <v-app>
    <app-bar
      :title="title"
      :subtitle="subtitle"
      :color="appBar.color"
      :flat="appBar.flat"
    ></app-bar>
    <v-main class="pt-0">
      <router-view></router-view>
    </v-main>
    <v-scale-transition>
      <v-btn
        fab
        v-show="fab.value"
        v-scroll="onScroll"
        dark
        fixed
        bottom
        right
        color="secondary"
        @click="$vuetify.goTo(0)"
      >
        <v-icon>{{ fab.icon }}</v-icon>
      </v-btn>
    </v-scale-transition>
    <app-footer :title="title" :fullYear="footer.fullYear" />
  </v-app>
</template>

<script>
import { defineComponent, reactive, watch } from "@vue/composition-api";
import { getTop, isMiddle, isTop } from "@/utils";

import AppBar from "@/components/AppBar.vue";
import AppFooter from "@/components/AppFooter.vue";

export default defineComponent({
  name: "App",
  components: {
    AppBar,
    AppFooter,
  },
  setup() {
    const state = reactive({
      appBar: {
        color: "",
        flat: false,
      },
      title: "Optimasi Algoritma Genetika",
      subtitle: "Optimasi Parameter K pada K-Nearest Neighbor",
      fab: {
        value: null,
        icon: "mdi-arrow-up",
      },
      footer: {
        fullYear: new Date().getFullYear(),
      },
    });

    if (isTop()) {
      state.appBar.color = "transparent";
      state.appBar.flat = true;
    }

    watch(
      () => state.fab.value,
      (value) => {
        state.appBar.color = value ? "secondary" : "transparent";
        state.appBar.flat = !value;
      }
    );

    const onScroll = (evt) => {
      if (typeof window === "undefined") return;

      state.fab.value = isMiddle(getTop(evt));
    };

    return {
      onScroll,
      ...state,
    };
  },
});
</script>
