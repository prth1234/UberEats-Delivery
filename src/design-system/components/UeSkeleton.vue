<template>
  <div
    class="ue-skeleton"
    :class="[`ue-skeleton--${variant}`]"
    :style="{ width, height, borderRadius: radius || undefined }"
    aria-hidden="true"
  />
</template>

<script setup>
defineProps({
  variant: { type: String, default: 'rect', validator: (v) => ['rect', 'text', 'circle'].includes(v) },
  width: { type: String, default: '100%' },
  height: { type: String, default: '16px' },
  radius: { type: String, default: '' },
});
</script>

<style scoped>
.ue-skeleton {
  background: linear-gradient(
    90deg,
    var(--ue-skeleton-base) 25%,
    var(--ue-skeleton-shine) 50%,
    var(--ue-skeleton-base) 75%
  );
  background-size: 200% 100%;
  animation: ue-shimmer 1.4s ease-in-out infinite;
}

.ue-skeleton--rect { border-radius: var(--ue-radius-md); }
.ue-skeleton--text { border-radius: var(--ue-radius-xs); }
.ue-skeleton--circle { border-radius: 50%; }
</style>
