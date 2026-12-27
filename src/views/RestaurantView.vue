<template>
  <div class="rest-page">
    <AppNavbar :show-search="false" />

    <main v-if="loading && !restaurant" class="ue-container rest-loading">
      <UeSkeleton height="280px" radius="24px" />
      <UeSkeleton width="45%" height="36px" style="margin-top: 20px;" />
      <UeSkeleton width="30%" height="18px" style="margin-top: 10px;" />
    </main>

    <main v-else-if="errorMsg" class="ue-container rest-loading">
      <UeEmptyState icon="⚠️" title="Restaurant not found" :description="errorMsg">
        <template #action>
          <UeButton variant="brand" pill to="/main">Back to restaurants</UeButton>
        </template>
      </UeEmptyState>
    </main>

    <main v-else-if="restaurant" class="ue-container rest-main ue-animate-in">
      <!-- Top back bar -->
      <div class="back-row">
        <UeButton variant="ghost" size="sm" pill to="/main">
          ← Back to restaurants
        </UeButton>
      </div>

      <!-- Hero Banner -->
      <div class="hero">
        <img :src="heroImg" :alt="restaurant.name" @error="heroFailed = true" />
        <div class="hero__actions">
          <button
            type="button"
            class="circle-btn"
            :class="{ 'is-fav': restaurant.is_favorite }"
            :aria-label="restaurant.is_favorite ? 'Remove favorite' : 'Add favorite'"
            @click="onFavorite"
          >
            <svg width="20" height="20" viewBox="0 0 24 24" :fill="restaurant.is_favorite ? 'currentColor' : 'none'" stroke="currentColor" stroke-width="2.1">
              <path d="M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 0 0 0-7.78z" />
            </svg>
          </button>
          <button type="button" class="circle-btn" aria-label="Store info" @click="infoOpen = true">
            <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1">
              <circle cx="12" cy="12" r="10" />
              <line x1="12" y1="16" x2="12" y2="12" />
              <line x1="12" y1="8" x2="12.01" y2="8" />
            </svg>
          </button>
        </div>
      </div>

      <!-- Restaurant Header Info -->
      <section class="rest-head">
        <div>
          <h1>{{ restaurant.name }}</h1>
          <div class="rest-meta">
            <UeRating :value="restaurant.rating" :count="restaurant.rating_count" variant="inline" />
            <span>•</span>
            <span>{{ restaurant.cuisine_tags.join(' • ') }}</span>
            <span>•</span>
            <span>{{ restaurant.eta_min }}–{{ restaurant.eta_max }} min</span>
            <span>•</span>
            <span>{{ restaurant.delivery_fee === 0 ? '$0 Delivery' : `$${restaurant.delivery_fee.toFixed(2)} Delivery` }}</span>
          </div>
          <p class="rest-desc">{{ restaurant.description }}</p>
          <div class="rest-badges">
            <UeBadge v-if="restaurant.promo_label" variant="brand" size="md">{{ restaurant.promo_label }}</UeBadge>
            <UeBadge variant="neutral" size="md">{{ restaurant.hours }}</UeBadge>
            <UeBadge variant="neutral" size="md">{{ restaurant.address }}</UeBadge>
          </div>
        </div>

        <div class="rest-head__controls">
          <UeSegmentedControl
            v-model="fulfillment"
            :options="[
              { label: 'Delivery', value: 'delivery' },
              { label: 'Pickup', value: 'pickup' },
            ]"
          />
          <UeButton variant="secondary" pill @click="shareGroupOrder">
            Group order
          </UeButton>
        </div>
      </section>

      <!-- Featured items -->
      <section v-if="restaurant.featured_items?.length" class="featured-sec">
        <h2>Featured items</h2>
        <div class="featured-grid">
          <button
            v-for="item in restaurant.featured_items"
            :key="item.id"
            type="button"
            class="feat-card ue-focus-ring"
            @click="openItem(item)"
          >
            <div class="feat-card__media">
              <img :src="item.image" :alt="item.name" />
              <span v-if="item.badge" class="feat-card__badge">{{ item.badge }}</span>
              <span class="feat-card__plus">+</span>
            </div>
            <div class="feat-card__name">{{ item.name }}</div>
            <div class="feat-card__price">${{ item.price.toFixed(2) }}</div>
          </button>
        </div>
      </section>

      <!-- Menu Body -->
      <section class="menu-layout">
        <aside class="menu-nav">
          <div class="menu-nav__sticky">
            <h3>Menu</h3>
            <a
              v-for="cat in restaurant.menu_categories"
              :key="cat.id"
              :href="`#cat-${cat.id}`"
              class="menu-nav__link"
            >
              {{ cat.name }}
            </a>
            <a href="#reviews-section" class="menu-nav__link">Ratings & Reviews</a>
          </div>
        </aside>

        <div class="menu-content">
          <div
            v-for="cat in restaurant.menu_categories"
            :key="cat.id"
            :id="`cat-${cat.id}`"
            class="menu-cat"
          >
            <h2>{{ cat.name }}</h2>
            <div class="item-grid">
              <button
                v-for="item in cat.items"
                :key="item.id"
                type="button"
                class="item-card ue-focus-ring"
                @click="openItem(item)"
              >
                <div class="item-card__info">
                  <div class="item-card__name">{{ item.name }}</div>
                  <p class="item-card__desc">{{ item.description }}</p>
                  <div class="item-card__foot">
                    <span class="item-card__price">${{ item.price.toFixed(2) }}</span>
                    <span v-if="item.calories" class="item-card__cal">{{ item.calories }} cal</span>
                    <UeBadge v-if="item.is_spicy" variant="danger">Spicy</UeBadge>
                    <UeBadge v-else-if="item.is_vegan" variant="success">Vegan</UeBadge>
                    <UeBadge v-else-if="item.is_vegetarian" variant="neutral">Veg</UeBadge>
                  </div>
                </div>
                <div class="item-card__media">
                  <img :src="item.image" :alt="item.name" />
                  <span class="item-card__add">+</span>
                </div>
              </button>
            </div>
          </div>

          <!-- Reviews section -->
          <div id="reviews-section" class="reviews-sec">
            <div class="reviews-head">
              <div>
                <h2>Ratings & Reviews</h2>
                <p>{{ restaurant.rating.toFixed(1) }} ★ average across {{ restaurant.rating_count }}+ ratings</p>
              </div>
              <UeButton variant="secondary" pill @click="reviewOpen = true">Write a review</UeButton>
            </div>

            <div class="reviews-grid">
              <UeCard v-for="rev in restaurant.reviews" :key="rev.id" padding="md">
                <div class="rev-top">
                  <strong>{{ rev.author_name }}</strong>
                  <span class="rev-stars">{{ '★'.repeat(rev.rating) }}{{ '☆'.repeat(5 - rev.rating) }}</span>
                </div>
                <p class="rev-text">“{{ rev.comment }}”</p>
                <div class="rev-date">{{ formatDate(rev.created_at) }}</div>
              </UeCard>
            </div>
          </div>
        </div>
      </section>
    </main>

    <!-- Item Customization Modal -->
    <UeModal v-model="itemModalOpen" :title="selectedItem?.name || ''" size="md">
      <div v-if="selectedItem" class="cust-modal">
        <img :src="selectedItem.image" :alt="selectedItem.name" class="cust-img" />
        <p class="cust-desc">{{ selectedItem.description }}</p>

        <div v-for="group in selectedItem.option_groups" :key="group.id" class="opt-group">
          <div class="opt-group__head">
            <strong>{{ group.name }}</strong>
            <UeBadge :variant="group.is_required ? 'warning' : 'neutral'">
              {{ group.is_required ? 'Required' : `Optional (up to ${group.max_select})` }}
            </UeBadge>
          </div>
          <button
            v-for="opt in group.options"
            :key="opt.id"
            type="button"
            class="opt-row"
            :class="{ 'is-selected': isOptionSelected(group.name, opt.name) }"
            @click="toggleOption(group, opt)"
          >
            <span>{{ opt.name }}</span>
            <span class="opt-delta">{{ opt.price_delta > 0 ? `+$${opt.price_delta.toFixed(2)}` : 'Included' }}</span>
          </button>
        </div>

        <UeInput
          v-model="specialInstructions"
          label="Special instructions (optional)"
          placeholder="Add a note for the kitchen..."
        />

        <div class="cust-qty">
          <span>Quantity</span>
          <UeQuantityStepper v-model="itemQty" :min="1" :allow-remove="false" />
        </div>
      </div>

      <template #footer>
        <UeButton variant="ghost" @click="itemModalOpen = false">Cancel</UeButton>
        <UeButton variant="brand" pill :loading="addingToCart" @click="confirmAddToCart()">
          Add {{ itemQty }} to cart • ${{ modalTotal.toFixed(2) }}
        </UeButton>
      </template>
    </UeModal>

    <!-- Different restaurant cart conflict modal -->
    <UeModal v-model="conflictOpen" title="Start a new cart?" size="sm">
      <p style="margin: 0; color: var(--ue-text-secondary);">
        Your cart currently has items from <strong>{{ conflictName }}</strong>. Replacing it will clear those items and add your selection from <strong>{{ restaurant?.name }}</strong>.
      </p>
      <template #footer>
        <UeButton variant="ghost" @click="conflictOpen = false">Keep current cart</UeButton>
        <UeButton variant="danger" pill :loading="addingToCart" @click="confirmAddToCart(true)">
          Replace cart
        </UeButton>
      </template>
    </UeModal>

    <!-- Store Info Modal -->
    <UeModal v-model="infoOpen" :title="restaurant?.name || 'Store Info'" size="sm">
      <div v-if="restaurant" class="info-list">
        <div><strong>Address:</strong> {{ restaurant.address }}, {{ restaurant.area }}</div>
        <div><strong>Hours:</strong> {{ restaurant.hours }}</div>
        <div><strong>Phone:</strong> {{ restaurant.phone }}</div>
        <div><strong>Distance:</strong> {{ restaurant.distance_miles }} miles away</div>
        <div><strong>Dietary:</strong> {{ restaurant.dietary_tags.length ? restaurant.dietary_tags.join(', ') : 'Standard menu' }}</div>
      </div>
    </UeModal>

    <!-- Write Review Modal -->
    <UeModal v-model="reviewOpen" title="Write a review" size="sm">
      <div class="rev-form">
        <div class="star-picker">
          <button
            v-for="s in 5"
            :key="s"
            type="button"
            class="star-btn"
            :class="{ 'is-on': s <= reviewForm.rating }"
            @click="reviewForm.rating = s"
          >
            ★
          </button>
        </div>
        <UeInput
          v-model="reviewForm.comment"
          label="Your review"
          placeholder="How was the food and delivery?"
        />
      </div>
      <template #footer>
        <UeButton variant="ghost" @click="reviewOpen = false">Cancel</UeButton>
        <UeButton variant="brand" pill :loading="submittingReview" @click="submitReview">
          Post review
        </UeButton>
      </template>
    </UeModal>

    <AppFooter />
  </div>
