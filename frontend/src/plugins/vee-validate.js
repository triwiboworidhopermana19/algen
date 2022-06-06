import Vue from "vue";
import {
  extend,
  localize,
  ValidationProvider,
  ValidationObserver,
} from "vee-validate";
import * as rules from "vee-validate/dist/rules";
import id from "vee-validate/dist/locale/id.json";

Object.keys(rules).forEach((rule) => {
  extend(rule, rules[rule]);
});

localize("id", id);

Vue.component("ValidationObserver", ValidationObserver);
Vue.component("ValidationProvider", ValidationProvider);
