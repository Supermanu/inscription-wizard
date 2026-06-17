<template>
    <b-card title="Santé">
        <div v-if="showInsurance">
            <b-form-group
                label="Nom"
                label-cols-md="3"
                content-cols-md="5"
            >
                <b-input
                    v-model="name"
                    placeholder="Nom de la mutuelle"
                    :readonly="isCompleted"
                />
            </b-form-group>
            <b-form-group
                label-cols-md="3"
                content-cols-md="5"
                label="Titulaire"
            >
                <b-input
                    v-model="tenure"
                    placeholder="Titulaire"
                    :readonly="isCompleted"
                />
            </b-form-group>
            <b-form-group
                label-cols-md="3"
                content-cols-md="5"
                label="Numéro d'affiliation"
            >
                <b-input
                    v-model="membershipId"
                    placeholder="Numéro d'affiliation"
                    :readonly="isCompleted"
                />
            </b-form-group>
        </div>
        <b-form-group
            label="Informations complémentaires"
        >
            <b-form-textarea
                v-model="healthComment"
                placeholder="Indiquez ici les éventuels problèmes de santé, d'allergie, etc."
                :readonly="isCompleted"
            />
        </b-form-group>
        <b-form-group
            label="Autres informations"
        >
            <b-form-checkbox
                v-model="integration"
                name="integration"
                switch
                :disabled="isCompleted"
            >
                L'élève est-il en intégration ?
            </b-form-checkbox>
            <b-form-checkbox
                v-model="learningTrouble"
                name="learning-trouble"
                switch
                :disabled="isCompleted"
            >
                Est-ce que votre enfant a un trouble d'apprentissage spécifique ?
            </b-form-checkbox>
            <b-form-checkbox
                v-model="troubleResponse"
                name="trouble-response"
                switch
                :disabled="isCompleted"
            >
                A-t-il besoin d'aménagements raisonnables ?
            </b-form-checkbox>
            <b-alert
                :show="troubleResponse || learningTrouble"
                variant="warning"
            >
                Si oui, il est impératif de venir à l'inscription avec le bilan médical ou paramédical attestant du trouble et les aménagements proposés
            </b-alert>
            <b-form-checkbox
                v-model="fleNeeded"
                name="fle-needed"
                switch
                :disabled="isCompleted"
            >
                La langue française n'est pas maîtrisée et votre enfant a besoin de cours de Français (langue étrangère) ?
            </b-form-checkbox>
        </b-form-group>
        <b-alert show>
            Un courriel de
            <span v-if="hasUsedIdCard">confirmation</span>
            <span v-else>validation</span>
            sera envoyé vers <strong>{{ responsibleEmail }}</strong>.
            Si celui-ci n'est pas correct, vous pouvez retourner au formulaire par
            <b-link :to="responsibleLink">ce lien</b-link>.
        </b-alert>
        <b-alert
            :show="error"
            variant="error"
        >
            En cas de problème, n'hésitez pas à nous contacter à <a href="mailto:inscription@idbbxl.com">inscription@idbbxl.com</a>
        </b-alert>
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
            name: "",
            tenure: "",
            membershipId: "",
            showInsurance: false,
            healthComment: "",
            speechTherapist: false,
            integration: false,
            learningTrouble: false,
            troubleResponse: false,
            fleNeeded: false,
            error: false,
            responsibleEmail: "",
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
        hasUsedIdCard: function () {
            if ("uuid" in this.$store.state.subscription) {
                return this.$store.state.subscription.student_dn.length > 0;
            }
            return false;
        },
        responsible: function () {
            if ("uuid" in this.$store.state.subscription) {
                switch (this.$store.state.subscription.responsible) {
                case "father":
                    return ["father", "father"];
                case "mother":
                    return ["mother", "mother"];
                case "student":
                    return ["student", ""];
                default:
                    return ["other_responsible", "responsible"];
                }
            }
            return "";
        },
        responsibleLink: function () {
            let link = "/identity";
            if (this.responsible[0] !== "student") {
                link += "-" + this.responsible[1];
            }
            return link + `/${this.uuid}/`;
        }
    },
    methods: {
        updateData: function () {
            this.$emit("loading");
            let data = {
                health_comment: this.healthComment,
                speech_therapist: this.speechTherapist,
                integration: this.integration,
                learning_trouble: this.learningTrouble,
                trouble_response: this.troubleResponse,
                fle_needed: this.fleNeeded,
            };
            if (!this.$store.state.subscription.is_completed && this.hasUsedIdCard) {
                data.is_completed = true;
            }
            axios.patch(`/subscribe/api/subscription/${this.uuid}/`, data, token)
                .then(() => {
                    if (!this.hasUsedIdCard) {
                        axios.post(`/subscribe/api/confirm/${this.uuid}/`, {}, token)
                            .then(() => {
                                this.$emit("ready");
                                this.$router.push(`/confirm/${this.uuid}/`);
                            })
                            .catch(() => {
                                this.$emit("ready");
                                this.error = true;
                            });
                    } else {
                        this.$emit("ready");
                        this.$router.push(`/appointment/${this.uuid}/`);
                    }
                });
        }
    },
    updated: function () {
        this.edit = JSON.parse((new URL(document.location)).searchParams.get("edit"));
    },
    mounted: function () {
        this.$emit("loading");
        if (!("uuid" in this.$store.state.subscription)) {
            axios.get(`/subscribe/api/subscription/${this.uuid}/`)
                .then(resp => {
                    this.$store.commit("updateSubscription", resp.data);
                    this.healthComment = resp.data.health_comment;
                    this.speechTherapist = resp.data.speech_therapist;
                    this.integration = resp.data.integration;
                    this.learningTrouble = resp.data.learning_trouble;
                    this.troubleResponse = resp.data.trouble_response;
                    this.fleNeeded = resp.data.fle_needed;
                    const responsibleId = this.$store.state.subscription[this.responsible[0]];
                    axios.get(`/subscribe/api/person/${responsibleId}/`)
                        .then(resp => {
                            this.responsibleEmail = resp.data.email;
                            this.$emit("ready");
                        });
                });
        } else {
            this.healthComment = this.$store.state.subscription.health_comment;
            this.integration = this.$store.state.subscription.integration;
            this.learningTrouble = this.$store.state.subscription.learning_trouble;
            this.troubleResponse = this.$store.state.subscription.trouble_response;
            this.fleNeeded =  this.$store.state.subscription.fle_needed;
            const responsibleId = this.$store.state.subscription[this.responsible[0]];
            axios.get(`/subscribe/api/person/${responsibleId}/`)
                .then(resp => {
                    this.responsibleEmail = resp.data.email;
                    this.$emit("ready");
                })
                .catch(() => {
                    this.$emit("ready");
                    alert("Aucun responsable n'a été trouvé !");
                });
        }
    }
};
</script>
