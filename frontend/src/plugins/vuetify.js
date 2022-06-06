import Vue from 'vue';
import Vuetify from 'vuetify/lib';

Vue.use(Vuetify);

const createVuetify = (options) => {
    return new Vuetify(options)
}

export default createVuetify;