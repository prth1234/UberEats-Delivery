<template>
  <div class="feed-page">
    <AppNavbar
      v-model:search-query="filters.q"
      @search="loadRestaurants"
    />

    <main class="ue-container feed-main">
      <!-- Filter bar -->
      <section class="filter-bar">
        <UeChip :active="filters.offers_only" @click="toggleBool('offers_only')">
          Offers
        </UeChip>
        <UeChip :active="filters.under_30" @click="toggleBool('under_30')">
          Under 30 mins
        </UeChip>
        <UeChip :active="filters.min_rating === 4.7" @click="toggleRating">
          Top rated (4.7+)
        </UeChip>
        <UeChip :active="filters.max_fee === 1.99" @click="toggleLowFee">
          Fee ≤ $1.99
        </UeChip>
        <UeChip :active="filters.dietary === 'Vegetarian'" @click="toggleDietary('Vegetarian')">
          Vegetarian
        </UeChip>
        <UeChip :active="filters.dietary === 'Vegan Options'" @click="toggleDietary('Vegan Options')">
          Vegan
        </UeChip>
        <select v-model="filters.sort" class="sort-select ue-focus-ring" @change="loadRestaurants">
          <option value="recommended">Sort: Recommended</option>
          <option value="rating">Sort: Highest rated</option>
          <option value="fastest">Sort: Fastest delivery</option>
          <option value="delivery_fee">Sort: Lowest fee</option>
          <option value="price_asc">Sort: Price ($ to $$$)</option>
        </select>
        <button v-if="hasActiveFilters" type="button" class="reset-btn" @click="resetFilters">
          Clear all
        </button>
      </section>

      <!-- Cuisine quick strip -->
      <section class="cuisine-strip" aria-label="Cuisines">
        <button
          v-for="cat in cuisines"
          :key="cat.key"
          type="button"
          class="cuisine-pill ue-focus-ring"
          :class="{ 'is-active': filters.cuisine === cat.key }"
          @click="selectCuisine(cat.key)"
        >
          <span class="cuisine-pill__emoji">{{ cat.emoji }}</span>
          <span class="cuisine-pill__label">{{ cat.label }}</span>
        </button>
      </section>

      <!-- Highlight cards (original mockup vibe, now interactive!) -->
      <section v-if="!hasActiveFilters" class="highlights">
        <button
          v-for="h in highlights"
          :key="h.title"
          type="button"
          class="highlight-card ue-focus-ring"
          @click="applyHighlight(h)"
        >
          <span class="highlight-card__title">{{ h.title }}</span>
          <span class="highlight-card__sub">{{ h.sub }}</span>
        </button>
      </section>

      <!-- Skeletons only during initial network fetch -->
      <section v-if="loading && displayList.length === 0" class="card-grid">
        <div v-for="n in 8" :key="n" class="skel-card">
          <UeSkeleton height="170px" radius="16px" />
          <UeSkeleton variant="text" width="70%" height="16px" style="margin-top: 10px;" />
          <UeSkeleton variant="text" width="50%" height="12px" style="margin-top: 6px;" />
        </div>
      </section>

      <!-- Empty state -->
      <UeEmptyState
        v-else-if="displayList.length === 0"
        icon="🔍"
        title="No matching restaurants"
        description="Try adjusting your search or clearing a few filters to explore more options."
      >
        <template #action>
          <UeButton variant="brand" pill @click="resetFilters">Reset filters</UeButton>
        </template>
      </UeEmptyState>

      <!-- Filtered flat grid -->
      <section v-else-if="hasActiveFilters" class="section-block">
        <div class="section-head">
          <h2>{{ displayList.length }} result{{ displayList.length === 1 ? '' : 's' }} near {{ store.location }}</h2>
        </div>
        <div class="card-grid">
          <RestaurantCard v-for="r in displayList" :key="r.id" :restaurant="r" />
        </div>
      </section>

      <!-- Unfiltered curated sections (matching original layout, now real & dynamic!) -->
      <template v-else>
        <section v-for="sec in groupedSections" :key="sec.title" class="section-block">
          <div class="section-head">
            <h2>{{ sec.title }}</h2>
            <span class="section-sub">{{ sec.items.length }} spots</span>
          </div>
          <div class="card-grid">
            <RestaurantCard v-for="r in sec.items" :key="r.id" :restaurant="r" />
          </div>
        </section>

        <!-- Promo Banner -->
        <section class="promo-banner">
          <div>
            <UeBadge variant="brand" tone="solid">Member Perk</UeBadge>
            <h3>Use code <code>WELCOME20</code> at checkout</h3>
            <p>Enjoy 20% off your order (up to $10) or try <code>FREEDEL</code> for $0 delivery.</p>
          </div>
          <UeButton variant="primary" pill size="lg" to="/restaurant/stay-home-date">
            Order Healthy Bowls
          </UeButton>
        </section>
      </template>
    </main>

    <AppFooter />
  </div>
