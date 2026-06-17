import Vue from "vue";
import Vuex from "vuex";

Vue.use(Vuex);

export default new Vuex.Store({
    state: {
        subscription: {},
        student: null,
        studentInfo: {},
        responsibleInfo: {},
        otherAddresses: [],
    },
    mutations: {
        updateSubscription: function (state, value) {
            state.subscription = value;
        },
        setStudentCardInfo: function (state, value) {
            state.studentInfo = value;
        },
        setResponsibleCardInfo: function (state, value) {
            state.studentInfo = value;
        },
        addAddress: function (state, value) {
            const label = `${value.address.street} ${value.address.street_number} – ${value.address.postal_code} ${value.address.municipality}`;
            const previousAddress = state.otherAddresses.findIndex(oA => oA.value.id === value.id);
            if (previousAddress) {
                state.otherAddresses.splice(previousAddress, 1, {text: label, value: value.address, person: value.person});
            } else {
                state.otherAddresses.push({text: label, value: value.address, person: value.person});
            }
        }
    }
});
