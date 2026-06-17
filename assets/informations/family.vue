<template>
    <b-card
        title="Composition de la famille"
    >
        <b-row>
            <b-col>
                <b-form-group
                    label="Père"
                    invalid-feedback="Spécifier une réponse."
                    :state="hasFatherState"
                >
                    <b-form-radio-group v-model="has_father">
                        <b-form-radio :value="true">
                            Oui
                        </b-form-radio>
                        <b-form-radio :value="false">
                            Non
                        </b-form-radio>
                    </b-form-radio-group>
                </b-form-group>
                <b-form-group
                    label="Mère"
                    invalid-feedback="Spécifier une réponse."
                    :state="hasMotherState"
                >
                    <b-form-radio-group v-model="has_mother">
                        <b-form-radio :value="true">
                            Oui
                        </b-form-radio>
                        <b-form-radio :value="false">
                            Non
                        </b-form-radio>
                    </b-form-radio-group>
                </b-form-group>
                <b-form-group
                    label="Frère(s) ou sœur(s) présent dans l'école"
                    invalid-feedback="Spécifier une réponse."
                    :state="hasBrotherhoodState"
                >
                    <b-form-radio-group v-model="has_brotherhood">
                        <b-form-radio :value="true">
                            Oui
                        </b-form-radio>
                        <b-form-radio :value="false">
                            Non
                        </b-form-radio>
                    </b-form-radio-group>
                </b-form-group>
            </b-col>
        </b-row>
        <b-row>
            <b-col>
                <b-form-group
                    label="Responsable de l'élève"
                    invalid-feedback="Un responsable de l'élève est requis."
                    :state="responsibleState"
                >
                    <b-form-select
                        v-model="responsible"
                        :options="responsibleOptions"
                        :disabled="isCompleted"
                    >
                        <template #first>
                            <b-form-select-option
                                value=""
                                disabled
                            >
                                -- Choississez un responsable --
                            </b-form-select-option>
                        </template>
                    </b-form-select>
                </b-form-group>
                <b-form-group
                    v-if="responsible === 'other'"
                    label="Préciser le lien de parenté"
                >
                    <b-input
                        v-model="familyRelationship"
                        placeholder="Lien de parenté (grand-parent, oncle, frère, autre, …)"
                        :readonly="isCompleted"
                    />
                </b-form-group>
            </b-col>
        </b-row>
        <template #footer>
            <b-row>
                <b-col>
                    <div class="text-left">
                        <b-btn
                            variant="outline-primary"
                            :disabled="false"
                            @click="$router.back()"
                        >
                            <b-icon icon="chevron-left" />
                            Retour
                        </b-btn>
                    </div>
                </b-col>
                <b-col>
                    <div class="text-right">
                        <b-btn
                            variant="primary"
                            :disabled="false"
                            @click="updateData"
                        >
                            Suivant
                            <b-icon icon="chevron-right" />
                        </b-btn>
                    </div>
                </b-col>
            </b-row>
        </template>
    </b-card>
</template>

<script>
const token = {xsrfCookieName: "csrftoken", xsrfHeaderName: "X-CSRFToken"};

import axios from "axios";

