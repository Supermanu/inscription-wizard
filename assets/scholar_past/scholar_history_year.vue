<template>
    <div>
        <b-form inline>
            <b-form-select
                :options="scholarYearOptions"
                :value="value.scholar_year"
                @input="update('scholar_year', $event)"
                class="growing mb-1"
                :disabled="value.fixedYear || isCompleted"
                :state="inputState.scholar_year"
            >
                <template #first>
                    <b-form-select-option
                        :value="null"
                        disabled
                    >
                        Choississez l'année scolaire
                    </b-form-select-option>
                </template>
            </b-form-select>
            <b-form-select
                :options="studyYearOptions"
                :value="value.study_year"
                @input="update('study_year', $event)"
                class="growing mb-1"
                :disabled="value.fixedStudy || isCompleted"
                :state="inputState.study_year"
            >
                <template #first>
                    <b-form-select-option
                        :value="null"
                        disabled
                    >
                        Choississez une année d'étude
                    </b-form-select-option>
                </template>
            </b-form-select>
            <b-form-select
                :options="certificationOptions"
                :value="value.certificate"
                @input="update('certificate', $event)"
                class="growing mb-1"
                :state="inputState.study_year"
                :disabled="isCompleted"
            >
                <template #first>
                    <b-form-select-option
                        :value="null"
                        disabled
                    >
                        Choississez l'attestation
                    </b-form-select-option>
                </template>
            </b-form-select>
        </b-form>
        <b-form-group>
            <b-form-checkbox
                :checked="value.flamish_school"
                name="flamish-school"
                switch
                @input="update('flamish_school', $event)"
                :disabled="isCompleted"
            >
                Établissement scolaire en Flandre
            </b-form-checkbox>
        </b-form-group>
        <b-form-group v-if="!value.flamish_school">
            <b-form-checkbox
                :checked="value.foreign_country"
                name="foreign-country"
                switch
                @input="update('foreign_country', $event)"
                :disabled="isCompleted"
            >
                Établissement scolaire dans un pays étranger
            </b-form-checkbox>
        </b-form-group>
        <b-form-group
            :label="value.foreign_country ? 'Pays d\'origine' : 'Établissement scolaire (nom et localité)'"
            invalid-feedback="L'établissement scolaire est requis."
            :state="inputState.scholar_establishment"
        >
            <b-input
                :value="value.scholar_establishment"
                @input="update('scholar_establishment', $event)"
                :placeholder="value.foreign_country ? 'Pays d\'origine' : 'Établissement scolaire (nom et localité)'"
                class=""
                :state="inputState.scholar_establishment"
                :readonly="isCompleted"
            />
        </b-form-group>
    </div>
</template>

<script>
export default {
    props: {
        value: {
            type: Object,
            default: () => {
                return {
                    fixedYear: false,
                    fixedStudy: false,
                    scholar_year: "",
                    study_year: "",
                    certificate: "",
                    scholar_establishment: "",
                    foreign_country: false,
                    flamish_school: false,
                };
            }
        }
    },
    data: function () {
        return {
            edit: false,
            inputState: {
                scholar_year: null,
                study_year: null,
                certificate: null,
                scholar_establishment: null,
            },
            scholarYearOptions : [
                "2025-2026",
                "2024-2025",
                "2023-2024",
                "2022-2023",
                "2021-2022",
                "2020-2021",
                "2019-2020",
                "2018-2019",
                "2017-2018",
                "2016-2017",
            ],
            studyYearOptions: [
                { value: "PZ", text: "Dernière année primaire" },
                { value: "P5", text: "5ème primaire" },
                { value: "P6", text: "6ème primaire" },
                { value: "SP", text: "Spécialisé" },
                { value: "S1", text: "1ère commune" },
                { value: "S1D", text: "1ère différencié" },
                { value: "S2", text: "2ème commune" },
                { value: "S2D", text: "2ème différencié" },
                { value: "S2C", text: "2ème complémentaire" },
                { value: "S3", text: "3ème générale" },
                { value: "S3TT", text: "3ème technique de transition" },
                { value: "S3TQ", text: "3ème technique de qualification" },
                { value: "S3P", text: "3ème professionnelle" },
                { value: "S4", text: "4ème générale" },
                { value: "S4TT", text: "4ème technique de transition" },
                { value: "S4TQ", text: "4ème technique de qualification" },
                { value: "S4P", text: "4ème professionnelle" },
                { value: "S5", text: "5ème générale" },
                { value: "S5TT", text: "5ème technique de transition" },
                { value: "S5TQ", text: "5ème technique de qualification" },
                { value: "S5P", text: "5ème professionnelle" },
                { value: "S6", text: "6ème générale" },
                { value: "S6TT", text: "6ème technique de transition" },
                { value: "S6TQ", text: "6ème technique de qualification" },
                { value: "S6P", text: "6ème professionnelle" },
                { value: "S7", text: "7ème secondaire" },
                { value: "AS", text: "Année dans le supérieur" },
                { value: "DASPA", text: "DASPA - Classe passerelle" },
                { value: "CEFA", text: "CEFA" },
                { value: "NS", text: "Non scolarisé" },
            ],
            certificationOptions: [
                { value: "A", text: "A (réussite)"},
                { value: "B", text: "B (restriction)"},
                { value: "C", text: "C (échec)"},
                { value: "X", text: "X (seconde session)"},
                { value: "CEB", text: "CEB"}, // 6eme primaire, 1ere différencié/commune, 2eme D, oui ou non
                // { value: "NOT_CEB", text: "Pas de CEB"}, // 6eme primaire, 1ere différencié/commune, 2eme D, oui ou nonpas de 
                { value: "OTHER", text: "Pas d'attestation"}, // 6eme primaire, 1ere différencié/commune, 2eme D, oui ou nonpas de 
            ],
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
        studentArea: function () {
            const studentAddress = this.$store.state.otherAddresses.find(oA => oA.person === "student");
            if (studentAddress) {
                if (studentAddress.postal_code >= 1000 && studentAddress.postal_code <= 1299) {
                    return "BXL";
                }

                if (studentAddress.postal_code >= 1300 && studentAddress.postal_code <= 1499) {
                    return "WAL";
                }

                if (studentAddress.postal_code >= 1500 && studentAddress.postal_code <= 3999) {
                    return "FLA";
                }

                if (studentAddress.postal_code >= 4000 && studentAddress.postal_code <= 7999) {
                    return "WAL";
                }
                    
                if (studentAddress.postal_code >= 8000 && studentAddress.postal_code <= 9999) {
                    return "FLA";
                }
            }

            return "";
        }
    },
    methods: {
        update: function (key, value) {
            this.$emit("input", { ...this.value, [key]: value });
            if (key === "study_year") {
                this.$emit("study");
            }
        },
        checkYearState: function (key) {
            if (!(key in this.value) || this.value[key].trim() === "") {
                this.inputState[key] = false;
                return false;
            }

            this.inputState[key] = null;
            return true;
        },
        validateForm: function () {
            const addressKeys = [
                "scholar_year", "study_year", "certificate", "scholar_establishment",
            ];

            if (!addressKeys.every(k => this.checkYearState(k))) {
                return false;
            }

            return true;
        }
    },
    updated: function () {
        this.edit = JSON.parse((new URL(document.location)).searchParams.get("edit"));
    },
    mounted: function () {
        this.edit = JSON.parse((new URL(document.location)).searchParams.get("edit"));
    }
};
</script>

<style>
.growing {
    flex-grow: 2;
}
</style>