</template>

<script setup>
import { computed, onMounted, reactive, ref, watch } from 'vue';
import AppFooter from '@/components/app/AppFooter.vue';
import AppNavbar from '@/components/app/AppNavbar.vue';
import RestaurantCard from '@/components/app/RestaurantCard.vue';
import { UeBadge, UeButton, UeChip, UeEmptyState, UeSkeleton } from '@/design-system';
import { fetchRestaurants, notify, store } from '@/stores/appState';

const loading = ref(!store.restaurantsLoaded);
const filteredList = ref([]);

const filters = reactive({
  q: '',
  cuisine: '',
  dietary: '',
  offers_only: false,
  under_30: false,
  min_rating: null,
  max_fee: null,
  sort: 'recommended',
});

const cuisines = [
  { key: '', emoji: '✨', label: 'All' },
  { key: 'Burgers', emoji: '🍔', label: 'Burgers' },
  { key: 'Pizza', emoji: '🍕', label: 'Pizza' },
  { key: 'Chicken', emoji: '🍗', label: 'Chicken' },
  { key: 'Healthy', emoji: '🥗', label: 'Healthy' },
  { key: 'Sandwiches', emoji: '🥪', label: 'Sandwiches' },
  { key: 'Desserts', emoji: '🍨', label: 'Desserts' },
  { key: 'Wine', emoji: '🍷', label: 'Wine & Spirits' },
  { key: 'Bakery', emoji: '🥧', label: 'Bakery' },
];

const highlights = [
  { title: 'Snacking', sub: '30 mins delivery', apply: { under_30: true } },
  { title: 'Dining', sub: 'Top rated spots', apply: { min_rating: 4.7 } },
  { title: 'Zero Fee', sub: 'Best delivery deals', apply: { max_fee: 1.99 } },
  { title: 'Groceries', sub: 'Wine & market picks', apply: { cuisine: 'Wine' } },
  { title: 'Nightlife', sub: 'Sweet late cravings', apply: { cuisine: 'Desserts' } },
];

const hasActiveFilters = computed(
  () =>
    Boolean(
      filters.q.trim() ||
        filters.cuisine ||
        filters.dietary ||
        filters.offers_only ||
        filters.under_30 ||
        filters.min_rating !== null ||
        filters.max_fee !== null ||
        filters.sort !== 'recommended',
    ),
);

const displayList = computed(() => (hasActiveFilters.value ? filteredList.value : store.restaurants));

const groupedSections = computed(() => {
  const order = [
    { key: 'Best Overall Rating', title: 'Best Overall Rating ⭐️' },
    { key: 'Cheat day', title: 'Cheat day 💪' },
    { key: 'Frozen desserts', title: 'Frozen desserts ❄️' },
  ];
  return order
    .map((sec) => ({
      title: sec.title,
      items: store.restaurants.filter((r) => r.section === sec.key),
    }))
    .filter((s) => s.items.length > 0);
});

let searchTimer = null;
watch(
  () => filters.q,
  () => {
    clearTimeout(searchTimer);
    searchTimer = setTimeout(() => {
      loadRestaurants();
    }, 240);
  },
);

async function loadRestaurants() {
  loading.value = true;
  try {
    const params = hasActiveFilters.value ? { ...filters } : {};
    const data = await fetchRestaurants(params, { force: false });
    if (hasActiveFilters.value) {
      filteredList.value = data;
    }
  } catch (err) {
    notify(err.message || 'Could not load restaurants', 'error');
  } finally {
    loading.value = false;
  }
}

function toggleBool(key) {
  filters[key] = !filters[key];
  loadRestaurants();
}

function toggleRating() {
  filters.min_rating = filters.min_rating === 4.7 ? null : 4.7;
  loadRestaurants();
}

function toggleLowFee() {
  filters.max_fee = filters.max_fee === 1.99 ? null : 1.99;
  loadRestaurants();
}

function toggleDietary(val) {
  filters.dietary = filters.dietary === val ? '' : val;
  loadRestaurants();
}

function selectCuisine(key) {
  filters.cuisine = key;
  loadRestaurants();
}

