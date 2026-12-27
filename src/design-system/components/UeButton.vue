<template>
  <component
    :is="to ? 'router-link' : href ? 'a' : 'button'"
    :to="to || undefined"
    :href="href || undefined"
    :type="!to && !href ? type : undefined"
    :disabled="!to && !href ? disabled || loading : undefined"
    :aria-busy="loading ? 'true' : undefined"
    class="ue-btn ue-focus-ring"
    :class="[
      `ue-btn--${variant}`,
      `ue-btn--${size}`,
      {
        'ue-btn--pill': pill,
        'ue-btn--block': block,
        'ue-btn--icon-only': iconOnly,
        'is-loading': loading,
      },
    ]"
    @click="handleClick"
  >
    <span v-if="loading" class="ue-btn__spinner" aria-hidden="true" />
    <span class="ue-btn__content" :class="{ 'is-hidden': loading }">
      <slot name="prefix" />
      <slot />
      <slot name="suffix" />
    </span>
  </component>
</template>

<script setup>
const props = defineProps({
  variant: {
    type: String,
    default: 'primary',
    validator: (v) => ['primary', 'brand', 'secondary', 'outline', 'ghost', 'danger'].includes(v),
  },
  size: {
    type: String,
    default: 'md',
    validator: (v) => ['sm', 'md', 'lg'].includes(v),
  },
  type: { type: String, default: 'button' },
  pill: { type: Boolean, default: false },
  block: { type: Boolean, default: false },
  iconOnly: { type: Boolean, default: false },
  loading: { type: Boolean, default: false },
  disabled: { type: Boolean, default: false },
  to: { type: [String, Object], default: null },
  href: { type: String, default: null },
});

const emit = defineEmits(['click']);

function handleClick(e) {
  if (props.disabled || props.loading) {
    e.preventDefault();
    return;
  }
  emit('click', e);
}
</script>

<style scoped>
.ue-btn {
  position: relative;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  border: 1px solid transparent;
  border-radius: var(--ue-radius-sm);
  font-weight: 600;
  letter-spacing: -0.01em;
  line-height: 1;
  cursor: pointer;
  white-space: nowrap;
  user-select: none;
  transition:
    background-color var(--ue-duration-fast) var(--ue-ease),
    border-color var(--ue-duration-fast) var(--ue-ease),
    color var(--ue-duration-fast) var(--ue-ease),
    transform var(--ue-duration-fast) var(--ue-ease),
    box-shadow var(--ue-duration-fast) var(--ue-ease);
}

.ue-btn:active:not(:disabled) {
  transform: scale(0.98);
}

.ue-btn:disabled {
  opacity: 0.45;
  cursor: not-allowed;
}

.ue-btn--sm {
  height: 34px;
  padding: 0 12px;
  font-size: var(--ue-text-xs);
}

.ue-btn--md {
  height: 42px;
  padding: 0 18px;
  font-size: var(--ue-text-sm);
}

.ue-btn--lg {
  height: 50px;
  padding: 0 24px;
  font-size: var(--ue-text-base);
}

.ue-btn--icon-only.ue-btn--sm { width: 34px; padding: 0; }
.ue-btn--icon-only.ue-btn--md { width: 42px; padding: 0; }
.ue-btn--icon-only.ue-btn--lg { width: 50px; padding: 0; }

.ue-btn--pill {
  border-radius: var(--ue-radius-pill);
}

.ue-btn--block {
  display: flex;
  width: 100%;
}

/* Variants */
.ue-btn--primary {
  background: var(--ue-accent-bg);
  color: var(--ue-accent-text);
}
.ue-btn--primary:hover:not(:disabled) {
  background: var(--ue-accent-hover);
  box-shadow: var(--ue-shadow-sm);
}

.ue-btn--brand {
  background: var(--ue-brand);
  color: #041b0f;
}
.ue-btn--brand:hover:not(:disabled) {
  background: var(--ue-brand-hover);
  box-shadow: 0 6px 20px rgba(6, 193, 103, 0.28);
}

.ue-btn--secondary {
  background: var(--ue-bg-subtle);
  color: var(--ue-text-primary);
  border-color: var(--ue-border-subtle);
}
.ue-btn--secondary:hover:not(:disabled) {
  background: var(--ue-bg-hover);
}

.ue-btn--outline {
  background: transparent;
  color: var(--ue-text-primary);
  border-color: var(--ue-border-default);
}
.ue-btn--outline:hover:not(:disabled) {
  background: var(--ue-bg-subtle);
  border-color: var(--ue-border-strong);
}

.ue-btn--ghost {
  background: transparent;
  color: var(--ue-text-secondary);
}
.ue-btn--ghost:hover:not(:disabled) {
  background: var(--ue-bg-subtle);
  color: var(--ue-text-primary);
}

.ue-btn--danger {
  background: rgba(239, 68, 68, 0.14);
  color: #f87171;
  border-color: rgba(239, 68, 68, 0.25);
}
.ue-btn--danger:hover:not(:disabled) {
  background: var(--ue-red-500);
  color: #fff;
}

.ue-btn__content {
  display: inline-flex;
  align-items: center;
  gap: 8px;
}

.ue-btn__content.is-hidden {
  opacity: 0;
}

.ue-btn__spinner {
  position: absolute;
  width: 16px;
  height: 16px;
  border: 2px solid currentColor;
  border-right-color: transparent;
  border-radius: 50%;
  animation: ue-spin 0.65s linear infinite;
}
</style>
