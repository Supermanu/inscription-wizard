<template>
    <b-card
        :title="`Réinscription de ${last_name} ${first_name}`"
    >
        <p>Année d'étude actuelle : {{ current_year }} {{ current_form }}{{ current_channel }} {{ current_option }}</p>
        <b-form-group
            label="Je m'inscris en :"
            label-class="font-weight-bold"
        >
            <b-form-radio-group
                v-model="scholarYear"
                :options="filteredYears"
                name="scholar-year"
                @input="refreshTree"
                stacked
                :disabled="isCompleted"
            />
        </b-form-group>
        <div
            v-if="!loading && filteredOptions.length > 0"
            id="tree-options"
        >
            <b-overlay
                :show="!scholarYear"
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
                <b-btn
                    variant="primary"
                    :disabled="doNotPass"
                    @click="updateData"
                >
                    <b-icon icon="box-arrow-in-down" />
                    Enregistrer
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
        student: {
            type: String,
            default: "",
        },
        email: {
            type: String,
            default: "",
        }
    },
    data: function () {
        return {
            edit: false,
            last_name: "",
            first_name: "",
            matricule: null,
            current_year: "",
            current_form: "",
            current_channel: "",
            current_option: "",
            studentNotFound: true,
            loading: true,
            scholarYear: null,
            yearOptions: [
                { text: "1C", value:"1C", warning: "Les élèves de 1C doivent posséder un CEB."},
                { text: "1D", value:"1D", warning: "La 1D concerne les élèves qui viennent du primaire et qui n'ont pas de CEB."},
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
        filteredYears: function () {
            if (this.current_year.length < 0) return [];

            return this.yearOptions.filter(
                year => this.current_year[0] === year.value[0] || parseInt(this.current_year[0]) + 1 === parseInt(year.value[0])
            );
        },
        filteredOptions: function () {
            if (!this.scholarYear) return this.options.filter(o => !o.name.includes("1") && !o.name.includes("2"));

            return this.options.filter(o => o.name.includes(this.scholarYear)).filter(o => !o.name.includes("1") && !o.name.includes("2"));
        },
        isCompleted: function () {
            if (this.edit) {
                return false;
            }
            if ((new Date()).getMonth() > 6) {
                return true;
            }
            return false;
        },
        filteredAdditionalOptions: function () {
            if (!this.chosenOption) {
                return [];
            }

            return this.additionalOptions.filter(aO => aO.study_year === this.scholarYear && aO.option.includes(this.chosenOption.id));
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
            if (this.scholarYear.startsWith("1") || this.scholarYear.startsWith("2")) {
                const year = this.options.find(o => o.name.includes(this.scholarYear));
                const option = year.children.find(o => o.name === this.scholarYear);
                this.chosenOption = { name: this.scholarYear, id: option.id };
            } else {
                this.chosenOption = { name: ""};
            }
            setTimeout(() => { this.loading = false; }, 500);
        },
        updateData: function () {
            const data = {
                next_option: this.chosenOption.id,
                next_year: this.scholarYear,
                additional_option: this.filteredAdditionalOptions.length > 0 ? this.additionalOption : null,
            };
            axios.patch(`/resubscribe/api/${this.student}/${this.email}/`, data, token)
                .then(() => {
                    this.$bvModal.msgBoxOk("Les données ont bien été enregistrées");
                });
        },
    },
    updated: function () {
    },
    mounted: function () {
        const treePromise = axios.get("/subscribe/api/tree");
        const resubPromise = axios.get(`/resubscribe/api/${this.student}/${this.email}/`);
        const addOptPromise = axios.get("/subscribe/api/additional_option/");

        this.edit = JSON.parse((new URL(document.location)).searchParams.get("edit"));

        Promise.all([treePromise, resubPromise, addOptPromise])
            .then(response => {
                this.options = response[0].data;
                this.additionalOptions = response[2].data;
                this.additionalOption = response[1].data.additional_option;
                this.last_name = response[1].data.last_name;
                this.first_name = response[1].data.first_name;
                this.current_year = response[1].data.current_year;
                this.current_form = response[1].data.current_form;
                this.current_channel = response[1].data.current_channel;
                this.current_option = response[1].data.current_option;
                this.scholarYear = response[1].data.next_year;
                if (response[1].data.next_option) {
                    axios.get(`/subscribe/api/option/${response[1].data.next_option}/`)
                        .then(resp => {
                            this.chosenOption = {
                                name: resp.data.option,
                                id: resp.data.id,
                            };
                        });
                }
                this.studentNotFound = false;
                this.loading = false;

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
