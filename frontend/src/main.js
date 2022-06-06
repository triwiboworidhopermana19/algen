import Vue from "vue";
import App from "./App.vue";
import routes from "./routes";
import {
  createAxios,
  createPinia,
  createRouter,
  createVuetify,
} from "./plugins";
import { vuetifyOpt } from "./utils";
import "./plugins/vee-validate";

Vue.config.productionTip = false;

const pinia = createPinia();
const router = createRouter(routes);
const vuetify = createVuetify(vuetifyOpt);

window.axios = createAxios();

new Vue({
  pinia,
  router,
  vuetify,
  render: (h) => h(App),
}).$mount("#app");
