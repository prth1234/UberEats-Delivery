<template>
  <div class="ue-empty">
    <div v-if="$slots.icon || icon" class="ue-empty__icon">
      <slot name="icon">{{ icon }}</slot>
    </div>
    <h3 class="ue-empty__title">{{ title }}</h3>
    <p v-if="description" class="ue-empty__desc">{{ description }}</p>
    <div v-if="$slots.action" class="ue-empty__action">
      <slot name="action" />
    </div>
  </div>
</template>

<script setup>
defineProps({
  icon: { type: String, default: '' },
  title: { type: String, required: true },
  description: { type: String, default: '' },
});
</script>

<style scoped>
.ue-empty {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  text-align: center;
  padding: var(--ue-space-12) var(--ue-space-6);
  background: var(--ue-bg-surface);
  border: 1px dashed var(--ue-border-default);
  border-radius: var(--ue-radius-xl);
}

.ue-empty__icon {
  font-size: 40px;
  margin-bottom: var(--ue-space-3);
}

.ue-empty__title {
  margin: 0 0 var(--ue-space-2);
  font-size: var(--ue-text-xl);
  font-weight: 700;
  color: var(--ue-text-primary);
}

.ue-empty__desc {
  margin: 0;
  max-width: 420px;
  font-size: var(--ue-text-sm);
  color: var(--ue-text-secondary);
}

.ue-empty__action {
  margin-top: var(--ue-space-5);
}
</style>
