<template>
  <v-footer dark padless>
    <v-card flat tile class="secondary white--text text-center">
      <v-divider></v-divider>
      <v-card-text class="white--text">
        {{ fullYear }} — <strong>{{ title }}</strong>
      </v-card-text>
    </v-card>
  </v-footer>
</template>

<style scoped>
.v-card {
  width: 100%;
}
</style>

<script>
import { defineComponent } from "@vue/composition-api";

export default defineComponent({
  name: "AppFooter",
  props: {
    fullYear: {
      required: true,
      type: Number,
    },
    title: {
      required: true,
      type: String,
    },
  },
});
</script>