export default {
    props: {
        uuid: {
            type: String,
            default: "",
        }
    },
    data: function () {
        return {
            edit: false,
            has_father: null,
            hasFatherState: null,
            has_mother: null,
            hasMotherState: null,
            has_brotherhood: null,
            hasBrotherhoodState: null,
            responsible: null,
            responsibleState: null,
            familyRelationship: "",
            defaultResponsibleOptions: [
                { value: "father", text: "Père" },
                { value: "mother", text: "Mère" },
                { value: "student", text: "Élève (uniquement si seul)" },
                { value: "other", text: "Autre" },
            ]
        };
    },
    watch: {
        responsible: function (newVal, oldVal) {
            if (oldVal === "other") this.$store.commit("setOtherResponsible", null);
        },
        has_father: function (newVal, oldVal) {
            if (oldVal !== null && newVal !== oldVal) { this.responsible = null; }
        },
        has_mother: function (newVal, oldVal) {
            if (oldVal !== null && newVal !== oldVal) { this.responsible = null; }
        }
    },
    computed: {
        responsibleOptions: function () {
            let options = this.defaultResponsibleOptions;
            if (!this.isStudentAdult) {
                options = options.filter(o => o.value !== "student");
            }
            if (!this.has_father) {
                options = options.filter(o => o.value !== "father");
            }
            if (!this.has_mother) {
                options = options.filter(o => o.value !== "mother");
            }

            return options;
        },
        isStudentAdult: function () {
            if (!("uuid" in this.$store.state.subscription)) {
                return false;
            }

            if (this.$store.state.subscription.student_dn === "") {
                return true;
            }

            const dn = this.$store.state.subscription.student_dn;
            const extraction = Object.fromEntries(dn.split(",").map(kv => kv.split("=")));
            const year = parseInt(extraction.serialNumber.slice(0,2)) > 50 ? `19${extraction.serialNumber.slice(0,2)}` : `20${extraction.serialNumber.slice(0,2)}`;
            const month = parseInt(extraction.serialNumber.slice(2, 4));
            const day = parseInt(extraction.serialNumber.slice(4, 6));

            const diffDate = Date.now() - new Date(year, month, day); // Diff in millisecond.
            return diffDate / (365*24*3600*1000) >= 18;
        },
        isCompleted: function () {
            if (this.edit) {
                return false;
            }
            if ("is_completed" in this.$store.state.subscription) {
                return this.$store.state.subscription.is_completed;
            } else {
                return false;
            }
        },
    },
    methods: {
        updateData: function () {
            // Apellé au clic sur 'Suivant' -> calcule et commit dans la DB
            const models = [
                [this.responsible, "responsibleState"],
                [this.has_father, "hasFatherState"],
                [this.has_mother, "hasMotherState"],
                [this.has_brotherhood, "hasBrotherhoodState"],
            ];

            let missing = false;
            for (let i in models) {
                if (models[i][0] === null || models[i][0] === "") {
                    this[models[i][1]] = false;
                    missing = true;
                } else {
                    this[models[i][1]] = null;
                }
            }

            if (missing) {
                return;
            }

            let data = {
                has_father: this.has_father,
                has_mother: this.has_mother,
                has_brotherhood: this.has_brotherhood,
                responsible: this.responsible === "other" ? this.familyRelationship : this.responsible,
            };

            axios.patch(`/subscribe/api/subscription/${this.uuid}/`, data, token)
                .then(resp => {
                    this.$store.commit("updateSubscription", resp.data);
                    this.$router.push(`/identity/${this.uuid}/`);
                });
        },
        initData: function () {
            // Apellé au chargement de la page
            let sub = this.$store.state.subscription;
            if (sub.responsible !== "") {
                this.has_father = sub.has_father;
                this.has_mother = sub.has_mother;
                this.has_brotherhood = sub.has_brotherhood;
            }
            if (sub.responsible === "father"
                || sub.responsible === "mother"
                || sub.responsible === "") {
                this.responsible = sub.responsible;
            } else {
                this.responsible = "other";
                this.familyRelationship = sub.responsible;
            }
        }
    },
    updated: function () {
        // Apellé à chaque modification des valeurs des champs
        this.edit = JSON.parse((new URL(document.location)).searchParams.get("edit"));
    },
    mounted: function () {
        if (!("uuid" in this.$store.state.subscription)) {
            axios.get(`/subscribe/api/subscription/${this.uuid}/`)
                .then(resp => {
                    this.$store.commit("updateSubscription", resp.data);
                    this.initData();
                });
        } else {
            this.initData();
        }
    }
};
</script>

<style>

</style>
