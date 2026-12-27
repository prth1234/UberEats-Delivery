<template>
  <div class="ue-avatar" :class="[`ue-avatar--${size}`]">
    <img v-if="src && !errored" :src="src" :alt="name" @error="errored = true" />
    <span v-else>{{ initials }}</span>
  </div>
</template>

<script setup>
import { computed, ref } from 'vue';

const props = defineProps({
  src: { type: String, default: '' },
  name: { type: String, default: 'U' },
  size: { type: String, default: 'md', validator: (v) => ['sm', 'md', 'lg'].includes(v) },
});

const errored = ref(false);
const initials = computed(() =>
  props.name
    .split(/\s+/)
    .filter(Boolean)
    .slice(0, 2)
    .map((p) => p[0].toUpperCase())
    .join('') || 'U',
);
</script>

<style scoped>
.ue-avatar {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  border-radius: 50%;
  overflow: hidden;
  background: var(--ue-brand-soft);
  color: var(--ue-brand-text);
  font-weight: 700;
  flex-shrink: 0;
}

.ue-avatar img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.ue-avatar--sm { width: 30px; height: 30px; font-size: 11px; }
.ue-avatar--md { width: 38px; height: 38px; font-size: 13px; }
.ue-avatar--lg { width: 52px; height: 52px; font-size: 18px; }
</style>
