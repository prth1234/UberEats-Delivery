<template>
  <article class="rcard">
    <router-link :to="`/restaurant/${restaurant.slug || restaurant.id}`" class="rcard__media">
      <img
        :src="imgSrc"
        :alt="restaurant.name"
        loading="lazy"
        @error="onImgError"
      />
      <span v-if="restaurant.promo_label" class="rcard__promo">{{ restaurant.promo_label }}</span>
      <button
        type="button"
        class="rcard__fav ue-focus-ring"
        :class="{ 'is-fav': restaurant.is_favorite }"
        :aria-label="restaurant.is_favorite ? 'Remove from favorites' : 'Save to favorites'"
        @click.prevent="onToggleFav"
      >
        <svg width="17" height="17" viewBox="0 0 24 24" :fill="restaurant.is_favorite ? 'currentColor' : 'none'" stroke="currentColor" stroke-width="2.1">
          <path d="M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 0 0 0-7.78z" />
        </svg>
      </button>
    </router-link>

    <router-link :to="`/restaurant/${restaurant.slug || restaurant.id}`" class="rcard__body">
      <div class="rcard__row">
        <h3 class="rcard__title">{{ restaurant.name }}</h3>
        <UeRating :value="restaurant.rating" />
      </div>
      <div class="rcard__meta">
        <span>{{ restaurant.delivery_fee === 0 ? '$0 Delivery Fee' : `$${restaurant.delivery_fee.toFixed(2)} Fee` }}</span>
        <span>•</span>
        <span>{{ restaurant.eta_min }}–{{ restaurant.eta_max }} min</span>
      </div>
      <div class="rcard__tags">
        {{ restaurant.cuisine_tags.slice(0, 3).join(' • ') }}
      </div>
    </router-link>
  </article>
</template>

<script setup>
import { computed, ref } from 'vue';
import { UeRating } from '@/design-system';
import { toggleFavoriteRestaurant } from '@/stores/appState';

const props = defineProps({
  restaurant: { type: Object, required: true },
});

const FALLBACK_IMG = 'https://images.unsplash.com/photo-1504674900247-0877df9cc836?w=800&q=80';
const failed = ref(false);
const imgSrc = computed(() => (failed.value ? FALLBACK_IMG : props.restaurant.cover_image || FALLBACK_IMG));

function onImgError() {
  failed.value = true;
}

async function onToggleFav() {
  await toggleFavoriteRestaurant(props.restaurant.id);
}
</script>

<style scoped>
.rcard {
  display: flex;
  flex-direction: column;
  gap: 10px;
  group: true;
}

.rcard__media {
  position: relative;
  display: block;
  aspect-ratio: 16 / 10;
  border-radius: var(--ue-radius-lg);
  overflow: hidden;
  background: var(--ue-bg-subtle);
  border: 1px solid var(--ue-border-subtle);
}

.rcard__media img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  transition: transform var(--ue-duration-slow) var(--ue-ease);
}

.rcard:hover .rcard__media img {
  transform: scale(1.04);
}

.rcard__promo {
  position: absolute;
  top: 10px;
  left: 10px;
  padding: 4px 10px;
  border-radius: var(--ue-radius-pill);
  background: var(--ue-brand);
  color: #041b0f;
  font-size: 11px;
  font-weight: 700;
  box-shadow: var(--ue-shadow-sm);
}

.rcard__fav {
  position: absolute;
  top: 10px;
  right: 10px;
  width: 34px;
  height: 34px;
  border-radius: 50%;
  border: none;
  background: rgba(0, 0, 0, 0.56);
  backdrop-filter: blur(6px);
  color: #fff;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  transition: transform var(--ue-duration-fast) var(--ue-ease), color var(--ue-duration-fast) var(--ue-ease);
}

.rcard__fav:hover { transform: scale(1.08); }
.rcard__fav.is-fav { color: #ef4444; background: rgba(255, 255, 255, 0.92); }

.rcard__body {
  display: flex;
  flex-direction: column;
  gap: 3px;
}

.rcard__row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 8px;
}

.rcard__title {
  margin: 0;
  font-size: var(--ue-text-base);
  font-weight: 700;
  color: var(--ue-text-primary);
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.rcard__meta {
  display: flex;
  align-items: center;
  gap: 6px;
  font-size: var(--ue-text-xs);
  color: var(--ue-text-secondary);
}

.rcard__tags {
  font-size: var(--ue-text-xs);
  color: var(--ue-text-tertiary);
}
</style>