</template>

<script setup>
import { computed, reactive, ref, watch } from 'vue';
import { useRoute, useRouter } from 'vue-router';
import AppFooter from '@/components/app/AppFooter.vue';
import AppNavbar from '@/components/app/AppNavbar.vue';
import {
  UeBadge,
  UeButton,
  UeCard,
  UeEmptyState,
  UeInput,
  UeModal,
  UeQuantityStepper,
  UeRating,
  UeSegmentedControl,
  UeSkeleton,
} from '@/design-system';
import { api } from '@/services/api';
import {
  addToCart,
  fetchRestaurantDetail,
  notify,
  store,
  toggleFavoriteRestaurant,
} from '@/stores/appState';

const route = useRoute();
const router = useRouter();

const restaurant = ref(null);
const loading = ref(true);
const errorMsg = ref('');
const heroFailed = ref(false);
const fulfillment = ref('delivery');

const infoOpen = ref(false);
const itemModalOpen = ref(false);
const selectedItem = ref(null);
const selectedOptions = ref([]);
const specialInstructions = ref('');
const itemQty = ref(1);
const addingToCart = ref(false);

const conflictOpen = ref(false);
const conflictName = ref('');

const reviewOpen = ref(false);
const submittingReview = ref(false);
const reviewForm = reactive({ rating: 5, comment: '' });

