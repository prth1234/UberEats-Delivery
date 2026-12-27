<template>
  <Teleport to="body">
    <div class="ue-toasts" aria-live="polite">
      <TransitionGroup name="ue-toast">
        <div
          v-for="t in toasts"
          :key="t.id"
          class="ue-toast"
          :class="[`ue-toast--${t.type}`]"
        >
          <span class="ue-toast__dot" />
          <span class="ue-toast__msg">{{ t.message }}</span>
          <button type="button" class="ue-toast__close" @click="$emit('dismiss', t.id)" aria-label="Dismiss">×</button>
        </div>
      </TransitionGroup>
    </div>
  </Teleport>
</template>

<script setup>
defineProps({
  toasts: { type: Array, default: () => [] },
});
defineEmits(['dismiss']);
</script>

<style scoped>
.ue-toasts {
  position: fixed;
  bottom: 24px;
  right: 24px;
  z-index: var(--ue-z-toast);
  display: flex;
  flex-direction: column;
  gap: 10px;
  pointer-events: none;
}

.ue-toast {
  pointer-events: auto;
  display: flex;
  align-items: center;
  gap: 10px;
  min-width: 260px;
  max-width: 400px;
  padding: 12px 16px;
  background: var(--ue-bg-elevated);
  border: 1px solid var(--ue-border-default);
  border-radius: var(--ue-radius-md);
  color: var(--ue-text-primary);
  box-shadow: var(--ue-shadow-lg);
  font-size: var(--ue-text-sm);
  font-weight: 500;
}

.ue-toast__dot {
  width: 8px;
  height: 8px;
  border-radius: 50%;
  flex-shrink: 0;
  background: var(--ue-brand);
}

.ue-toast--error .ue-toast__dot { background: var(--ue-red-500); }
.ue-toast--warning .ue-toast__dot { background: var(--ue-amber-500); }
.ue-toast--info .ue-toast__dot { background: var(--ue-blue-500); }

.ue-toast__msg { flex: 1; }

.ue-toast__close {
  border: none;
  background: transparent;
  color: var(--ue-text-tertiary);
  font-size: 18px;
  line-height: 1;
  cursor: pointer;
  padding: 0 2px;
}

.ue-toast__close:hover { color: var(--ue-text-primary); }

.ue-toast-enter-active,
.ue-toast-leave-active {
  transition: all var(--ue-duration-base) var(--ue-ease);
}
.ue-toast-enter-from,
.ue-toast-leave-to {
  opacity: 0;
  transform: translateY(14px) scale(0.96);
}
</style>
