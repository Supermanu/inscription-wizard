<template>
    <b-card title="Bienvenue sur le site d'inscription pour l'Institut Don Bosco">
        <b-card-body>
            <p>
                Vous pouvez dès à présent enregistrer les informations nécessaire à l'inscription d'un élève dans l'institut.
                Pour continuer, un lecteur de carte d'identité avec la carte d'identité de l'élève
                ainsi que celle de son responsable légal (parent,…) est <strong>vivement conseillé</strong>.
            </p>
            <p>
                Après avoir rempli les formulaires nécessaires, un rendez-vous vous sera proposé afin de finaliser la procédure d'inscription.
            </p>
            <b-alert
                :show="true"
            >
                Pour une utilisation optimale, veuillez utilisez la dernière version des
                navigateurs suivants: Chrome, Edge ou Firefox.
            </b-alert>
            <b-form-checkbox
                id="checkbox-1"
                v-model="status"
            >
                En cochant cette case, vous <strong>acceptez</strong> la
                <a
                    href="/static/policy.html"
                    target="_blank"
                    rel="noopener noreferrer"
                >
                    politique de confidentialité
                </a> du site.
            </b-form-checkbox>
        </b-card-body>
        <template #footer>
            <div class="text-right">
                <b-btn
                    variant="primary"
                    :disabled="!status"
                    to="/prepare-card/student/none/"
                >
                    <strong>Avec</strong> lecteur carte d'identité
                    <b-icon icon="chevron-right" />
                </b-btn>
                <b-btn
                    :disabled="!status"
                    @click="continueWithoutIdCard"
                >
                    <strong> Sans</strong> lecteur carte d'identité
                    <b-icon icon="chevron-right" />
                </b-btn>
            </div>
        </template>
    </b-card>
</template>

<script>
const token = {xsrfCookieName: "csrftoken", xsrfHeaderName: "X-CSRFToken"};

import axios from "axios";
export default {
    data: function () {
        return {
            status: false,
        };
    },
    methods: {
        continueWithoutIdCard: function () {
            this.$emit("loading");
            const from_user = (new URL(document.location)).searchParams.get("from_user");
            console.log(from_user);
            const data = {
                "student_dn": "",
                "responsible_dn": "",
                "general_comment": "",
                "insurance_name": "",
                "insurance_tenure": "",
                "insurance_membership_id": "",
                "health_comment": "",
                "student": null,
                "student_info": null,
                "father": null,
                "mother": null,
                "responsible": "",
                "other_responsible": null,
                "study_option": null,
                "study_year": "",
                idcard_use: 0,
                "from_user": from_user ? from_user : "",
            };

            axios.post("/subscribe/api/subscription/", data, token)
                .then(resp => {
                    this.$store.commit("updateSubscription", resp.data);
                    this.$emit("ready");
                    this.$router.push(`/options/${resp.data.uuid}/`);
                });
        },
    }
};
</script>
