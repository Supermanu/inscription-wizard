<template>
    <b-form inline>
        <b-input
            class="growing mb-1 mb-sm-0"
            placeholder="Prénom"
            :value="value.first_name"
            @input="update('first_name', $event)"
            :state="inputState.first_name"
        />
        <b-input
            class="growing mb-1 mb-sm-0"
            placeholder="Nom"
            :value="value.last_name"
            @input="update('last_name', $event)"
            :state="inputState.last_name"
        />
        <b-input
            class="growing"
            placeholder="Classe"
            :value="value.student_class"
            @input="update('student_class', $event)"
            :state="inputState.student_class"
        />
        <b-input
            class="growing"
            placeholder="Date de naissance"
            type="date"
            :value="value.birth_date"
            @input="update('birth_date', $event)"
            :state="inputState.birth_date"
        />
        <b-btn
            variant="danger"
            @click="$emit('remove')"
        >
            <b-icon icon="trash" />
            Supprimer
        </b-btn>
    </b-form>
</template>

<script>
export default {
    props: {
        value: {
            type: Object,
            default: () => {
                return {
                    first_name: "",
                    last_name: "",
                    student_class: "",
                    birth_date: null,
                };
            }
        }
    },
    data: function () {
        return {
            edit: false,
            inputState: {
                first_name: null,
                last_name: null,
                student_class: null,
                birth_date: null
            }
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
        update: function (key, value) {
            this.$emit("input", { ...this.value, [key]: value });
        },
        checkChildState: function (key) {
            if (!(key in this.value) || this.value[key].trim() === "") {
                this.inputState[key] = false;
                return false;
            }

            this.inputState[key] = null;
            return true;
        },
        validateForm: function () {
            const addressKeys = [
                "first_name", "student_class", "last_name"
            ];

            if (!addressKeys.every(k => this.checkChildState(k))) {
                return false;
            }

            return true;
        }
    },
    updated: function () {
        this.edit = JSON.parse((new URL(document.location)).searchParams.get("edit"));
    },
};
</script>
