<template>
    <b-container>
        <b-overlay :show="loading">
            <b-row>
                <b-col>
                    <h1>Fiche de réinscription</h1>
                </b-col>
            </b-row>
            <b-row class="mb-2">
                <b-col>
                    <transition
                        name="fade"
                        mode="out-in"
                    >
                        <router-view
                            @loading="loading = true"
                            @ready="loading = false"
                        />
                    </transition>
                </b-col>
            </b-row>
        </b-overlay>
    </b-container>
</template>

<script>
export default {
    data: function () {
        return {
            loading: true,
        };
    },
    mounted: function () {
        this.loading = false;
    },
};
</script>

<style>
.fade-enter-active,
.fade-leave-active {
  transition-duration: 0.3s;
  transition-property: opacity;
  transition-timing-function: ease;
}

.fade-enter,
.fade-leave-active {
  opacity: 0
}
</style>
