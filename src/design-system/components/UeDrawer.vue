<template>
  <Teleport to="body">
    <Transition name="ue-drawer">
      <div
        v-if="modelValue"
        class="ue-drawer__backdrop"
        role="dialog"
        aria-modal="true"
        @click.self="close"
      >
        <aside class="ue-drawer__panel" :class="[`ue-drawer__panel--${side}`]">
          <header class="ue-drawer__header">
            <slot name="header">
              <h3 class="ue-drawer__title">{{ title }}</h3>
            </slot>
            <button type="button" class="ue-drawer__close ue-focus-ring" aria-label="Close drawer" @click="close">
              <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2">
                <path d="M18 6 6 18M6 6l12 12" stroke-linecap="round" />
              </svg>
            </button>
          </header>
          <div class="ue-drawer__body">
            <slot />
          </div>
          <footer v-if="$slots.footer" class="ue-drawer__footer">
            <slot name="footer" />
          </footer>
        </aside>
      </div>
    </Transition>
  </Teleport>
</template>

<script setup>
import { onBeforeUnmount, watch } from 'vue';

const props = defineProps({
  modelValue: { type: Boolean, default: false },
  title: { type: String, default: '' },
  side: { type: String, default: 'right', validator: (v) => ['left', 'right'].includes(v) },
});

const emit = defineEmits(['update:modelValue']);

function close() {
  emit('update:modelValue', false);
}

function onKeydown(e) {
  if (e.key === 'Escape' && props.modelValue) close();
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
.ue-drawer__backdrop {
  position: fixed;
  inset: 0;
  z-index: var(--ue-z-drawer);
  display: flex;
  background: rgba(0, 0, 0, 0.62);
  backdrop-filter: blur(4px);
}

.ue-drawer__panel {
  width: 100%;
  max-width: 440px;
  height: 100%;
  display: flex;
  flex-direction: column;
  background: var(--ue-bg-elevated);
  border-left: 1px solid var(--ue-border-default);
  box-shadow: var(--ue-shadow-lg);
}

.ue-drawer__panel--right {
  margin-left: auto;
}

.ue-drawer__panel--left {
  border-left: none;
  border-right: 1px solid var(--ue-border-default);
}

.ue-drawer__header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: var(--ue-space-5) var(--ue-space-6);
  border-bottom: 1px solid var(--ue-border-subtle);
}

.ue-drawer__title {
  margin: 0;
  font-size: var(--ue-text-xl);
  font-weight: 700;
}

.ue-drawer__close {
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

.ue-drawer__close:hover {
  background: var(--ue-bg-hover);
}

.ue-drawer__body {
  flex: 1;
  overflow-y: auto;
  padding: var(--ue-space-5) var(--ue-space-6);
}

.ue-drawer__footer {
  padding: var(--ue-space-5) var(--ue-space-6);
  border-top: 1px solid var(--ue-border-subtle);
  background: var(--ue-bg-surface);
}

.ue-drawer-enter-active,
.ue-drawer-leave-active {
  transition: opacity var(--ue-duration-base) var(--ue-ease);
}
.ue-drawer-enter-active .ue-drawer__panel,
.ue-drawer-leave-active .ue-drawer__panel {
  transition: transform var(--ue-duration-slow) var(--ue-ease);
}
.ue-drawer-enter-from,
.ue-drawer-leave-to {
  opacity: 0;
}
.ue-drawer-enter-from .ue-drawer__panel--right,
.ue-drawer-leave-to .ue-drawer__panel--right {
  transform: translateX(100%);
}
.ue-drawer-enter-from .ue-drawer__panel--left,
.ue-drawer-leave-to .ue-drawer__panel--left {
  transform: translateX(-100%);
}
</style>