function applyHighlight(h) {
  resetFilters(false);
  Object.assign(filters, h.apply);
  loadRestaurants();
}

function resetFilters(reload = true) {
  filters.q = '';
  filters.cuisine = '';
  filters.dietary = '';
  filters.offers_only = false;
  filters.under_30 = false;
  filters.min_rating = null;
  filters.max_fee = null;
  filters.sort = 'recommended';
  if (reload) loadRestaurants();
}

onMounted(() => {
  // Uses cached store.restaurants immediately so returning from a restaurant page NEVER flashes a loader!
  if (!store.restaurantsLoaded) {
    loadRestaurants();
  }
});
</script>

<style scoped>
.feed-page {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
}

.feed-main {
  flex: 1;
  padding-top: var(--ue-space-6);
  display: flex;
  flex-direction: column;
  gap: var(--ue-space-8);
}

.filter-bar {
  display: flex;
  align-items: center;
  gap: 8px;
  overflow-x: auto;
  padding-bottom: 4px;
}

.sort-select {
  height: 36px;
  padding: 0 12px;
  border-radius: var(--ue-radius-pill);
  border: 1px solid var(--ue-border-subtle);
  background: var(--ue-bg-elevated);
  color: var(--ue-text-primary);
  font-size: var(--ue-text-sm);
  cursor: pointer;
}

.reset-btn {
  background: transparent;
  border: none;
  color: var(--ue-brand-text);
  font-size: var(--ue-text-sm);
  font-weight: 600;
  cursor: pointer;
  white-space: nowrap;
  padding: 0 8px;
}

.cuisine-strip {
  display: flex;
  gap: 10px;
  overflow-x: auto;
  padding-bottom: 6px;
}

.cuisine-pill {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  padding: 10px 16px;
  border-radius: var(--ue-radius-lg);
  border: 1px solid var(--ue-border-subtle);
  background: var(--ue-bg-surface);
  color: var(--ue-text-primary);
  cursor: pointer;
  white-space: nowrap;
  transition: all var(--ue-duration-fast) var(--ue-ease);
}

.cuisine-pill:hover {
  background: var(--ue-bg-hover);
  transform: translateY(-1px);
}

.cuisine-pill.is-active {
  background: var(--ue-brand-soft);
  border-color: var(--ue-brand);
  color: var(--ue-brand-text);
}

.cuisine-pill__emoji { font-size: 20px; }
.cuisine-pill__label { font-size: var(--ue-text-sm); font-weight: 600; }

.highlights {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(170px, 1fr));
  gap: 12px;
}

.highlight-card {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  text-align: center;
  padding: 20px 14px;
  border-radius: var(--ue-radius-lg);
  border: 1px solid var(--ue-border-subtle);
  background: var(--ue-bg-surface);
  color: var(--ue-text-primary);
  cursor: pointer;
  transition: all var(--ue-duration-base) var(--ue-ease);
}

.highlight-card:hover {
  background: var(--ue-bg-elevated);
  border-color: var(--ue-brand);
  transform: translateY(-2px);
}

.highlight-card__title {
  font-size: var(--ue-text-lg);
  font-weight: 700;
}

.highlight-card__sub {
  margin-top: 3px;
  font-size: var(--ue-text-xs);
  color: var(--ue-text-secondary);
}

.section-block {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.section-head {
  display: flex;
  align-items: baseline;
  justify-content: space-between;
}

.section-head h2 {
  margin: 0;
  font-size: var(--ue-text-2xl);
  font-weight: 700;
  letter-spacing: -0.02em;
}

.section-sub {
  font-size: var(--ue-text-sm);
  color: var(--ue-text-tertiary);
}

.card-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(260px, 1fr));
  gap: 22px;
}

.promo-banner {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 20px;
  padding: 28px 32px;
  border-radius: var(--ue-radius-xl);
  border: 1px solid var(--ue-brand);
  background:
    radial-gradient(circle at 80% 50%, rgba(6, 193, 103, 0.2), transparent 60%),
    var(--ue-bg-surface);
}

.promo-banner h3 {
  margin: 10px 0 4px;
  font-size: var(--ue-text-xl);
}

.promo-banner p {
  margin: 0;
  color: var(--ue-text-secondary);
  font-size: var(--ue-text-sm);
}

.promo-banner code {
  background: var(--ue-bg-subtle);
  padding: 2px 7px;
  border-radius: 6px;
  color: var(--ue-brand-text);
  font-weight: 700;
}
</style>
