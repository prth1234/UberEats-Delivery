<template>
  <div class="ue-field" :class="{ 'has-error': !!error, 'is-disabled': disabled }">
    <label v-if="label" :for="inputId" class="ue-field__label">
      {{ label }}
      <span v-if="required" class="ue-field__req">*</span>
    </label>
    <div class="ue-field__control" :class="[`ue-field__control--${size}`, { 'is-pill': pill }]">
      <span v-if="$slots.prefix" class="ue-field__affix">
        <slot name="prefix" />
      </span>
      <input
        :id="inputId"
        :type="computedType"
        :value="modelValue"
        :placeholder="placeholder"
        :disabled="disabled"
        :autocomplete="autocomplete"
        :required="required"
        class="ue-field__input"
        @input="$emit('update:modelValue', $event.target.value)"
        @keydown.enter="$emit('enter', $event)"
        @focus="$emit('focus', $event)"
        @blur="$emit('blur', $event)"
      />
      <button
        v-if="clearable && modelValue"
        type="button"
        class="ue-field__action"
        aria-label="Clear input"
        @click="$emit('update:modelValue', ''); $emit('clear')"
      >
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
          <path d="M18 6 6 18M6 6l12 12" stroke-linecap="round" />
        </svg>
      </button>
      <button
        v-if="type === 'password'"
        type="button"
        class="ue-field__action"
        :aria-label="showPassword ? 'Hide password' : 'Show password'"
        @click="showPassword = !showPassword"
      >
        <svg v-if="showPassword" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
          <path d="M17.94 17.94A10.07 10.07 0 0 1 12 20c-7 0-11-8-11-8a18.45 18.45 0 0 1 5.06-5.94M9.9 4.24A9.12 9.12 0 0 1 12 4c7 0 11 8 11 8a18.5 18.5 0 0 1-2.16 3.19m-6.72-1.07a3 3 0 1 1-4.24-4.24" />
          <line x1="1" y1="1" x2="23" y2="23" />
        </svg>
        <svg v-else width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
          <path d="M1 12s4-8 11-8 11 8 11 8-4 8-11 8-11-8-11-8z" />
          <circle cx="12" cy="12" r="3" />
        </svg>
      </button>
      <span v-if="$slots.suffix" class="ue-field__affix">
        <slot name="suffix" />
      </span>
    </div>
    <p v-if="error" class="ue-field__error">{{ error }}</p>
    <p v-else-if="hint" class="ue-field__hint">{{ hint }}</p>
  </div>
</template>

<script setup>
import { computed, ref } from 'vue';

const props = defineProps({
  modelValue: { type: [String, Number], default: '' },
  label: { type: String, default: '' },
  type: { type: String, default: 'text' },
  placeholder: { type: String, default: '' },
  hint: { type: String, default: '' },
  error: { type: String, default: '' },
  size: { type: String, default: 'md', validator: (v) => ['sm', 'md', 'lg'].includes(v) },
  pill: { type: Boolean, default: false },
  clearable: { type: Boolean, default: false },
  disabled: { type: Boolean, default: false },
  required: { type: Boolean, default: false },
  autocomplete: { type: String, default: 'off' },
  id: { type: String, default: '' },
});

defineEmits(['update:modelValue', 'enter', 'focus', 'blur', 'clear']);

const showPassword = ref(false);
const inputId = computed(() => props.id || `ue-input-${Math.random().toString(36).slice(2, 8)}`);
const computedType = computed(() => (props.type === 'password' && showPassword.value ? 'text' : props.type));
</script>

<style scoped>
.ue-field {
  display: flex;
  flex-direction: column;
  gap: 6px;
  width: 100%;
}

.ue-field__label {
  font-size: var(--ue-text-sm);
  font-weight: 500;
  color: var(--ue-text-primary);
}

.ue-field__req {
  color: var(--ue-red-500);
  margin-left: 2px;
}

.ue-field__control {
  display: flex;
  align-items: center;
  gap: 10px;
  background: var(--ue-bg-input);
  border: 1px solid var(--ue-border-default);
  border-radius: var(--ue-radius-sm);
  padding: 0 14px;
  transition: border-color var(--ue-duration-fast) var(--ue-ease), box-shadow var(--ue-duration-fast) var(--ue-ease), background-color var(--ue-duration-fast) var(--ue-ease);
}

.ue-field__control:focus-within {
  border-color: var(--ue-brand);
  box-shadow: 0 0 0 3px var(--ue-brand-soft);
  background: var(--ue-bg-elevated);
}

.ue-field.has-error .ue-field__control {
  border-color: var(--ue-red-500);
  box-shadow: 0 0 0 3px rgba(239, 68, 68, 0.14);
}

.ue-field__control--sm { height: 36px; padding: 0 10px; }
.ue-field__control--md { height: 44px; }
.ue-field__control--lg { height: 52px; padding: 0 16px; }
.ue-field__control.is-pill { border-radius: var(--ue-radius-pill); }

.ue-field__input {
  flex: 1;
  width: 100%;
  min-width: 0;
  background: transparent;
  border: none;
  outline: none;
  color: var(--ue-text-primary);
  font-size: var(--ue-text-sm);
}

.ue-field__control--lg .ue-field__input {
  font-size: var(--ue-text-base);
}

.ue-field__input::placeholder {
  color: var(--ue-text-tertiary);
}

.ue-field__affix {
  display: inline-flex;
  align-items: center;
  color: var(--ue-text-tertiary);
  flex-shrink: 0;
}

.ue-field__action {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  background: transparent;
  border: none;
  padding: 4px;
  color: var(--ue-text-tertiary);
  cursor: pointer;
  border-radius: 50%;
}

.ue-field__action:hover {
  color: var(--ue-text-primary);
  background: var(--ue-bg-hover);
}

.ue-field__error {
  margin: 0;
  font-size: var(--ue-text-xs);
  color: #f87171;
}

.ue-field__hint {
  margin: 0;
  font-size: var(--ue-text-xs);
  color: var(--ue-text-tertiary);
}

.ue-field.is-disabled {
  opacity: 0.55;
  pointer-events: none;
}
</style>
