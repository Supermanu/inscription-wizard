<template>
    <b-card title="Prendre un rendez-vous">
        <b-card-body>
            <b-alert
                :show="!hasUsedIdCard"
                variant="success"
            >
                La pré-inscription est bien validé.
            </b-alert>
            <b-alert
                show
                variant="warning"
            >
                <p>
                    Afin de <strong>confirmer</strong> l'inscription, il est impératif de venir en personne à l'Institut muni du bulletin, 
                    de l'attestation d'orientation et de la carte d'identité de l'élève et des parents de l'élève mineur lors des 
                    permanences d'inscriptions qui seront organisées tous les jours de 9h à 18h du <strong>lundi 21 juin 2026</strong> au 
                    <strong>mercredi 8 juillet 2026</strong>, puis du <strong>lundi 17 août 2026</strong> au <strong>mercredi 2 septembre 2026</strong>.
                </p>
                <p>
                    L'inscription ne sera <strong>valable</strong> qu'après la signature du document d'inscription à la permanence !
                </p>
            </b-alert>
            <p>
                Merci d'avoir pris le temps de compléter le formulaire.
            </p>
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
            mainDomain: "idbbxl.com"
        };
    },
    computed: {
        hasUsedIdCard: function () {
            if ("uuid" in this.$store.state.subscription) {
                return this.$store.state.subscription.student_dn.length > 0;
            }
            return false;
        }
    },
    mounted: function () {
        if (!("uuid" in this.$store.state.subscription)) {
            this.$emit("loading");
            axios.patch(`/subscribe/api/subscription/${this.uuid}/`, { is_completed: true }, token)
                .then(resp => {
                    this.$store.commit("updateSubscription", resp.data);
                    this.$emit("ready");
                })
                .catch(err => {
                    alert(`Un problème est survenu pendant la validation: ${err}`);
                    this.$emit("ready");
                });
        }
    }
};
</script>