const heroImg = computed(() =>
  heroFailed.value
    ? restaurant.value?.cover_image || 'https://images.unsplash.com/photo-1504674900247-0877df9cc836?w=1200&q=80'
    : restaurant.value?.hero_image || restaurant.value?.cover_image,
);

const modalTotal = computed(() => {
  if (!selectedItem.value) return 0;
  const extras = selectedOptions.value.reduce((acc, o) => acc + Number(o.price_delta || 0), 0);
  return (selectedItem.value.price + extras) * itemQty.value;
});

async function load() {
  const id = route.params.id || route.query.id;
  if (!id) {
    errorMsg.value = 'No restaurant selected.';
    loading.value = false;
    return;
  }
  errorMsg.value = '';
  heroFailed.value = false;
  loading.value = !store.restaurantCache[String(id)];
  try {
    restaurant.value = await fetchRestaurantDetail(String(id));
  } catch (err) {
    errorMsg.value = err.message || 'Could not load restaurant details.';
  } finally {
    loading.value = false;
  }
}

watch(() => route.params.id, load, { immediate: true });

async function onFavorite() {
  if (!restaurant.value) return;
  const flag = await toggleFavoriteRestaurant(restaurant.value.id);
  if (flag !== null) restaurant.value.is_favorite = flag;
}

