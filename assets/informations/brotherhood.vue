<template>
    <b-card
        no-body
    >
        <b-card-body>
            <h4>Autres enfants à l'Institut</h4>
            <p>Pour chaque enfants, merci d'indiquer le prénom, nom, classe actuelle et date de naissance.</p>
        </b-card-body>
        <b-list-group flush>
            <b-list-group-item
                v-for="(child, index) in otherChildren"
                :key="index"
            >
                <brotherhood-item
                    @remove="removeChild(index)"
                    v-model="otherChildren[index]"
                    ref="children"
                />
            </b-list-group-item>
            <b-list-group-item>
                <b-row>
                    <b-col
                        cols="12"
                        md="6"
                    >
                        <b-btn
                            variant="success"
                            @click="addChild"
                            class="w-100"
                        >
                            <b-icon icon="plus" />
                            Ajouter un enfant
                        </b-btn>
                    </b-col>
                </b-row>
            </b-list-group-item>
        </b-list-group>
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

import BrotherhoodItem from "./brotherhood_item.vue";

export default {
    props: {
        uuid: {
            type: String,
            default: "",
        }
    },
    data: function () {
        return {
            otherChildren: [
            ]
        };
    },
    methods: {
        /** Add a child to the list of children in the school. */
        addChild: function () {
            this.otherChildren.push({subscription: this.uuid});
        },
        /** Remove a child from the list of children in the school. */
        removeChild: function (index) {
            if ("id" in this.otherChildren[index]) {
                axios.delete(`/subscribe/api/otherchild/${this.otherChildren[index].id}/`, token)
                    .then(() => {
                        this.otherChildren.splice(index, 1);
                    });
            } else {
                this.otherChildren.splice(index, 1);
            }
        },
        updateData: function () {
            if (!("children" in this.$refs)) {
                this.$router.push(`/insurance/${this.uuid}/`);
                return;
            }

            if (!this.$refs.children.every(c => c.validateForm())) {
                return;
            }

            const promises = this.otherChildren.map(oC => {
                const method = "id" in oC ? axios.put : axios.post;
                const url = "id" in oC ? `/subscribe/api/otherchild/${oC.id}/` : "/subscribe/api/otherchild/";
                return method(url, oC, token);
            });
            Promise.all(promises)
                .then(resps => {
                    this.otherChildren = resps.map(r => r.data);
                    this.$router.push(`/insurance/${this.uuid}/`);
                });
        }
    },
    mounted: function () {
        axios.get(`/subscribe/api/otherchild/?uuid=${this.uuid}`)
            .then(resp => {
                if (resp.data.length > 0) {
                    this.otherChildren = resp.data;
                }
            });
        if (!("uuid" in this.$store.state.subscription)) {
            axios.get(`/subscribe/api/subscription/${this.uuid}/`)
                .then(resp => {
                    this.$store.commit("updateSubscription", resp.data);
                });
        }
    },
    components: {
        BrotherhoodItem,
    }
}
</script>

<style>

</style>