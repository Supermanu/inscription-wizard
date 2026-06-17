<template>
    <b-card
        title="Année d'étude demandée"
    >
        <b-form-group
            label="Future année scolaire"
        >
            <b-form-radio-group
                v-model="scholarYear"
                :options="scholarYearOptions"
                name="scholar-year"
                stacked
                :disabled="isCompleted"
            />
        </b-form-group>
        <b-form-group
            label="Future année d'étude"
        >
            <b-form-radio-group
                v-model="studyYear"
                :options="yearOptions"
                name="study-year"
                @input="refreshTree"
                stacked
                :disabled="isCompleted"
            />
        </b-form-group>
        <b-form-group
            label="Est-ce que l'élève est déjà en CPU ?"
            label-for="student-cpu"
            class="mt-2"
            v-if="showCPU"
        >
            <b-form-radio-group
                id="student-cpu"
                v-model="isCPU"
                :disabled="isCompleted"
            >
                <b-form-radio value="true">
                    Oui
                </b-form-radio>
                <b-form-radio value="false">
                    Non
                </b-form-radio>
            </b-form-radio-group>
        </b-form-group>
        <div
            v-if="!loading && filteredOptions.length > 0"
            id="tree-options"
        >
            <b-overlay
                :show="!studyYear"
                variant="white"
            >
                <b-card-body>
                    Option choisie : <strong>{{ chosenOption.name }}</strong>
                </b-card-body>
                <template #overlay>
                    Choisissez une année avant de choisir une option
                </template>
                <b-alert show>
                    <b-icon icon="info-circle" />
                    Cliquez sur une des options pour la sélectionner.
                </b-alert>
                <tree
                    v-for="(tree, index) in filteredOptions"
                    :key="index"
                    :data="tree"
                    node-text="name"
                    :margin-y="0"
                    :margin-x="0"
                    :leaf-text-margin="7"
                    :node-text-margin="0"
                    @clickedText="selectOption"
                    :class="treeClass(tree)"
                >
                    <template #node="{data, node: {depth}, radius, isRetracted}">
                        <circle
                            v-if="!data.children"
                            r="6"
                            fill="yellow"
                            :stroke="chosenOption.id === data.id ? 'red' : ''"
                            stroke-width="2"
                        />
                    </template>
                </tree>
            </b-overlay>
            <b-form-group
                v-if="filteredAdditionalOptions.length > 0"
                label="Sélectionnez une option supplémentaire"
            >
                <b-form-radio-group
                    v-model="additionalOption"
                    :options="filteredAdditionalOptions"
                    text-field="additional_option"
                    value-field="id"
                    stacked
                />
            </b-form-group>
        </div>
        <template #footer>
            <div class="text-right">
                <!-- :to="`/last-school/${uuid}/`"          Bugfix : ligne enlevée de b-btn pour permettre l enregistrement correct des données dans la DB -->
                <b-btn
                    variant="primary"
                    :disabled="doNotPass"
                    @click="updateData"
                >
                    Suivant
                    <b-icon icon="chevron-right" />
                </b-btn>
            </div>
        </template>
    </b-card>
</template>

<script>
import {tree} from "vued3tree";

import axios from "axios";