function shareGroupOrder() {
  const url = window.location.href;
  navigator.clipboard?.writeText(url).catch(() => {});
  notify('Group order link copied to clipboard!', 'info');
}

function openItem(item) {
  selectedItem.value = item;
  itemQty.value = 1;
  specialInstructions.value = '';
  selectedOptions.value = [];
  // Pre-select first option for required groups
  (item.option_groups || []).forEach((g) => {
    if (g.is_required && g.options?.length) {
      selectedOptions.value.push({
        group_name: g.name,
        option_name: g.options[0].name,
        price_delta: g.options[0].price_delta,
      });
    }
  });
  itemModalOpen.value = true;
}

function isOptionSelected(groupName, optionName) {
  return selectedOptions.value.some((o) => o.group_name === groupName && o.option_name === optionName);
}

function toggleOption(group, opt) {
  const idx = selectedOptions.value.findIndex(
    (o) => o.group_name === group.name && o.option_name === opt.name,
  );
  if (group.max_select === 1) {
    selectedOptions.value = selectedOptions.value.filter((o) => o.group_name !== group.name);
    selectedOptions.value.push({
      group_name: group.name,
      option_name: opt.name,
      price_delta: opt.price_delta,
    });
    return;
  }
  if (idx !== -1) {
    selectedOptions.value.splice(idx, 1);
  } else {
    const inGroup = selectedOptions.value.filter((o) => o.group_name === group.name);
    if (inGroup.length >= group.max_select) {
      notify(`You can pick up to ${group.max_select} options for ${group.name}.`, 'warning');
      return;
    }
    selectedOptions.value.push({
      group_name: group.name,
      option_name: opt.name,
      price_delta: opt.price_delta,
    });
  }
}

async function confirmAddToCart(replace = false) {
  if (!store.user) {
    itemModalOpen.value = false;
    notify('Please sign in to add items to your cart.', 'warning');
    router.push({ path: '/sign-in', query: { redirect: route.fullPath } });
    return;
  }
  addingToCart.value = true;
  try {
    await addToCart({
      menu_item_id: selectedItem.value.id,
      quantity: itemQty.value,
      selected_options: selectedOptions.value,
      special_instructions: specialInstructions.value,
      replace_cart: replace,
    });
    itemModalOpen.value = false;
    conflictOpen.value = false;
    notify(`Added ${selectedItem.value.name} to cart`);
    store.cartDrawerOpen = true;
  } catch (err) {
    if (err.status === 409 && err.detail?.code === 'DIFFERENT_RESTAURANT') {
      conflictName.value = err.detail.current_restaurant_name || 'another restaurant';
      conflictOpen.value = true;
    } else {
      notify(err.message || 'Could not add item to cart', 'error');
    }
  } finally {
    addingToCart.value = false;
  }
}

async function submitReview() {
  if (!store.user) {
    reviewOpen.value = false;
    router.push({ path: '/sign-in', query: { redirect: route.fullPath } });
    return;
  }
  if (reviewForm.comment.trim().length < 3) {
    notify('Please write a short comment first.', 'warning');
    return;
  }
  submittingReview.value = true;
  try {
    const rev = await api.addReview(restaurant.value.id, {
      rating: reviewForm.rating,
      comment: reviewForm.comment.trim(),
    });
    restaurant.value.reviews.unshift(rev);
    restaurant.value.rating_count += 1;
    reviewForm.comment = '';
    reviewForm.rating = 5;
    reviewOpen.value = false;
    notify('Thanks! Your review has been posted.');
  } catch (err) {
    notify(err.message || 'Could not submit review', 'error');
  } finally {
    submittingReview.value = false;
  }
}

