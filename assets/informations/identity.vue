<template>
    <b-card :title="`Identité (${personTypeText})`">
        <b-form-group
            label="Nom et prénom"
            label-cols-md="3"
        >
            <b-input-group>
                <b-form-input
                    :id="`${personType}-last_name`"
                    placeholder="Nom"
                    v-model="identity.last_name"
                    :readonly="isNameReadOnly || isCompleted"
                    :state="inputState.last_name"
                />
                <b-form-input
                    :id="`${personType}-first_name`"
                    placeholder="Prénom"
                    v-model="identity.first_name"
                    :readonly="isNameReadOnly || isCompleted"
                    :state="inputState.first_name"
                />
            </b-input-group>
        </b-form-group>

        <div v-if="personType !== 'student'">
            <b-form-group
                label="Date de naissance"
                label-for="birthdate"
                label-cols-md="3"
                content-cols-md="5"
                :state="inputState.birth_date"
                invalid-feedback="Une date de naissance est requis."
            >
                <b-form-input
                    type="date"
                    id="birthdate"
                    show-decade-nav
                    v-model="identity.birth_date"
                    :state="inputState.birth_date"
                    :readonly="isNameReadOnly || isCompleted"
                />
            </b-form-group>
            <b-form-group
                label="Lieu de naissance"
                label-for="birthplace"
                label-cols-md="3"
                content-cols-md="5"
                :state="inputState.birth_place"
                invalid-feedback="Le lieu de naissance est requis."
            >
                <b-input
                    id="birthplace"
                    placeholder="Lieu de naissance"
                    v-model="identity.birth_place"
                    :state="inputState.birth_place"
                    :readonly="isCompleted"
                />
            </b-form-group>
        </div>
        
        <div v-if="personType === 'student'">
            <b-form-group
                label="Genre"
                label-for="gender"
                label-cols-md="3"
                content-cols-md="5"
                :state="inputState.gender"
                invalid-feedback="Vous devez choisir un genre."
            >
                <b-form-radio-group
                    id="gender"
                    v-model="studentInfo.gender"
                    :state="inputState.gender"
                    :readonly="isNameReadOnly || isCompleted"
                >
                    <b-form-radio value="Femme">
                        Femme
                    </b-form-radio>
                    <b-form-radio value="Homme">
                        Homme
                    </b-form-radio>
                </b-form-radio-group>
            </b-form-group>
            <b-form-group
                label="Date de naissance"
                label-for="birthdate"
                label-cols-md="3"
                content-cols-md="5"
                :state="inputState.birth_date"
                invalid-feedback="Une date de naissance est requis."
            >
                <b-form-input
                    type="date"
                    id="birthdate"
                    show-decade-nav
                    v-model="studentInfo.birth_date"
                    :state="inputState.birth_date"
                    :readonly="isNameReadOnly || isCompleted"
                />
            </b-form-group>
            <b-form-group
                label="Lieu de naissance"
                label-for="birthplace"
                label-cols-md="3"
                content-cols-md="5"
                :state="inputState.birth_place"
                invalid-feedback="Le lieu de naissance est requis."
            >
                <b-input
                    id="birthplace"
                    placeholder="Lieu de naissance"
                    v-model="studentInfo.birth_place"
                    :state="inputState.birth_place"
                    :readonly="isCompleted"
                />
            </b-form-group>
            <b-form-group
                label="Pays de naissance"
                label-for="birthcountry"
                label-cols-md="3"
                content-cols-md="5"
                invalid-feedback="Le pays de naissance est requis."
                :state="inputState.birth_country_obj"
            >
                <v-select
                    v-model="studentInfo.birth_country_obj"
                    :state="inputState.birth_country_obj"
                    :readonly="isCompleted"
                    :options="countryOptions"
                    :filterable="false"
                    @search="searchCountries"
                    label="country"
                >
                    <template #no-options="{ search }">
                        <span v-if="search.length === 0">Rechercher un pays.</span>
                        <span v-else>Aucune correspondance trouvée</span>
                    </template>
                </v-select>
            </b-form-group>
            <b-form-group label="Documents d'identité">
                <b-form-radio
                    v-model="id_document"
                    value="id_card"
                >
                    Carte d'identité belge
                </b-form-radio>
                <b-form-radio
                    v-model="id_document"
                    value="other"
                >
                    Document d'identité autre/temporaire (permis de séjour, etc)
                </b-form-radio>
            </b-form-group>
            <b-card
                no-body
                class="p-2 mb-2"
                v-show="id_document === 'id_card'"
            >
                <b-form-group
                    label="Numéro de carte d'identité"
                    label-for="identity-id"
                    label-cols-md="3"
                    content-cols-md="5"
                    invalid-feedback="Le numéro de carte d'identité est invalide"
                    :state="inputState.identity_id"
                >
                    <b-input
                        id="identity-id"
                        placeholder="XXX-XXXXXXX-YY"
                        v-model="studentInfo.identity_id"
                        :state="inputState.identity_id"
                        :readonly="isCompleted"
                        @blur="validateIdentityId"
                    />
                </b-form-group>

                <b-form-group
                    label="Numéro national"
                    label-for="national-number"
                    label-cols-md="3"
                    content-cols-md="5"
                    invalid-feedback="Le numéro de national est invalide"
                    :state="inputState.national_id"
                >
                    <b-input
                        id="national-number"
                        placeholder="AA.MM.JJ-SSS.NC"
                        v-model="studentInfo.national_id"
                        :state="inputState.national_id"
                        :readonly="isNameReadOnly || isCompleted"
                        @blur="validateNatNumber"
                    />
                </b-form-group>

                <b-form-group
                    label="Date de Validité"
                    label-for="identity-id"
                    label-cols-md="3"
                    content-cols-md="5"
                    invalid-feedback="La date de validité de la carte d'identité est requise."
                    :state="inputState.validity_id"
                >
                    <b-form-input
                        type="date"
                        id="validity-id"
                        show-decade-nav
                        v-model="studentInfo.validity_id"
                        :state="inputState.validity_id"
                        :readonly="isCompleted"
                    />
                </b-form-group>
            </b-card>
            <b-card
                no-body
                class="p-2 mb-2"
                v-show="id_document === 'other'"
            >
                <b-form-group
                    label="Document d'identité en attente"
                    description="Si carte d'identité étrangère, indiquez le numéro national. Pour un passeport, indiquez le numéro du passeport."
                    label-for="other-id-document"
                    label-cols-md="3"
                    content-cols-md="5"
                    :state="inputState.other_id_document"
                    invalid-feedback="Veuillez indiquer le type de document temporaire."
                >
                    <b-input
                        id="other-id-document"
                        placeholder="Carte d'identité non belge, permis de séjour, etc."
                        v-model="studentInfo.other_id_document"
                        :state="inputState.other_id_document"
                        :readonly="isNameReadOnly || isCompleted"
                    />
                </b-form-group>
            </b-card>
        </div>
        <b-form-group
            label="Nationalité (pays)"
            :label-for="`${personType}-nationality`"
            label-cols-md="3"
            content-cols-md="5"
            invalid-feedback="La nationalité est requise."
            :state="inputState.nationality"
        >
            <v-select
                v-model="identity.nationality"
                :state="inputState.nationality"
                :readonly="isCompleted"
                :options="countryOptions"
                :filterable="false"
                @search="searchCountries"
                label="country"
                :reduce="country => country.acronym"
            >
                <template #no-options="{ search }">
                    <span v-if="search.length === 0">Rechercher un pays.</span>
                    <span v-else>Aucune correspondance trouvée</span>
                </template>
            </v-select>
        </b-form-group>
        <b-form-group
            label="Téléphone domicile"
            :label-for="`${personType}-phone-home`"
            label-cols-md="3"
            content-cols-md="5"
        >
            <b-input
                :id="`${personType}-phone-home`"
                placeholder="Numéro de téléphone du domicile"
                v-model="identity.phone_home"
                :readonly="isCompleted"
            />
        </b-form-group>
        <b-form-group
            v-if="personType !== 'student'"
            label="Téléphone au travail"
            :label-for="`${personType}-phone-work`"
            label-cols-md="3"
            content-cols-md="5"
        >
            <b-input
                :id="`${personType}-phone-work`"
                placeholder="Numéro de téléphone au travail"
                v-model="identity.phone_work"
                :readonly="isCompleted"
            />
        </b-form-group>
        <b-form-group
            label="GSM"
            :label-for="`${personType}-mobile`"
            label-cols-md="3"
            content-cols-md="5"
            invalid-feedback="Un numéro de GSM est requis."
            :state="inputState.mobile_phone"
        >
            <b-input
                :id="`${personType}-mobile`"
                placeholder="Numéro de GSM"
                v-model="identity.mobile_phone"
                :state="inputState.mobile_phone"
                :readonly="isCompleted"
            />
        </b-form-group>
        <b-form-group
            label="Courriel"
            :label-for="`${personType}-email`"
            label-cols-md="3"
            content-cols-md="5"
            invalid-feedback="Un courriel valide est requis."
            :state="inputState.email"
        >
            <b-input
                :id="`${personType}-email`"
                type="email"
                placeholder="Courriel"
                v-model="identity.email"
                :state="inputState.email"
                :readonly="isCompleted"
            />
        </b-form-group>
        <b-form-group
            label="Confirmation du courriel"
            :label-for="`${personType}-email`"
            label-cols-md="3"
            content-cols-md="5"
            invalid-feedback="Les courriels doivent être identique."
            :state="inputState.confirmEmail"
        >
            <b-input
                :id="`${personType}-email`"
                type="email"
                placeholder="Réécrivez votre courriel"
                v-model="confirmEmail"
                :state="inputState.confirmEmail"
                :readonly="isCompleted"
            />
        </b-form-group>
        <address-form
            :label="`Adresse (${personTypeText})`"
            :ukey="personType"
            v-model="address"
            ref="address"
        />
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

