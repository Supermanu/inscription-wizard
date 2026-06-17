
<template>
    <div>
        <b-card bg-variant="light">
            <b-form-group
                label-cols-lg="2"
                :label="label"
                label-size="lg"
                label-class="font-weight-bold pt-0"
                class="mb-0"
            >
                <b-form-row v-if="$store.state.otherAddresses.length > 0">
                    <b-col>
                        <b-form-group
                            label="Réutiliser une adresse encodée"
                            label-cols-sm="4"
                        >
                            <b-input-group>
                                <template #append>
                                    <b-btn
                                        variant="success"
                                        @click="useAddress"
                                    >
                                        Utiliser
                                    </b-btn>
                                </template>
                                <b-form-select
                                    v-model="otherAddress"
                                    :options="$store.state.otherAddresses"
                                >
                                    <template #first>
                                        <b-form-select-option
                                            :value="null"
                                            disabled
                                        >
                                            Choississez une adresse
                                        </b-form-select-option>
                                    </template>
                                </b-form-select>
                            </b-input-group>
                        </b-form-group>
                    </b-col>
                </b-form-row>
                <b-form-row>
                    <b-col
                        cols="12"
                        md="7"
                    >
                        <b-form-group
                            label="Rue"
                            :label-for="`${ukey}-street`"
                            label-cols-sm="3"
                            invalid-feedback="Le nom de la rue est requis"
                            :state="inputState.street"
                        >
                            <b-form-input
                                :id="`${ukey}-street`"
                                :value="value.street"
                                @input="update('street', $event)"
                                :state="inputState.street"
                                :readonly="isCompleted"
                            />
                        </b-form-group>
                    </b-col>
                    <b-col
                        cols="12"
                        md="3"
                        lg="3"
                    >
                        <b-form-group
                            label="N°"
                            :label-for="`${ukey}-street-number`"
                            label-cols-sm="3"
                            label-cols-md="3"
                            invalid-feedback="Le numéro de l'adresse est requis"
                            :state="inputState.street_number"
                        >
                            <b-form-input
                                :id="`${ukey}-street-number`"
                                :value="value.street_number"
                                @input="update('street_number', $event)"
                                :state="inputState.street_number"
                                :readonly="isCompleted"
                            />
                        </b-form-group>
                    </b-col>
                    <b-col>
                        <b-form-group
                            label="Boîte"
                            :label-for="`${ukey}-box-number`"
                            label-cols-sm="6"
                        >
                            <b-form-input
                                :id="`${ukey}-box-number`"
                                :value="value.box_number"
                                @input="update('box_number', $event)"
                                :readonly="isCompleted"
                            />
                        </b-form-group>
                    </b-col>
                </b-form-row>

                <b-form-row>
                    <b-col
                        cols="12"
                        md="5"
                    >
                        <b-form-group
                            label="Code postal"
                            :label-for="`${ukey}-postal`"
                            label-cols-sm="3"
                            label-cols-md="5"
                            invalid-feedback="Le code postal est requis et doit être composé de 4 chiffres"
                            :state="inputState.postal_code"
                        >
                            <b-form-input
                                :id="`${ukey}-postal`"
                                :value="value.postal_code"
                                @input="update('postal_code', $event)"
                                type="number"
                                min="1000"
                                max="9999"
                                :state="inputState.postal_code"
                                :readonly="isCompleted"
                            />
                        </b-form-group>
                    </b-col>
                    <b-col>
                        <b-form-group
                            label="Commune"
                            :label-for="`${ukey}-city`"
                            label-cols-sm="3"
                            invalid-feedback="La commune est requise"
                            :state="inputState.municipality"
                        >
                            <v-select
                                ref="municipality"
                                :options="municipalityOptions"
                                taggable
                                label="municipality"
                                :state="inputState.municipality"
                                @input="update('municipality', $event)"
                                :reduce="obj => obj.municipality"
                                :value="value.municipality"
                                :create-option="val => ({municipality: val})"
                            >
                                <template #no-options="">
                                    Ajoutez votre commune
                                </template>
                            </v-select>
                        </b-form-group>
                    </b-col>
                </b-form-row>
                <b-form-row>
                    <b-col>
                        <b-form-group
                            label="Localité"
                            :label-for="`${ukey}-city`"
                            label-cols-sm="3"
                            invalid-feedback="La localité est requise"
                            :state="inputState.locality"
                        >
                            <v-select
                                ref="locality"
                                :options="localityOptions"
                                taggable
                                label="locality"
                                :state="inputState.locality"
                                @input="update('locality', $event)"
                                :reduce="obj => obj.locality"
                                :value="value.locality"
                                :create-option="val => ({locality: val})"
                            >
                                <template #no-options="">
                                    Ajoutez votre localité
                                </template>
                            </v-select>
                        </b-form-group>
                    </b-col>
                </b-form-row>
            </b-form-group>
        </b-card>
    </div>
</template>

<script>
import axios from 'axios';
export default {
    props: {
        /** Header/Title of the address card. */
        label: {
            type: String,
            default: "Adresse"
        },
        /** Unique key identifier. */
        ukey: {
            type: String,
            default: "0"
        },
        value: {
            type: Object,
            default: () => {
                return {
                    street: "",
                    street_number: "",
                    box_number: "",
                    postal_code: "",
                    locality: "",
                    municipality: "",
                };
            }
        }
    },
    data: function () {
        return {
            edit: false,
            localityOptions: [],
            municipalityOptions: [],
            otherAddress: null,
            inputState: {
                street: null,
                street_number: null,
                postal_code: null,
                locality: null,
                municipality: null,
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
        update: function (key, value) {
            this.$emit("input", { ...this.value, [key]: value });
            if (key === "postal_code" && value.length === 4) {
                axios.get(`/subscribe/api/locality/?postal_code=${value}`)
                    .then(resp => {
                        this.municipalityOptions = resp.data;
                        this.localityOptions = resp.data;
                        this.$refs.municipality.$refs.search.focus();
                    });
            } else if (value && key === "municipality") {
                this.$refs.locality.$refs.search.focus();
            }
        },
        useAddress: function () {
            let copyAddress = Object.assign({}, this.otherAddress);
            delete copyAddress["id"];
            this.$emit("input", copyAddress);
        },
        checkAddressState: function (key) {
            if (!(key in this.value) || this.value[key] === "") {
                this.inputState[key] = false;
                return false;
            }

            this.inputState[key] = null;
            return true;
        },
        validateForm: function () {
            const addressKeys = [
                "street", "street_number", "postal_code", "locality", "municipality",
            ];

            if (!addressKeys.every(k => this.checkAddressState(k))) {
                return false;
            }

            if (isNaN(this.value.postal_code) || String(this.value.postal_code).length != 4) {
                this.inputState.postal_code = false;
                return false;
            }

            return true;
        }
    },
    mounted: function () {
        this.edit = JSON.parse((new URL(document.location)).searchParams.get("edit"));
        
        setTimeout(() => {
            if (this.value.postal_code) {
                axios.get(`/subscribe/api/locality/?postal_code=${this.value.postal_code}`)
                    .then(resp => {
                        this.municipalityOptions = resp.data;
                        this.localityOptions = resp.data;
                    });
            }
        }, 1000);
    }
};
</script>

<style>
</style>