function formatDate(iso) {
  return new Date(iso).toLocaleDateString(undefined, {
    month: 'short',
    day: 'numeric',
    year: 'numeric',
  });
}
</script>

<style scoped>
.rest-page { min-height: 100vh; display: flex; flex-direction: column; }
.rest-loading { padding: 40px 24px; flex: 1; }
.rest-main { flex: 1; padding-top: 18px; display: flex; flex-direction: column; gap: 28px; }

.back-row { display: flex; }

.hero {
  position: relative;
  height: clamp(220px, 34vw, 340px);
  border-radius: var(--ue-radius-xl);
  overflow: hidden;
  background: var(--ue-bg-subtle);
  border: 1px solid var(--ue-border-subtle);
}

.hero img { width: 100%; height: 100%; object-fit: cover; }

.hero__actions {
  position: absolute;
  top: 16px;
  right: 16px;
  display: flex;
  gap: 10px;
}

.circle-btn {
  width: 42px;
  height: 42px;
  border-radius: 50%;
  border: none;
  background: rgba(0, 0, 0, 0.58);
  backdrop-filter: blur(8px);
  color: #fff;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
}

.circle-btn.is-fav { background: #fff; color: #ef4444; }

.rest-head {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: flex-start;
  gap: 20px;
}

.rest-head h1 { margin: 0 0 8px; font-size: clamp(1.9rem, 3.5vw, 2.75rem); letter-spacing: -0.03em; }

.rest-meta {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 8px;
  font-size: var(--ue-text-sm);
  color: var(--ue-text-secondary);
}

.rest-desc { margin: 10px 0 12px; max-width: 680px; color: var(--ue-text-secondary); font-size: var(--ue-text-sm); }

.rest-badges { display: flex; flex-wrap: wrap; gap: 8px; }

.rest-head__controls {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 10px;
}

.featured-sec h2,
.menu-cat h2,
.reviews-sec h2 {
  margin: 0 0 14px;
  font-size: var(--ue-text-2xl);
  font-weight: 700;
}

.featured-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(210px, 1fr));
  gap: 16px;
}

.feat-card {
  background: transparent;
  border: none;
  padding: 0;
  text-align: left;
  color: inherit;
  cursor: pointer;
}

.feat-card__media {
  position: relative;
  aspect-ratio: 4 / 3;
  border-radius: var(--ue-radius-lg);
  overflow: hidden;
  background: var(--ue-bg-subtle);
  margin-bottom: 8px;
}

.feat-card__media img { width: 100%; height: 100%; object-fit: cover; transition: transform var(--ue-duration-base) var(--ue-ease); }
.feat-card:hover .feat-card__media img { transform: scale(1.04); }

.feat-card__badge {
  position: absolute;
  top: 8px;
  left: 8px;
  padding: 3px 8px;
  border-radius: var(--ue-radius-pill);
  background: var(--ue-brand);
  color: #041b0f;
  font-size: 11px;
  font-weight: 700;
}

.feat-card__plus,
.item-card__add {
  position: absolute;
  bottom: 8px;
  right: 8px;
  width: 32px;
  height: 32px;
  border-radius: 50%;
  background: var(--ue-accent-bg);
  color: var(--ue-accent-text);
  font-size: 20px;
  font-weight: 600;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  box-shadow: var(--ue-shadow-sm);
}

.feat-card__name { font-weight: 600; font-size: var(--ue-text-sm); }
.feat-card__price { font-size: var(--ue-text-sm); color: var(--ue-text-secondary); }

.menu-layout {
  display: grid;
  grid-template-columns: 200px 1fr;
  gap: 32px;
}

.menu-nav__sticky {
  position: sticky;
  top: calc(var(--ue-navbar-height) + 20px);
  display: flex;
  flex-direction: column;
  gap: 6px;
}

.menu-nav__sticky h3 { margin: 0 0 8px; font-size: var(--ue-text-sm); color: var(--ue-text-tertiary); text-transform: uppercase; letter-spacing: 0.05em; }

