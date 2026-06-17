<template>
    <b-card title="Confirmation">
        <b-card-body>
            Un courriel contenant un lien de confirmation a été envoyé au responsable de l'élève.
            Veuillez cliquer sur celui-ci pour finaliser la pré-inscription.
            <b-alert show>
            Un courriel de validation a été envoyé vers <strong>{{ responsibleEmail }}</strong>.
            Si celui-ci n'est pas correct, vous pouvez retourner au formulaire par
            <b-link :to="responsibleLink">ce lien</b-link>.
        </b-alert>
        </b-card-body>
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
            </b-row> 
        </template>
    </b-card>
</template>

<script>
import axios from "axios";

export default {
    props: {
        uuid: {
            type: String,
            default: "",
        }
    },
    computed: {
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
    data: function () {
        return {
            responsibleEmail: "",
        }
    },
    mounted: function () {
        this.$emit("loading");
        if (!("uuid" in this.$store.state.subscription)) {
            axios.get(`/subscribe/api/subscription/${this.uuid}/`)
                .then(resp => {
                    this.$store.commit("updateSubscription", resp.data);
                    const responsibleId = this.$store.state.subscription[this.responsible[0]];
                    axios.get(`/subscribe/api/person/${responsibleId}/`)
                        .then(resp => {
                            this.responsibleEmail = resp.data.email;
                            this.$emit("ready");
                        })
                });
        } else {
            const responsibleId = this.$store.state.subscription[this.responsible[0]];
                axios.get(`/subscribe/api/person/${responsibleId}/`)
                    .then(resp => {
                        this.responsibleEmail = resp.data.email;
                        this.$emit("ready");
                    })
        }
    }
};
</script>
