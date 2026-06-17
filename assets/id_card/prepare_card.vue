<template>
    <b-card
        title="Carte d'identité"
    >
        <b-card-body>
            <b-alert show variant="warning">
                Assurez-vous que la lecture de carte d'identité fonctionne correctement.
                Si vous n'êtes pas sûr, vous pouvez vous rendre sur le site officiel:
                <a href="https://eid.belgium.be/fr"  target="_blank" rel="noopener noreferrer">
                    https://eid.belgium.be/fr
                </a>
            </b-alert>
            <p>
                Veuillez préparez la carte d'identité du <strong>{{ personDesignation }}</strong>.
                Insérez-la dans le lecteur de carte et cliquez ensuite sur le bouton ci-dessous.
            </p>
            <p>
                <b-btn
                    variant="primary"
                    :href="`https://${subdomain}.${mainDomain}/subscribe/#/card-info/${person}/${uuid}/`"
                >
                    <b-icon icon="box-arrow-in-down" />
                    Récupérez les données de la carte d'identité
                </b-btn>
            </p>
        </b-card-body>
    </b-card>
</template>

<script>
const token = {xsrfCookieName: "csrftoken", xsrfHeaderName: "X-CSRFToken"};

import axios from "axios";

export default {
    props: {
        person: {
            type: String,
            default: "student",
        },
        uuid: {
            type: String,
            default: "",
        }
    },
    data: function () {
        return {
            loading: false,
            mainDomain: "idbbxl.com",
            idcardTry : 1
        };
    },
    computed: {
        personDesignation: function () {
            if (this.person === "student") {
                return "futur élève";
            }

            return "responsable";
        },
        subdomain: function () {
            return `id${this.idcardTry}`;
        }
    },
    methods: {
        createUuid: function () {
            this.loading = true;
            const from_user = (new URL(document.location)).searchParams.get("from_user");
            const data = {
                "general_comment": "",
                "insurance_name": "",
                "insurance_tenure": "",
                "insurance_membership_id": "",
                "health_comment": "",
                "student": null,
                "student_info": null,
                "father": null,
                "mother": null,
                "other_responsible": null,
                "study_option": null,
                "study_year": "",
                "from_user": from_user ? from_user : "",
            };
            axios.post("/subscribe/api/subscription/", data, token)
                .then(resp => {
                    this.$router.replace(
                        { path: `/prepare-card/${this.person}/${resp.data.uuid}/` },
                        () => {this.loading = false;},
                        () => {this.loading = false;},
                    );
                    this.$store.commit("updateSubscription", resp.data);
                });
        }
    },
    mounted: function () {
        if (this.uuid !== "none") {
            axios.get(`/subscribe/api/subscription/${this.uuid}/`)
                .then(resp => {
                    this.idcardTry = resp.data.idcard_use;
                    this.$store.commit("updateSubscription", resp.data);
                });
        }
    }
};
</script>

<style>

</style>
