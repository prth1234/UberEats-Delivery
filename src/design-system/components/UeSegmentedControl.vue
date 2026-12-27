<template>
  <div class="ue-seg" role="tablist">
    <div class="ue-seg__thumb" :style="thumbStyle" />
    <button
      v-for="opt in options"
      :key="opt.value"
      type="button"
      role="tab"
      :aria-selected="modelValue === opt.value"
      class="ue-seg__btn ue-focus-ring"
      :class="{ 'is-active': modelValue === opt.value }"
      @click="$emit('update:modelValue', opt.value)"
    >
      {{ opt.label }}
    </button>
  </div>
</template>

<script setup>
import { computed } from 'vue';

const props = defineProps({
  modelValue: { type: [String, Number], required: true },
  options: { type: Array, required: true },
});

defineEmits(['update:modelValue']);

const activeIndex = computed(() =>
  Math.max(0, props.options.findIndex((o) => o.value === props.modelValue)),
);

const thumbStyle = computed(() => {
  const count = props.options.length || 1;
  return {
    width: `calc((100% - 6px) / ${count})`,
    transform: `translateX(${activeIndex.value * 100}%)`,
  };
});
</script>

<style scoped>
.ue-seg {
  position: relative;
  display: inline-grid;
  grid-auto-flow: column;
  grid-auto-columns: 1fr;
  padding: 3px;
  background: var(--ue-bg-subtle);
  border: 1px solid var(--ue-border-subtle);
  border-radius: var(--ue-radius-pill);
  min-width: 196px;
}

.ue-seg__thumb {
  position: absolute;
  top: 3px;
  left: 3px;
  height: calc(100% - 6px);
  border-radius: var(--ue-radius-pill);
  background: var(--ue-accent-bg);
  transition: transform var(--ue-duration-base) var(--ue-ease);
  pointer-events: none;
}

.ue-seg__btn {
  position: relative;
  z-index: 1;
  height: 34px;
  padding: 0 16px;
  border: none;
  background: transparent;
  color: var(--ue-text-secondary);
  font-size: var(--ue-text-sm);
  font-weight: 600;
  border-radius: var(--ue-radius-pill);
  cursor: pointer;
  transition: color var(--ue-duration-fast) var(--ue-ease);
}

.ue-seg__btn.is-active {
  color: var(--ue-accent-text);
}
</style>
