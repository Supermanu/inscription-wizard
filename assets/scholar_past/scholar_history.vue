<template>
    <b-card
        no-body
    >
        <b-card-body>
            <h4>Passé scolaire</h4>
            <b-form-group>
                <b-form-checkbox
                    v-model="old_student"
                    name="old-student"
                    switch
                    :disabled="isCompleted"
                >
                    L'élève a-t-il déjà suivi une année scolaire dans notre école ?
                </b-form-checkbox>
            </b-form-group>
            <h5>L'historique des deux dernières années scolaires ainsi que la dernière année primaire sont nécessaires.</h5>
        </b-card-body>

        <b-list-group flush>
            <b-list-group-item
                v-for="(year, index) in years"
                :key="index"
            >
                <!-- Insertion du contenu de scholar_history_year.vue -->
                <scholar-history-year
                    v-model="years[index]"
                    @study="checkYears"
                    ref="years"
                />
            </b-list-group-item>
        </b-list-group>

        <!-- Boutons de navigation -->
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

import ScholarHistoryYear from "./scholar_history_year.vue";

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
            old_student: false,
            years: [],
            comment: "",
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
        createFixedYears: function () {
            const previousYear = Number(this.$store.state.subscription.scholar_year.slice(0,4));
            for (let i = 0; i < 2; i++) {
                this.years.push(
                    {
                        scholar_year: `${previousYear - 1 - i}-${previousYear - i}`,
                        study_year: "",
                        subscription: this.uuid,
                        fixedYear: true,
                    },
                );
            }
        },
        checkYears: function () {
            // Vérifie s'il existe une 'Dernière année primaire' : 
            const pzIndex = this.years.findIndex(y => y.study_year === "PZ");
            // Supprime toutes les 'Dernière année primaire' supplémentaires : 
            if (pzIndex !== -1) { this.years = this.years.filter((y, i) => y.study_year !== "PZ" || i === pzIndex); }
            // Suppression logique du 3e élément s'il est devenu inutile
            if (this.years.length === 3 && this.years.slice(0, 2).some(y => y.study_year === "PZ")) {
                this.years.splice(2, 1);
                return;
            }

            // Si il y a déjà une année 'Dernière année primaire', non désactivée, ne fait pas le test suivant
            const hasPZ = this.years.some(y => y.study_year === "PZ");
            if (hasPZ) return;

            // Si on a rentré les études réalisées les 2 dernières années -> affiche la demande d'info pour la 'Dernière année primaire' (max 3 éléments)
            if (this.years.every(y => y.study_year !== "") && this.years.length < 3) {
                this.years.push({ study_year: "PZ", fixedStudy: true, subscription: this.uuid});
            }
        },
        updateData: async function () {
            console.log("YEARS ACTUELLES FRONT:", JSON.parse(JSON.stringify(this.years)));
            console.log("STUDY_YEARS:", this.years.map(y => y.study_year));
            console.log("MUST DELETE ?", this.years.length === 3 && this.years.slice(0, 2).some(y => y.study_year === "PZ") && this.years[2]);

            if (!this.$refs.years.every(y=> y.validateForm())) { return; }

            // Détermine si le 3e élément doit être supprimé, sur base du contenu de la DB
            const dbContent = await axios.get(`/subscribe/api/pastyear/?uuid=${this.uuid}`);
            const pzInFirstTwo = dbContent.data.slice(0, 2).some(y => y.study_year === "PZ");
            const third = dbContent.data[2];
            const mustDeleteThirdYear = pzInFirstTwo && third && third.id;
            // Si le 3e élément doit être supprimé, on ne sauvegardera QUE les 2 premiers
            const yearsToSave = mustDeleteThirdYear ? this.years.slice(0, 2) : this.years;

            // 1. Sauvegarde des années scolaires (et attendre que ce soit effectivement fait)
            for (let y of yearsToSave) {
                console.log("SAVE YEAR CHECK:", { id: y.id, type: "id" in y ? "PUT" : "POST", study_year: y.study_year});
                const method = y.id != null ? axios.put : axios.post;
                const url = "id" in y ? `/subscribe/api/pastyear/${y.id}/` : "/subscribe/api/pastyear/";
                await method(url, y, token);
            }

            // 2. DELETE AVANT de continuer du 3e élément devenu inutile
            if (mustDeleteThirdYear) { console.log("DELETE YEAR ID:", this.years[2].id);
                await axios.delete(`/subscribe/api/pastyear/${this.years[2].id}/`, token); }

            // 3. PATCH subscription
            const subscriptionResp = await axios.patch(`/subscribe/api/subscription/${this.uuid}/`, {old_student: this.old_student}, token);

            this.$store.commit("updateSubscription", subscriptionResp.data);

            // 4. Refresh propre depuis backend
            const refreshed = await axios.get(`/subscribe/api/pastyear/?uuid=${this.uuid}`);
            console.log("DB STATE AFTER UPDATE:", refreshed.data);

            this.years = refreshed.data.slice(0, 3);
            console.log("YEARS AFTER SAVE:", this.years);

            const nextRoute = this.$store.state.subscription.has_brotherhood ? `/brotherhood/${this.uuid}/` : `/insurance/${this.uuid}/`;
            this.$router.push(nextRoute);

            console.log("FINAL PAYLOAD:", yearsToSave.map(y => ({id: y.id,study_year: y.study_year})));
        }
    },
    updated: function () {
        this.edit = JSON.parse((new URL(document.location)).searchParams.get("edit"));
    },
    mounted: function () {
        const promises = [
            axios.get(`/subscribe/api/pastyear/?uuid=${this.uuid}`),
            axios.get(`/subscribe/api/subscription/${this.uuid}/`),
        ];
        Promise.all(promises)
            .then(resps => {
                this.$store.commit("updateSubscription", resps[1].data);
                // Si les données ont déjà été remplies...
                if (resps[0].data.length > 0) {
                    // ... les données affichées correspondent à celle enregistrées auparavant :
                    this.years = resps[0].data;
                    // désactive l'année scolaire des 2 dernières années secondaire, et les études de la 6e année primaire : 
                    if(this.years[0]) this.years[0].fixedYear = true;
                    if(this.years[1]) this.years[1].fixedYear = true;
                    if(this.years[2]) this.years[2].fixedStudy = true;
                } else {
                    this.createFixedYears();
                }
                this.old_student = resps[1].data.old_student;

                // S'assure que la valeur des champs désactivés est correcte
                const previousYear = Number(this.$store.state.subscription.scholar_year.slice(0,4));
                if(this.years[0]) this.years[0].scholar_year = `${previousYear - 1}-${previousYear}`;
                if(this.years[1]) this.years[1].scholar_year = `${previousYear - 2}-${previousYear - 1}`;
                if(this.years[2]) this.years[2].study_year = "PZ"; 
            });
    },
    components: {
        ScholarHistoryYear,
    }
};
</script>

<style>
</style>