import Inputmask from "inputmask";

import AddressForm from "../address/address_form.vue";
import "vue-select/dist/vue-select.css";

export default {
    props: {
        personType: {
            type: String,
            default: "student"
        },
        uuid: {
            type: String,
            default: "",
        }
    },
    data: function () {
        return {
            edit: false,
            countryOptions: [],
            id_document: "id_card",
            identity: {
                last_name: "",
                first_name: "",
                birth_date: null,
                birth_place: null,
                nationality: "",
                phone_home: "",
                phone_work: "",
                mobile_phone: "",
                email: "",
                address: null,
            },
            confirmEmail: "",
            studentInfo: {
                gender: null,
                birth_date: "",
                birth_place: "",
                birth_country_obj: null,
                identity_id: "",
                national_id: "",
                validity_id: "",
                other_id_document: "",
            },
            address: {},
            inputState: {
                last_name: null,
                first_name: null,
                nationality: null,
                phone_home: null,
                phone_work: null,
                mobile_phone: null,
                email: null,
                address: null,
                birth_date: null,
                birth_place: null,
                birth_country_obj: null,
                identity_id: null,
                national_id: null,
                validity_id: null,
                confirmEmail: null,
                other_id_document: null,
                gender: null,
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
        isNameReadOnly: function () {
            if (this.edit) {
                return false;
            }

            if (this.$store.state.subscription.student_dn === "") {
                return false;
            }

            if (this.personType === "student" || this.personType === "responsible") {
                return true;
            }

            if (this.personType === this.$store.state.subscription.responsible) {
                return true;
            }

            return false;
        },
        personTypeText: function () {
            switch (this.personType) {
            case "student":
                return "Élève";
            case "father":
                return "Père";
            case "mother":
                return "Mère";
            default:
                return this.$store.state.subscription.responsible;
            }
        },
        isOtherResponsible: function () {
            return (
                this.$store.state.subscription.responsible !== "mother"
                && this.$store.state.subscription.responsible !== "father"
                && this.$store.state.subscription.responsible !== "student"
            );
        },
        nextPage: function () {
            if (this.personType === "student") {
                if (this.$store.state.subscription.has_father) {
                    return `/identity-father/${this.uuid}/`;
                } else if (this.$store.state.subscription.has_mother) {
                    return `/identity-mother/${this.uuid}/`;
                } else if (this.isOtherResponsible) {
                    return `/identity-responsible/${this.uuid}/`;
                }
            } else if (this.personType === "father") {
                if (this.$store.state.subscription.has_mother) {
                    return `/identity-mother/${this.uuid}/`;
                } else if (this.isOtherResponsible) {
                    return `/identity-responsible/${this.uuid}/`;
                }
            } else if (this.personType === "mother") {
                if (this.isOtherResponsible) {
                    return `/identity-responsible/${this.uuid}/`;
                }
            }
            return `/scholar-history/${this.uuid}/`;
        },
    },
    watch: {
        personType: function () {
            this.prefill();
        },
        id_document: function (newVal) {
            if (newVal === "id_card") {
                this.setMask();
            } else {
                this.unsetMask();
            }
        },
        "studentInfo.birth_country_obj.id": function(newVal) {
            this.studentInfo.birth_country_obj_id = newVal;
        },
    },
    methods: {
        searchCountries: function (search) {
            axios.get(`/subscribe/api/country/?search=${search}`)
                .then(resp => {
                    this.countryOptions = resp.data;
                });
        },
        resetForm: function () {
            Object.assign(this.$data, this.$options.data.apply(this));
        },
        checkStudentState: function (key) {
            if (!this.studentInfo[key] || (typeof(this.studentInfo[key]) === "string" && this.studentInfo[key].trim() === "")) {
                this.inputState[key] = false;
                return false;
            }

            this.inputState[key] = null;
            return true;
        },
        checkIdentityState: function (key) {
            if (!this.identity[key] || this.identity[key].trim() === "") {
                this.inputState[key] = false;
                return false;
            }

            this.inputState[key] = null;
            return true;
        },
        validateIdentityId: function () {
            const value = this.studentInfo.identity_id;

            // Si le champ est vide -> pas bon
            if (!value || value.trim() === "") { 
                this.inputState.identity_id = false; return false; }

            // Retire les tirets : 123-1234567-12 => 123123456712
            const digits = value.replace(/-/g, "");
            // Vérifie qu'on a bien 12 chiffres
            if (digits.length !== 12 || !/^\d+$/.test(digits)) {
                this.inputState.identity_id = false; return false; }

            // conversion numérique du contenu
            const serialNumber = digits.substring(0, 10);
            const checksum = parseInt(digits.substring(10, 12), 10);

            // Calcul du modulo 97
            let expectedChecksum = parseInt(serialNumber, 10) % 97;
            if (expectedChecksum === 0) { expectedChecksum = 97; }

            // Vérification finale du modulo
            const isValid = checksum === expectedChecksum;
            this.inputState.identity_id = isValid;
            return isValid;
        },
        validateNatNumber: function() {
            const value = this.studentInfo.national_id;

            // Vide -> pas bon
            if (!value || value.trim() === "") {
                this.inputState.national_id = false; return false; }

            // Retire les séparateurs éventuels
            const digits = value.replace(/[\s.-]/g, "");
            // Vérifie qu'on a bien 11 chiffres
            if (!/^\d{11}$/.test(digits)) {
                this.inputState.national_id = false; return false; }

            // conversion numérique du contenu
            const fullNumber = digits.substring(0, 9);
            const checksum = parseInt(digits.substring(9, 11), 10);

            // Calcul du checksum belge standard :
            const computeChecksum = (num) => {
                const mod = parseInt(num, 10) % 97;
                const result = 97 - mod;
                // si 0 → devient 97
                return result === 0 ? 97 : result;
            };

            // Cas des élèves nés avant 2000
            let expected = computeChecksum(fullNumber);
            let isValid = expected === checksum;
            
            // Cas des élèves nés après 2000 -> on doit ajouter un 2 devant les 9 chiffres
            if (!isValid) {
                const withTwo = "2" + fullNumber;
                expected = computeChecksum(withTwo);
                isValid = expected === checksum;
            }

            this.inputState.national_id = isValid;
            return isValid;
        },
        validateForm: function () {
            if (this.personType === "student") {
                let studentKeys = [
                    "birth_date", "birth_place", "birth_country_obj", "gender"
                ];

                if (this.id_document === "id_card") {
                    studentKeys.push("identity_id");
                    studentKeys.push("national_id");
                    studentKeys.push("validity_id");
                } else if (this.id_document === "other") {
                    studentKeys.push("other_id_document");
                }

                if (!studentKeys.every(k => this.checkStudentState(k))) {
                    return false;
                }
                if (this.id_document === "id_card") {
                    if (!this.validateIdentityId()) {
                        return false;
                    }
                    if (!this.validateNatNumber()) {
                        return false;
                    }
                    if (this.studentInfo.validity_id.endsWith("_")) {
                        this.inputState.validity_id = false;
                        return false;
                    }
                }
            }

            let identityKeys = [
                "last_name", "first_name", "nationality", "mobile_phone", "email"
            ];

            if (!identityKeys.every(k => this.checkIdentityState(k))) {
                return false;
            }

            if (this.identity.mobile_phone.endsWith("_")) {
                this.inputState.mobile_phone = false;
                return false;
            }

            if (this.identity.email !== this.confirmEmail) {
                this.inputState.confirmEmail = false;
                return false;
            }

            if (!this.$refs.address.validateForm()) {
                return false;
            }

            return true;
        },
        updateAddress: function () {
            return new Promise ((success) => {
                if (!("id" in this.address)) {
                    axios.post("/subscribe/api/address/", this.address, token)
                        .then(resp => {
                            this.address = resp.data;
                            this.identity.address = resp.data.id;
                            this.$store.commit("addAddress", { address: resp.data, person: this.personType });
                            success();
                        });
                } else {
                    axios.put(`/subscribe/api/address/${this.address.id}/`, this.address, token)
                        .then(resp => {
                            this.$store.commit("addAddress", { address: resp.data, person: this.personType });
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
                    const person = ["father", "mother", "student"].includes(this.personType) ? this.personType : "other_responsible";
                    if (this.$store.state.subscription[person]) {
                        let promises = [axios.put(`/subscribe/api/person/${this.$store.state.subscription[person]}/`, this.identity, token)];
                        if (person === "student") {
                            promises.push(axios.put(`/subscribe/api/studentinfo/${this.$store.state.subscription.student_info}/`, this.studentInfo, token));
                        }
                        Promise.all(promises)
                            .then(() => {
                                this.resetForm();
                                this.$router.push(this.nextPage);
                            })
                            .catch(err => {
                                if ("email" in err.response.data) {
                                    this.inputState.email = false;
                                } else {
                                    this.inputState.email = null;
                                }
                            });
                    } else {
                        let promises = [axios.post("/subscribe/api/person/", this.identity, token)];
                        if (this.personType === "student") {
                            promises.push(axios.post("/subscribe/api/studentinfo/", this.studentInfo, token));
                        }
                        Promise.all(promises)
                            .then(resps => {
                                let dataSub = {
                                    [person]: resps[0].data.id
                                };
                                if (this.personType === "student") {
                                    dataSub.student_info = resps[1].data.id;
                                }
                                axios.patch(`/subscribe/api/subscription/${this.uuid}/`, dataSub, token)
                                    .then(resp => {
                                        this.$store.commit("updateSubscription", resp.data);
                                        this.resetForm();
                                        this.$router.push(this.nextPage);
                                    });
                            })
                            .catch(err => {
                                if ("email" in err.response.data) {
                                    this.inputState.email = false;
                                } else {
                                    this.inputState.email = null;
                                }
                            });
                    }
                });
        },
        prefill: function () {
            if (this.isNameReadOnly) {
                const dn = this.personType === "student" ? this.$store.state.subscription.student_dn : this.$store.state.subscription.responsible_dn;
                const extraction = Object.fromEntries(dn.split(",").map(kv => kv.split("=")));
                this.identity.last_name = extraction.SN;
                this.identity.first_name = extraction.GN;
                this.studentInfo.national_id = extraction.serialNumber;
                // Birthdate
                const year = parseInt(extraction.serialNumber.slice(0,2)) > 50 ? `19${extraction.serialNumber.slice(0,2)}` : `20${extraction.serialNumber.slice(0,2)}`;
                const month = extraction.serialNumber.slice(2, 4);
                const day = extraction.serialNumber.slice(4, 6);
                this.studentInfo.birth_date = `${year}-${month}-${day}`;
            }

            let person = null;
            if (this.personType === "student") {
                if ("student" in this.$store.state.subscription) {
                    person = this.$store.state.subscription.student;
                }
                if (this.$store.state.subscription.student_info) {
                    axios.get(`/subscribe/api/studentinfo/${this.$store.state.subscription.student_info}/`)
                        .then(resp => {
                            this.studentInfo = resp.data;
                            if (this.studentInfo.other_id_document.length > 0) {
                                this.id_document = "other";
                            }
                        });
                }
            } else if (this.personType === "father" || this.personType === "mother") {
                if (this.personType in this.$store.state.subscription) {
                    person = this.$store.state.subscription[this.personType];
                }
            } else {
                if ("other_responsible" in this.$store.state.subscription) {
                    person = this.$store.state.subscription.other_responsible;
                }
            }
            if (person) {
                axios.get(`/subscribe/api/person/${person}/`)
                    .then(resp => {
                        this.identity = resp.data;
                        this.confirmEmail = this.identity.email;
                        axios.get(`/subscribe/api/address/${resp.data.address}/`)
                            .then(respAdd => {
                                this.address = respAdd.data;
                            });
                    });
            } 
        },
        setMask: function () {
            let identityIdInput = document.getElementById("identity-id");
            let nationalNumberInput = document.getElementById("national-number");
            if (identityIdInput) {
                Inputmask("999-9999999-99").mask(identityIdInput);
            }
            if (nationalNumberInput) {
                Inputmask("99.99.99-999.99").mask(nationalNumberInput);
            }
        },
        unsetMask: function () {
            let identityIdInput = document.getElementById("identity-id");
            let nationalNumberInput = document.getElementById("national-number");
            if (nationalNumberInput && nationalNumberInput.inputmask) {
                nationalNumberInput.inputmask.remove();
            }
            if (identityIdInput && identityIdInput.inputmask) {
                identityIdInput.inputmask.remove();
            }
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
                    this.prefill();
                });
        } else {
            this.prefill();
        }
        if (this.personType === "student") {
            this.setMask();
        }

        let mobileInput = document.getElementById(`${this.personType}-mobile`);
        Inputmask("9999.99.99.99").mask(mobileInput);
    },
    components: {
        AddressForm,
    }
};
</script>

<style>
</style>
