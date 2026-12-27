<template>
  <span class="ue-badge" :class="[`ue-badge--${variant}`, `ue-badge--${tone}`, `ue-badge--${size}`]">
    <slot />
  </span>
</template>

<script setup>
defineProps({
  variant: {
    type: String,
    default: 'brand',
    validator: (v) => ['brand', 'neutral', 'success', 'warning', 'danger', 'info'].includes(v),
  },
  tone: { type: String, default: 'soft', validator: (v) => ['soft', 'solid'].includes(v) },
  size: { type: String, default: 'sm', validator: (v) => ['sm', 'md'].includes(v) },
});
</script>

<style scoped>
.ue-badge {
  display: inline-flex;
  align-items: center;
  gap: 5px;
  border-radius: var(--ue-radius-pill);
  font-weight: 600;
  letter-spacing: 0.01em;
  white-space: nowrap;
}

.ue-badge--sm { padding: 3px 9px; font-size: 11px; line-height: 1.25; }
.ue-badge--md { padding: 5px 12px; font-size: var(--ue-text-xs); line-height: 1.3; }

.ue-badge--brand.ue-badge--soft { background: var(--ue-brand-soft); color: var(--ue-brand-text); }
.ue-badge--brand.ue-badge--solid { background: var(--ue-brand); color: #041b0f; }

.ue-badge--neutral.ue-badge--soft { background: var(--ue-bg-subtle); color: var(--ue-text-secondary); }
.ue-badge--neutral.ue-badge--solid { background: var(--ue-text-primary); color: var(--ue-text-inverse); }

.ue-badge--success.ue-badge--soft { background: rgba(16, 185, 129, 0.14); color: #34d399; }
.ue-badge--success.ue-badge--solid { background: #10b981; color: #032116; }

.ue-badge--warning.ue-badge--soft { background: rgba(245, 158, 11, 0.16); color: #fbbf24; }
.ue-badge--warning.ue-badge--solid { background: #f59e0b; color: #241602; }

.ue-badge--danger.ue-badge--soft { background: rgba(239, 68, 68, 0.15); color: #f87171; }
.ue-badge--danger.ue-badge--solid { background: #ef4444; color: #fff; }

.ue-badge--info.ue-badge--soft { background: rgba(59, 130, 246, 0.16); color: #60a5fa; }
.ue-badge--info.ue-badge--solid { background: #3b82f6; color: #fff; }
</style>
