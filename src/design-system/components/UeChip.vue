<template>
  <button
    type="button"
    class="ue-chip ue-focus-ring"
    :class="{ 'is-active': active }"
    @click="$emit('click', $event)"
  >
    <slot name="prefix" />
    <span><slot /></span>
    <span v-if="count !== null" class="ue-chip__count">{{ count }}</span>
    <slot name="suffix" />
  </button>
</template>

<script setup>
defineProps({
  active: { type: Boolean, default: false },
  count: { type: Number, default: null },
});
defineEmits(['click']);
</script>

<style scoped>
.ue-chip {
  display: inline-flex;
  align-items: center;
  gap: 7px;
  height: 36px;
  padding: 0 14px;
  border-radius: var(--ue-radius-pill);
  border: 1px solid var(--ue-border-subtle);
  background: var(--ue-bg-elevated);
  color: var(--ue-text-primary);
  font-size: var(--ue-text-sm);
  font-weight: 500;
  white-space: nowrap;
  cursor: pointer;
  transition: all var(--ue-duration-fast) var(--ue-ease);
}

.ue-chip:hover {
  background: var(--ue-bg-hover);
  border-color: var(--ue-border-default);
}

.ue-chip.is-active {
  background: var(--ue-accent-bg);
  color: var(--ue-accent-text);
  border-color: var(--ue-accent-bg);
}

.ue-chip__count {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-width: 18px;
  height: 18px;
  padding: 0 5px;
  border-radius: 999px;
  background: var(--ue-brand);
  color: #041b0f;
  font-size: 11px;
  font-weight: 700;
}
</style>
