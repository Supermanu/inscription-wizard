<template>
    <b-card title="Formulaire d'inscription sans carte d'identité">
        <b-card-body>
            <p>
                Afin de poursuivre, veuillez introduire un courriel de contact.
                Vous recevrez sur celui-ci un message comportant un lien vers lequel poursuivre la procédure d'inscription.
            </p>
            <b-form-group label="Courriel">
                <b-input
                    type="email"
                    v-model="email"
                />
            </b-form-group>
            <b-form-group label="Confirmez votre courriel">
                <b-input
                    type="confirmMail"
                    v-model="confirmEmail"
                />
            </b-form-group>
        </b-card-body>
        <template #footer>
            <b-row>
                <b-col>
                    <div class="text-right">
                        <b-btn
                            variant="primary"
                            :disabled="email.length == 0 || email !== confirmEmail"
                            @click="submitSubscriptionAsking"
                        >
                            Envoyer le courriel
                            <b-icon icon="chevron-right" />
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
    data: function () {
        return {
            email: "",
            confirmEmail: "",
        };
    },
    methods: {
        submitSubscriptionAsking: function () {
            this.$emit("loading");
            axios.post("/subscribe/ask_subscription/", { email: this.email })
                .then(() => {
                    this.$emit("ready");
                });
        }
    }
};
</script>
