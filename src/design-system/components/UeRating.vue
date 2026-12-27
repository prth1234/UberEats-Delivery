<template>
  <span class="ue-rating" :class="[`ue-rating--${variant}`]">
    <svg width="13" height="13" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">
      <path d="M12 2l2.9 6.26L22 9.27l-5 4.87 1.18 6.88L12 17.77l-6.18 3.25L7 14.14 2 9.27l7.1-1.01L12 2z" />
    </svg>
    <span class="ue-rating__value">{{ Number(value).toFixed(1) }}</span>
    <span v-if="count !== null" class="ue-rating__count">({{ formattedCount }})</span>
  </span>
</template>

<script setup>
import { computed } from 'vue';

const props = defineProps({
  value: { type: Number, required: true },
  count: { type: Number, default: null },
  variant: { type: String, default: 'pill', validator: (v) => ['pill', 'inline'].includes(v) },
});

const formattedCount = computed(() => {
  if (props.count === null) return '';
  return props.count >= 1000 ? `${(props.count / 1000).toFixed(1)}k+` : `${props.count}`;
});
</script>

<style scoped>
.ue-rating {
  display: inline-flex;
  align-items: center;
  gap: 4px;
  font-weight: 600;
  font-size: var(--ue-text-xs);
  line-height: 1;
}

.ue-rating--pill {
  padding: 5px 8px;
  border-radius: var(--ue-radius-pill);
  background: var(--ue-bg-subtle);
  color: var(--ue-text-primary);
}

.ue-rating--pill svg {
  color: var(--ue-brand);
}

.ue-rating--inline {
  color: var(--ue-text-primary);
  font-size: var(--ue-text-sm);
}

.ue-rating--inline svg {
  color: var(--ue-amber-500);
}

.ue-rating__count {
  color: var(--ue-text-secondary);
  font-weight: 400;
}
</style>