.menu-nav__link {
  padding: 8px 10px;
  border-radius: var(--ue-radius-sm);
  font-size: var(--ue-text-sm);
  color: var(--ue-text-secondary);
}

.menu-nav__link:hover { background: var(--ue-bg-subtle); color: var(--ue-text-primary); }

.menu-content { display: flex; flex-direction: column; gap: 36px; }

.item-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(320px, 1fr));
  gap: 14px;
}

.item-card {
  display: flex;
  justify-content: space-between;
  gap: 14px;
  padding: 14px;
  border-radius: var(--ue-radius-lg);
  border: 1px solid var(--ue-border-subtle);
  background: var(--ue-bg-surface);
  color: var(--ue-text-primary);
  text-align: left;
  cursor: pointer;
  transition: border-color var(--ue-duration-fast) var(--ue-ease), background-color var(--ue-duration-fast) var(--ue-ease);
}

.item-card:hover { border-color: var(--ue-border-strong); background: var(--ue-bg-elevated); }

.item-card__info { flex: 1; display: flex; flex-direction: column; gap: 6px; min-width: 0; }
.item-card__name { font-weight: 700; font-size: var(--ue-text-base); }
.item-card__desc { margin: 0; font-size: var(--ue-text-xs); color: var(--ue-text-secondary); display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden; }
.item-card__foot { margin-top: auto; display: flex; flex-wrap: wrap; align-items: center; gap: 8px; font-size: var(--ue-text-sm); }
.item-card__price { font-weight: 600; }
.item-card__cal { font-size: var(--ue-text-xs); color: var(--ue-text-tertiary); }

.item-card__media { position: relative; width: 112px; height: 112px; border-radius: var(--ue-radius-md); overflow: hidden; flex-shrink: 0; background: var(--ue-bg-subtle); }
.item-card__media img { width: 100%; height: 100%; object-fit: cover; }

.reviews-head { display: flex; justify-content: space-between; align-items: center; margin-bottom: 16px; gap: 12px; flex-wrap: wrap; }
.reviews-head p { margin: 0; font-size: var(--ue-text-sm); color: var(--ue-text-secondary); }
.reviews-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(260px, 1fr)); gap: 14px; }
.rev-top { display: flex; justify-content: space-between; margin-bottom: 6px; }
.rev-stars { color: var(--ue-amber-500); font-size: 13px; }
.rev-text { margin: 0 0 8px; font-size: var(--ue-text-sm); color: var(--ue-text-secondary); }
.rev-date { font-size: var(--ue-text-xs); color: var(--ue-text-tertiary); }

/* Customization Modal */
.cust-modal { display: flex; flex-direction: column; gap: 16px; }
.cust-img { width: 100%; height: 190px; object-fit: cover; border-radius: var(--ue-radius-md); }
.cust-desc { margin: 0; font-size: var(--ue-text-sm); color: var(--ue-text-secondary); }
.opt-group { display: flex; flex-direction: column; gap: 6px; }
.opt-group__head { display: flex; justify-content: space-between; align-items: center; font-size: var(--ue-text-sm); margin-bottom: 2px; }
.opt-row {
  display: flex;
  justify-content: space-between;
  padding: 10px 12px;
  border-radius: var(--ue-radius-sm);
  border: 1px solid var(--ue-border-subtle);
  background: var(--ue-bg-surface);
  color: var(--ue-text-primary);
  cursor: pointer;
  font-size: var(--ue-text-sm);
}
.opt-row.is-selected { border-color: var(--ue-brand); background: var(--ue-brand-soft); }
.opt-delta { color: var(--ue-text-secondary); font-size: var(--ue-text-xs); }
.cust-qty { display: flex; align-items: center; justify-content: space-between; padding-top: 8px; }

.info-list { display: flex; flex-direction: column; gap: 10px; font-size: var(--ue-text-sm); color: var(--ue-text-secondary); }
.info-list strong { color: var(--ue-text-primary); }

.rev-form { display: flex; flex-direction: column; gap: 14px; }
.star-picker { display: flex; gap: 6px; }
.star-btn { font-size: 28px; background: transparent; border: none; color: var(--ue-border-default); cursor: pointer; }
.star-btn.is-on { color: var(--ue-amber-500); }

@media (max-width: 860px) {
  .menu-layout { grid-template-columns: 1fr; }
  .menu-nav { display: none; }
}
</style>
