
import Vue from "vue";
import VueRouter from "vue-router";

Vue.use(VueRouter);

import Options from "./options.vue";

export default new VueRouter({
    routes: [
        {
            path: "/:student/:email/",
            component: Options,
            props: true,
        },
    ]
});
