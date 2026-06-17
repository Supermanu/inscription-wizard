<template>
    <b-card
        title="Adresse précise de la dernière école fréquentée (VOIR LE BULLETIN)"
    >
        <b-form-group
            label="Nom de l'école"
            label-for="last-school-name"
            label-cols-md="3"
            invalid-feedback="Le nom de l'école est requis."
            :state="inputState.name"
        >
            <b-form-input
                id="last-school-name"
                v-model="name"
                :state="inputState.name"
                :readonly="isCompleted"
            />
        </b-form-group>
        <b-form-group
            label="Établissement scolaire dans un pays étranger"
            invalid-feedback="Spécifier une réponse."
            :state="inputState.foreignSchool"
        >
            <b-form-radio-group
                v-model="foreignSchool"
                :disabled="isCompleted"
            >
                <b-form-radio :value="true">
                    Oui
                </b-form-radio>
                <b-form-radio :value="false">
                    Non
                </b-form-radio>
            </b-form-radio-group>
        </b-form-group>
        <address-form
            v-if="foreignSchool === false"
            label="Adresse de l'école"
            key="school"
            v-model="schoolAddress"
            ref="address"
            :readonly="isCompleted"
        />
        <b-alert :show="foreignSchool">
            <p>
                Si votre enfant étudie actuellement dans un pays autre que la Belgique,
                vous devez introduire une <strong>demande d’équivalence</strong> auprès de la communauté française.
            </p>
            <p>
                Sans cela, il est impossible de déterminer dans quelle classe nous pouvons l’inscrire.
            </p>
            <p>
                <strong>Documents à fournir à l’école le plus tôt possible:</strong>
            </p>
            <ul>
                <li>
                    Les bulletins originaux des 3 dernières années scolaires (20/21, 21/22 et22/23), avec le relevé des points et la décision de fin d’année.
                </li>
                <li>
                    Les documents qui ne sont pas en français ou en anglais doivent être traduits par un traducteur juré
                </li>
                <li>
                    Une copie de la carte d’identité de l’élève ou un extrait d’acte de naissance
                </li>
                <li>
                    La preuve de l’exécution du paiement des frais de 76€ sur le compte BE02 0682 1350 8040
                    au nom de asbl Centre scolaire Don Bosco
                </li>
            </ul>
        </b-alert>
        <b-form-group
            label="L'élève a-t-il été exclu de cette école ?"
            label-for="last-school-excluded"
            class="mt-2"
            invalid-feedback="Vous devez spécifier si l'élève a été exclu."
            :state="inputState.excluded"
        >
            <b-form-radio-group
                id="last-school-excluded"
                v-model="excluded"
                :state="inputState.excluded"
                :disabled="isCompleted"
            >
                <b-form-radio value="true">
                    Oui
                </b-form-radio>
                <b-form-radio value="false">
                    Non
                </b-form-radio>
            </b-form-radio-group>
        </b-form-group>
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

import AddressForm from "../address/address_form.vue";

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
            name: "",
            excluded: null,
            schoolAddress: {
                street: "",
                street_number: "",
                postal_code: "",
                locality: "",
            },
            foreignSchool: null,
            inputState: {
                name: null,
                excluded: null,
                foreignSchool: null,
            }
        };
    },
    computed: {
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
        validateForm: function () {
            if (this.name === "") {
                this.inputState.name = false;
                return false;
            } else {
                this.inputState.name = null;
            }

            if (this.foreignSchool === null) {
                this.inputState.foreignSchool = false;
            } else {
                this.inputState.foreignSchool = null;
            }

            if (this.excluded === null) {
                this.inputState.excluded = false;
                return false;
            } else {
                this.inputState.excluded = null;
            }

            if (!this.foreignSchool && !this.$refs.address.validateForm()) {
                return false;
            }

            return true;
        },
        updateAddress: function () {
            return new Promise ((success) => {
                if (this.foreignSchool) {
                    if ("id" in this.schoolAddress) {
                        delete this.schoolAddress.id;
                    }
                    success();
                    return;
                }
                if (!("id" in this.schoolAddress)) {
                    axios.post("/subscribe/api/address/", this.schoolAddress, token)
                        .then(resp => {
                            this.schoolAddress = resp.data;
                            success();
                        });
                } else {
                    axios.put(`/subscribe/api/address/${this.schoolAddress.id}/`, this.schoolAddress, token)
                        .then(() => {
                            success();
                        });
                }
            });
        },
        updateData: function () {
            if (!this.validateForm()) {
                return;
            }

            this.updateAddress()
                .then(() => {
                    const data = {
                        name: this.name,
                        address: "id" in this.schoolAddress ? this.schoolAddress.id : null,
                        foreign_school: this.foreignSchool,
                        excluded: this.excluded,
                    };
                    if (this.$store.state.subscription.last_school) {
                        axios.put(`/subscribe/api/lastschool/${this.$store.state.subscription.last_school}/`, data, token)
                            .then(() => this.$router.push(`/family/${this.uuid}`));
                    } else {
                        axios.post("/subscribe/api/lastschool/", data, token)
                            .then(resp => {
                                axios.patch(`/subscribe/api/subscription/${this.uuid}/`, { last_school: resp.data.id }, token)
                                    .then(resp => {
                                        this.$store.commit("updateSubscription", resp.data);
                                        this.$router.push(`/family/${this.uuid}`);
                                    });
                            });
                    }
                });
        }
    },
    updated: function () {
        this.edit = JSON.parse((new URL(document.location)).searchParams.get("edit"));
    },
    mounted: function () {
        if (!("uuid" in this.$store.state.subscription)) {
            axios.get(`/subscribe/api/subscription/${this.uuid}/`)
                .then(resp => {
                    this.$store.commit("updateSubscription", resp.data);
                    axios.get(`/subscribe/api/lastschool/${this.$store.state.subscription.last_school}/`)
                        .then(resp => {
                            this.name = resp.data.name;
                            this.foreignSchool = resp.data.foreign_school;
                            this.excluded = resp.data.excluded;
                            if (!this.foreignSchool) {
                                axios.get(`/subscribe/api/address/${resp.data.address}/`)
                                    .then(respAdd => {
                                        this.schoolAddress = respAdd.data;
                                    });
                            }
                        });
                });
        } else {
            if (this.$store.state.subscription.last_school) {
                axios.get(`/subscribe/api/lastschool/${this.$store.state.subscription.last_school}/`)
                    .then(resp => {
                        this.name = resp.data.name;
                        this.foreignSchool = resp.data.foreign_school;
                        this.excluded = resp.data.excluded;
                        if (!this.foreignSchool) {
                            axios.get(`/subscribe/api/address/${resp.data.address}/`)
                                .then(respAdd => {
                                    this.schoolAddress = respAdd.data;
                                });
                        }
                    });
            }
        }
    },
    components: {
        AddressForm,
    }
};
</script>

<style>

</style>
