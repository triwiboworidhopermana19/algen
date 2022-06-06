<template>
  <section id="stepToUseApp" class="mt-8">
    <v-container fluid>
      <v-row align="center" justify="center">
        <v-col cols="10">
          <v-row align="center" justify="center">
            <v-col sm="4" class="hidden-xs-only">
              <v-img
                src="@/assets/img/ill2.svg"
                class="d-block ml-auto mr-auto"
                max-width="350px"
              />
            </v-col>
            <v-col cols="12" sm="8" class="white--text text-left">
              <h1 class="font-weight-light display-2 mb-2">
                {{ stepper.title }}
              </h1>
              <div v-for="(step, index) in stepper.steps" :key="index">
                <h1 class="font-weight-light">{{ index + 1 }}. {{ step }}</h1>
              </div>
              <v-btn
                rounded
                outlined
                large
                color="white"
                class="mt-4"
                @click="handleNextButtonClicked"
              >
                <v-icon class="mr-2">
                  {{ nextButtonIcon }}
                </v-icon>
                {{ nextButtonTitle }}
              </v-btn>
            </v-col>
          </v-row>
        </v-col>
      </v-row>
    </v-container>
  </section>
</template>

<style scoped>
#stepToUseApp {
  background-image: url("~@/assets/img/bgDownload.jpg");
  background-attachment: fixed;
  background-repeat: no-repeat;
  background-size: cover;
  background-position: center;
  height: 500px;
}
#stepToUseApp .container,
#stepToUseApp .row {
  height: 100%;
}
</style>

<script>
import { defineComponent } from "@vue/composition-api";

export default defineComponent({
  name: "StepToUseAppSection",
  props: {
    nextButtonTitle: {
      required: false,
      type: String,
      default: () => "Lanjut",
    },
    nextButtonIcon: {
      required: false,
      type: String,
      default: () => "mdi-arrow-down",
    },
    stepper: {
      required: true,
      type: Object,
    },
  },
  setup(_, { emit }) {
    const handleNextButtonClicked = () => {
      emit("onNextButtonClicked");
    };

    return {
      handleNextButtonClicked,
    };
  },
});
</script>
