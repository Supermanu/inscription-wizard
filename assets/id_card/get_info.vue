<template>
    <b-card title="Récupération des données">
        <b-card-body>
            <div v-if="idFound">
                <h3>Données du {{ personDesignation }}</h3>
                <dl>
                    <dt>Nom</dt>
                    <dd>{{ last_name }}</dd>

                    <dt>Prénom</dt>
                    <dd>{{ first_name }}</dd>

                    <dt>Numéro national</dt>
                    <dd>{{ national_id }}</dd>
                </dl>
            </div>

            <div>
                <p v-if="idFound">
                    Si vous vous êtes trompé de carte d'identité, vous avez toujours la possibilité de recommencer :
                </p>
                <p v-else>
                    Aucune carte d'identité n'a été trouvé.
                    <span v-if="currentTry < 9">Vérifiez que la carte est bien reconnue.</span>
                </p>
                <b-btn
                    v-if="currentTry < 9"
                    variant="primary"
                    :href="`https://id${currentTry + 1}.${mainDomain}/subscribe/#/card-info/${person}/${uuid}/`"
                >
                    Rééssayer
                </b-btn>
            </div>
        </b-card-body>
        <template #footer>
            <div class="text-right">
                <b-btn
                    variant="primary"
                    :disabled="!idFound"
                    @click="validate"
                >
                    Suivant
                    <b-icon icon="chevron-right" />
                </b-btn>
            </div>
        </template>
    </b-card>
</template>

<script>
const token = {xsrfCookieName: "csrftoken", xsrfHeaderName: "X-CSRFToken"};

import axios from 'axios';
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
            last_name: "",
            first_name: "",
            national_id: "",
            dn: "",
            idFound: false,
            mainDomain: "idbbxl.com",
        };
    },
    computed: {
        personDesignation: function () {
            if (this.person === "student") {
                return "futur élève";
            }

            return "responsable";
        },
        currentTry: function () {
            return parseInt(document.location.host.split(".")[0][2]);
        }
    },
    methods: {
        getIDCardInfo: function () {
            this.$emit("loading");
            axios.get("/static/test.html")
                .then(resp => {
                    if ("x-client-dn" in resp.headers) {
                        this.dn = decodeURIComponent(resp.headers["x-client-dn"].replace(/\\/g, "%"));
                        const extraction = Object.fromEntries(this.dn.split(",").map(kv => kv.split("=")));
                        this.last_name = extraction.SN;
                        this.first_name = extraction.GN;
                        this.national_id = extraction.serialNumber;
                        this.idFound = true;
                    } else {
                        this.idFound = false;
                    }
                    this.$emit("ready");
                });
        },
        createUuid: function () {
            this.loading = true;
            const from_user = (new URL(document.location)).searchParams.get("from_user");
            let data = {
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
                idcard_use: this.currentTry + 1,
                "from_user": from_user ? from_user : "",
            };

            if (this.person === "student") {
                data.student_dn = this.dn;
            } else {
                data.responsible_dn = this.dn;
            }
            axios.post("/subscribe/api/subscription/", data, token)
                .then(resp => {
                    this.$store.commit("updateSubscription", resp.data);
                    this.$router.replace(`/prepare-card/student/${resp.data.uuid}/`, () => {
                        setTimeout(() => {
                            if (this.person === "student") {
                                document.location.href = `https://inscription.${this.mainDomain}/subscribe/#/prepare-card/responsible/${resp.data.uuid}/`;
                            } else {
                                document.location.href = `https://inscription.${this.mainDomain}/subscribe/#/options/${resp.data.uuid}/`;
                            }
                        }, 500);
                    });
                });
        },
        validate: function () {
            const data = {
                last_name: this.first_name,
                first_name: this.last_name,
                national_id: this.national_id,
            };
            const commitFunction = this.person === "student" ? "setStudentCardInfo" : "setResponsibleCardInfo";
            this.$store.commit(commitFunction, data);
            if (this.uuid === "none") {
                this.createUuid();
            } else {
                
                if (this.person === "student") {
                    axios.patch(`/subscribe/api/subscription/${this.uuid}/`,{ student_dn: this.dn, idcard_use: this.currentTry + 1 }, token)
                        .then(() => {
                            document.location.href = `https://inscription.${this.mainDomain}/subscribe/#/prepare-card/responsible/${this.uuid}/`;
                        });
                } else {
                    axios.patch(`/subscribe/api/subscription/${this.uuid}/`,{ responsible_dn: this.dn, idcard_use: this.currentTry + 1 }, token)
                        .then(() => {
                            document.location.href = `https://inscription.${this.mainDomain}/subscribe/#/options/${this.uuid}/`;
                        });
                }
            }
        }
    },
    mounted: function () {
        this.getIDCardInfo();
    }
};
</script>

<style>

</style>
