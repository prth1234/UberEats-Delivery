<template>
  <component
    :is="to ? 'router-link' : 'div'"
    :to="to || undefined"
    class="ue-card"
    :class="[
      `ue-card--pad-${padding}`,
      { 'is-interactive': interactive || !!to, 'is-elevated': elevated },
    ]"
  >
    <slot />
  </component>
</template>

<script setup>
defineProps({
  to: { type: [String, Object], default: null },
  interactive: { type: Boolean, default: false },
  elevated: { type: Boolean, default: false },
  padding: { type: String, default: 'md', validator: (v) => ['none', 'sm', 'md', 'lg'].includes(v) },
});
</script>

<style scoped>
.ue-card {
  display: block;
  background: var(--ue-bg-surface);
  border: 1px solid var(--ue-border-subtle);
  border-radius: var(--ue-radius-lg);
  overflow: hidden;
  transition: transform var(--ue-duration-base) var(--ue-ease), border-color var(--ue-duration-fast) var(--ue-ease), box-shadow var(--ue-duration-base) var(--ue-ease);
}

.ue-card.is-elevated {
  background: var(--ue-bg-elevated);
  box-shadow: var(--ue-shadow-sm);
}

.ue-card.is-interactive {
  cursor: pointer;
}

.ue-card.is-interactive:hover {
  transform: translateY(-2px);
  border-color: var(--ue-border-default);
  box-shadow: var(--ue-shadow-md);
}

.ue-card--pad-none { padding: 0; }
.ue-card--pad-sm { padding: var(--ue-space-3); }
.ue-card--pad-md { padding: var(--ue-space-5); }
.ue-card--pad-lg { padding: var(--ue-space-6); }
</style>
