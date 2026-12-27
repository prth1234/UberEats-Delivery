<template>
  <Teleport to="body">
    <Transition name="ue-modal">
      <div
        v-if="modelValue"
        class="ue-modal__backdrop"
        role="dialog"
        aria-modal="true"
        @click.self="close"
      >
        <div class="ue-modal__panel" :class="[`ue-modal__panel--${size}`]">
          <header v-if="title || $slots.header" class="ue-modal__header">
            <slot name="header">
              <h3 class="ue-modal__title">{{ title }}</h3>
            </slot>
            <button type="button" class="ue-modal__close ue-focus-ring" aria-label="Close" @click="close">
              <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2">
                <path d="M18 6 6 18M6 6l12 12" stroke-linecap="round" />
              </svg>
            </button>
          </header>
          <div class="ue-modal__body">
            <slot />
          </div>
          <footer v-if="$slots.footer" class="ue-modal__footer">
            <slot name="footer" />
          </footer>
        </div>
      </div>
    </Transition>
  </Teleport>
</template>

<script setup>
import { onBeforeUnmount, watch } from 'vue';

const props = defineProps({
  modelValue: { type: Boolean, default: false },
  title: { type: String, default: '' },
  size: { type: String, default: 'md', validator: (v) => ['sm', 'md', 'lg'].includes(v) },
  closeOnBackdrop: { type: Boolean, default: true },
});

const emit = defineEmits(['update:modelValue', 'close']);

function close() {
  if (!props.closeOnBackdrop && props.modelValue) return;
  emit('update:modelValue', false);
  emit('close');
}

function onKeydown(e) {
  if (e.key === 'Escape' && props.modelValue) {
    emit('update:modelValue', false);
    emit('close');
  }
}

watch(
  () => props.modelValue,
  (open) => {
    if (open) {
      window.addEventListener('keydown', onKeydown);
      document.body.style.overflow = 'hidden';
    } else {
      window.removeEventListener('keydown', onKeydown);
      document.body.style.overflow = '';
    }
  },
);

onBeforeUnmount(() => {
  window.removeEventListener('keydown', onKeydown);
  document.body.style.overflow = '';
});
</script>

<style scoped>
.ue-modal__backdrop {
  position: fixed;
  inset: 0;
  z-index: var(--ue-z-modal);
  display: flex;
  align-items: center;
  justify-content: center;
  padding: var(--ue-space-4);
  background: rgba(0, 0, 0, 0.68);
  backdrop-filter: blur(6px);
}

.ue-modal__panel {
  width: 100%;
  max-height: 90vh;
  display: flex;
  flex-direction: column;
  background: var(--ue-bg-elevated);
  border: 1px solid var(--ue-border-default);
  border-radius: var(--ue-radius-xl);
  box-shadow: var(--ue-shadow-lg);
  overflow: hidden;
}

.ue-modal__panel--sm { max-width: 420px; }
.ue-modal__panel--md { max-width: 560px; }
.ue-modal__panel--lg { max-width: 720px; }

.ue-modal__header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  padding: var(--ue-space-5) var(--ue-space-6);
  border-bottom: 1px solid var(--ue-border-subtle);
}

.ue-modal__title {
  margin: 0;
  font-size: var(--ue-text-lg);
  font-weight: 700;
}

.ue-modal__close {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 34px;
  height: 34px;
  border-radius: 50%;
  border: none;
  background: var(--ue-bg-subtle);
  color: var(--ue-text-primary);
  cursor: pointer;
}

.ue-modal__close:hover {
  background: var(--ue-bg-hover);
}

.ue-modal__body {
  padding: var(--ue-space-5) var(--ue-space-6);
  overflow-y: auto;
}

.ue-modal__footer {
  display: flex;
  align-items: center;
  justify-content: flex-end;
  gap: 10px;
  padding: var(--ue-space-4) var(--ue-space-6);
  border-top: 1px solid var(--ue-border-subtle);
  background: var(--ue-bg-surface);
}

.ue-modal-enter-active,
.ue-modal-leave-active {
  transition: opacity var(--ue-duration-base) var(--ue-ease);
}
.ue-modal-enter-active .ue-modal__panel,
.ue-modal-leave-active .ue-modal__panel {
  transition: transform var(--ue-duration-base) var(--ue-ease);
}
.ue-modal-enter-from,
.ue-modal-leave-to {
  opacity: 0;
}
.ue-modal-enter-from .ue-modal__panel,
.ue-modal-leave-to .ue-modal__panel {
  transform: scale(0.95) translateY(10px);
}
</style>
