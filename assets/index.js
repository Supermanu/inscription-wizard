import "core-js/stable";
import "regenerator-runtime/runtime";

import Vue from "vue";

import { BootstrapVue, IconsPlugin } from "bootstrap-vue";
import vSelect from "vue-select";

import "bootstrap/dist/css/bootstrap.css";
import "bootstrap-vue/dist/bootstrap-vue.css";


Vue.use(BootstrapVue);
Vue.use(IconsPlugin);
Vue.component("VSelect", vSelect);

import store from "./store.js";
import router from "./router.js";

import Subscribe from "./subscribe.vue";

new Vue({
    el: "#app",
    data: {
    },
    store,
    router,
    render (h) {
        return h("subscribe");
    },
    mounted: function () {
    },
    components: {
        Subscribe,
    },
});
