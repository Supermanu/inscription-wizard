import "core-js/stable";
import "regenerator-runtime/runtime";

import Vue from "vue";

import { BootstrapVue, IconsPlugin } from "bootstrap-vue";

import "bootstrap/dist/css/bootstrap.css";
import "bootstrap-vue/dist/bootstrap-vue.css";

Vue.use(BootstrapVue);
Vue.use(IconsPlugin);

// import store from "./store.js";
import router from "./resubscribe/router.js";

import Resubscribe from "./resubscribe/resubscribe.vue";

new Vue({
    el: "#app",
    data: {
    },
    // store,
    router,
    render (h) {
        return h("resubscribe");
    },
    mounted: function () {
    },
    components: {
        Resubscribe,
    },
});
