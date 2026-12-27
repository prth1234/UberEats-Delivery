<template>
  <div class="fav-page">
    <AppNavbar :show-search="false" />
    <main class="ue-container fav-main">
      <h1>Saved Restaurants</h1>

      <UeEmptyState
        v-if="!store.user"
        icon="❤️"
        title="Sign in to view saved places"
        description="Heart your favorite restaurants to access them instantly."
      >
        <template #action>
          <UeButton variant="brand" pill to="/sign-in?redirect=/favorites">Sign in</UeButton>
        </template>
      </UeEmptyState>

      <div v-else-if="loading" class="card-grid">
        <UeSkeleton v-for="n in 4" :key="n" height="200px" radius="16px" />
      </div>

      <UeEmptyState
        v-else-if="favorites.length === 0"
        icon="🍽️"
        title="No favorites yet"
        description="Tap the heart icon on any restaurant card to save it here."
      >
        <template #action>
          <UeButton variant="brand" pill to="/main">Browse restaurants</UeButton>
        </template>
      </UeEmptyState>

      <div v-else class="card-grid">
        <RestaurantCard v-for="r in favorites" :key="r.id" :restaurant="r" />
      </div>
    </main>
    <AppFooter />
  </div>
</template>

<script setup>
import { onMounted, ref } from 'vue';
import AppFooter from '@/components/app/AppFooter.vue';
import AppNavbar from '@/components/app/AppNavbar.vue';
import RestaurantCard from '@/components/app/RestaurantCard.vue';
import { UeButton, UeEmptyState, UeSkeleton } from '@/design-system';
import { api } from '@/services/api';
import { store } from '@/stores/appState';

const favorites = ref([]);
const loading = ref(true);

onMounted(async () => {
  if (!store.user) {
    loading.value = false;
    return;
  }
  try {
    favorites.value = await api.getFavorites();
  } finally {
    loading.value = false;
  }
});
</script>

<style scoped>
.fav-page { min-height: 100vh; display: flex; flex-direction: column; }
.fav-main { flex: 1; padding: 32px 24px 64px; }
.fav-main h1 { margin: 0 0 24px; font-size: var(--ue-text-3xl); }
.card-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(260px, 1fr)); gap: 22px; }
</style>