const token = {xsrfCookieName: "csrftoken", xsrfHeaderName: "X-CSRFToken"};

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
            loading: true,
            scholarYear: "2026-2027",
            studyYear: null,
            isCPU: false,
            scholarYearOptions: [
                { text: "2026-2027", value: "2026-2027"},                       // Bugfix : ajouter l'année prochaine dans les options
                { text: "2025-2026", value: "2025-2026"},
            ],
            yearOptions: [
                { text: "1C", value:"1C", warning: "Les élèves de 1C doivent posséder un CEB."},
                { text: "2C", value:"2C", warning: "Les élèves de 2C doivent posséder un CEB."},
                { text: "2S", value:"2S" },
                { text: "2D", value:"2D", warning: "La 2D concerne les élèves qui viennent de 1D et qui n'ont pas de CEB."},
                { text: "3ème année", value:"3" },
                { text: "4ème année", value:"4" },
                { text: "5ème année", value:"5" },
                { text: "6ème année", value:"6" },
                { text: "7ème année", value:"7" },
            ],
            options: [],
            chosenOption: {name:""},
            additionalOptions: [],
            additionalOption: null,
        };
    },
    computed: {
        showCPU: function () {
            switch (this.studyYear) {
            case "4":
                return true;
            case "5":
                return true;
            case "6":
                return true;
            case "7":
                return true;
            default:
                return false;
            }
        },
        filteredOptions: function () {
            if (!this.studyYear) return this.options.filter(o => !o.name.includes("1") && !o.name.includes("2"));

            return this.options.filter(o => o.name.includes(this.studyYear)).filter(o => !o.name.includes("1") && !o.name.includes("2"));
        },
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
        filteredAdditionalOptions: function () {
            if (!this.chosenOption) {
                return [];
            }

            return this.additionalOptions.filter(aO => aO.study_year === this.studyYear && aO.option.includes(this.chosenOption.id));
        },
        doNotPass: function () {
            if (!this.chosenOption.id) return true;

            if (this.filteredAdditionalOptions.length > 0 && !this.additionalOption) return true;

            return false;
        }
    },
    methods: {
        selectOption: function (element) {
            if (this.isCompleted) {
                return;
            }

            if ("children" in element.data) return;
            this.chosenOption = {name: element.data.name, id: element.data.id};
            this.additionalOption = null;
        },
        treeClass: function (tree) {
            if (this.loading) return "";

            if (tree.children.length === 1) {
                return "small-tree";
            } else if (tree.name === "5 - 6") {
                return "large-tree";
            }

            return "medium-tree";
        },
        refreshTree: function () {
            this.loading = true;
            if (this.studyYear.startsWith("1") || this.studyYear.startsWith("2")) {
                const year = this.options.find(o => o.name.includes(this.studyYear));
                const option = year.children.find(o => o.name === this.studyYear);
                this.chosenOption = { name: this.studyYear, id: option.id };
            } else {
                this.chosenOption = { name: ""};
            }
            setTimeout(() => { this.loading = false; }, 500);
            const yearOption = this.yearOptions.find(y => y.value === this.studyYear);
            if ("warning" in yearOption) {
                this.$bvModal.msgBoxOk(yearOption.warning, {
                    title: "Attention",
                    size: "sm",
                    okVariant: "success",
                    headerClass: "p-2 border-bottom-0",
                    footerClass: "p-2 border-top-0",
                    centered: true
                });
            }
        },
        updateData: function () {
            // apellé lors du click sur le bouton "Suivant"
            const data = {
                study_option: this.chosenOption.id,
                study_year: this.studyYear,
                scholar_year: this.scholarYear,
                is_cpu: this.isCPU,
                additional_option: this.filteredAdditionalOptions.length > 0 ? this.additionalOption : null,
            };
            axios.patch(`/subscribe/api/subscription/${this.uuid}/`, data, token)
                .then(resp => {
                    this.$store.commit("updateSubscription", resp.data);
                    this.$router.push(`/last-school/${this.uuid}/`);                // Bugfix : ligne à ajouter pour passer à la page suivante après l'update de la DB
                });
        },
        fillForm: function () {
            if (!this.$store.state.subscription.study_option) return;

            this.studyYear = this.$store.state.subscription.study_year;
            this.scholarYear = this.$store.state.subscription.scholar_year;
            this.isCPU = this.$store.state.subscription.is_cpu;
            this.additionalOption = this.$store.state.subscription.additional_option;
            axios.get(`/subscribe/api/option/${this.$store.state.subscription.study_option}/`)
                .then(resp => {
                    this.chosenOption = {
                        name: resp.data.option,
                        id: resp.data.id,
                    };
                });
        },
    },
    updated: function () {
        // Appelé automatiquement à chaque changement d'un bouton radio
        this.edit = JSON.parse((new URL(document.location)).searchParams.get("edit"));
    },
    mounted: function () {
        Promise.all([
            axios.get("/subscribe/api/tree"),
            axios.get("/subscribe/api/additional_option/"),
        ])
            .then(responses => {
                this.options = responses[0].data;
                this.additionalOptions = responses[1].data;
                if (!("uuid" in this.$store.state.subscription)) {
                    axios.get(`/subscribe/api/subscription/${this.uuid}/`)
                        .then(resp => {
                            this.$store.commit("updateSubscription", resp.data);
                            this.fillForm();
                            this.loading = false;
                        });
                } else {
                    this.fillForm();
                    this.loading = false;
                }
            })
            .catch(err => {
                this.loading = false;
                console.log("Error while getting tree data.");
                console.log(err);
            });
    },
    components: {
        tree
    }
};
</script>

<style>
.small-tree {
    min-height: 80px;
}

.medium-tree {
    min-height: 250px;
}

.large-tree {
    min-height: 350px;
}

#tree-options text {
      font-size: 14px;
}
.treeclass .nodetree circle {
    fill: #ffd000;
}
</style>
