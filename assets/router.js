
import Vue from "vue";
import VueRouter from "vue-router";

Vue.use(VueRouter);

import Welcome from "./welcome.vue";
import PrepareCard from "./id_card/prepare_card.vue";
import GetInfo from "./id_card/get_info.vue";
import Tree from "./options/tree.vue";
import LastSchool from "./last_school/last_school.vue";
import Family from "./informations/family.vue";
import Identity from "./informations/identity.vue";
import ScholarHistory from "./scholar_past/scholar_history.vue";
import Brotherhood from "./informations/brotherhood.vue";
import Insurance from "./informations/insurance.vue";
import Appointment from "./appointment.vue";
import EmailAlternative from "./email_alternative.vue";
import Confirm from "./confirm.vue";

export default new VueRouter({
    routes: [
        {
            path: "",
            component: Welcome,
        },
        {
            path: "/options/:uuid/",
            component: Tree,
            props: true,
        },
        {
            path: "/prepare-card/:person/:uuid/",
            component: PrepareCard,
            props: true,
        },
        {
            path: "/card-info/:person/:uuid/",
            component: GetInfo,
            props: true,
        },
        {
            path: "/last-school/:uuid/",
            component: LastSchool,
            props: true,
        },
        {
            path: "/family/:uuid/",
            component: Family,
            props: true,
        },
        {
            path: "/identity/:uuid/",
            component: Identity,
            props: true,
        },
        {
            path: "/identity-father/:uuid/",
            component: Identity,
            props: (route) => {
                return {
                    personType: "father",
                    uuid: route.params.uuid,
                };
            }
        },
        {
            path: "/identity-mother/:uuid/",
            component: Identity,
            props: (route) => {
                return {
                    personType: "mother",
                    uuid: route.params.uuid,
                };
            }
        },
        {
            path: "/identity-responsible/:uuid/",
            component: Identity,
            props: (route) => {
                return {
                    personType: "responsible",
                    uuid: route.params.uuid,
                };
            }
        },
        {
            path: "/scholar-history/:uuid/",
            component: ScholarHistory,
            props: true,
        },
        {
            path: "/brotherhood/:uuid/",
            component: Brotherhood,
            props: true,
        },
        {
            path: "/insurance/:uuid/",
            component: Insurance,
            props: true,
        },
        {
            path: "/appointment/:uuid/",
            component: Appointment,
            props: true,
        },
        {
            path: "/email_alternative/",
            component: EmailAlternative,
            props: true,
        },
        {
            path: "/confirm/:uuid/",
            component: Confirm,
            props: true,
        },

    ]
});
