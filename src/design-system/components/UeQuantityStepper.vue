<template>
  <div class="ue-stepper" :class="[`ue-stepper--${size}`]">
    <button
      type="button"
      class="ue-stepper__btn ue-focus-ring"
      :disabled="modelValue <= min"
      aria-label="Decrease quantity"
      @click="decrement"
    >
      <svg v-if="modelValue === 1 && allowRemove" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2">
        <path d="M3 6h18M8 6V4h8v2M19 6l-1 14H6L5 6" stroke-linecap="round" stroke-linejoin="round" />
      </svg>
      <svg v-else width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5">
        <path d="M5 12h14" stroke-linecap="round" />
      </svg>
    </button>
    <span class="ue-stepper__value">{{ modelValue }}</span>
    <button
      type="button"
      class="ue-stepper__btn ue-focus-ring"
      :disabled="modelValue >= max"
      aria-label="Increase quantity"
      @click="increment"
    >
      <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5">
        <path d="M12 5v14M5 12h14" stroke-linecap="round" />
      </svg>
    </button>
  </div>
</template>

<script setup>
const props = defineProps({
  modelValue: { type: Number, default: 1 },
  min: { type: Number, default: 0 },
  max: { type: Number, default: 99 },
  allowRemove: { type: Boolean, default: true },
  size: { type: String, default: 'md', validator: (v) => ['sm', 'md'].includes(v) },
});

const emit = defineEmits(['update:modelValue', 'change']);

function decrement() {
  if (props.modelValue <= props.min) return;
  const next = props.modelValue - 1;
  emit('update:modelValue', next);
  emit('change', next);
}

function increment() {
  if (props.modelValue >= props.max) return;
  const next = props.modelValue + 1;
  emit('update:modelValue', next);
  emit('change', next);
}
</script>

<style scoped>
.ue-stepper {
  display: inline-flex;
  align-items: center;
  background: var(--ue-bg-subtle);
  border: 1px solid var(--ue-border-subtle);
  border-radius: var(--ue-radius-pill);
  padding: 2px;
  gap: 2px;
}

.ue-stepper__btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  border: none;
  border-radius: 50%;
  background: transparent;
  color: var(--ue-text-primary);
  cursor: pointer;
  transition: background-color var(--ue-duration-fast) var(--ue-ease);
}

.ue-stepper__btn:hover:not(:disabled) {
  background: var(--ue-bg-hover);
}

.ue-stepper__btn:disabled {
  opacity: 0.35;
  cursor: not-allowed;
}

.ue-stepper--sm .ue-stepper__btn { width: 26px; height: 26px; }
.ue-stepper--md .ue-stepper__btn { width: 32px; height: 32px; }

.ue-stepper__value {
  min-width: 24px;
  text-align: center;
  font-weight: 600;
  font-size: var(--ue-text-sm);
}
</style>
