<template>
  <UeModal v-model="store.locationModalOpen" title="Delivery address" size="sm">
    <div class="loc-modal">
      <UeInput
        v-model="query"
        placeholder="Enter a neighborhood or city..."
        clearable
        @enter="applyCustom"
      />
      <div class="loc-list">
        <p class="loc-heading">Popular areas</p>
        <button
          v-for="area in filteredAreas"
          :key="area"
          type="button"
          class="loc-item"
          :class="{ 'is-active': store.location === area }"
          @click="selectLocation(area)"
        >
          <span>📍 {{ area }}</span>
          <span v-if="store.location === area" class="loc-check">Selected</span>
        </button>
      </div>

      <div v-if="store.addresses.length" class="loc-list">
        <p class="loc-heading">Saved addresses</p>
        <button
          v-for="addr in store.addresses"
          :key="addr.id"
          type="button"
          class="loc-item"
          @click="selectLocation(`${addr.area}, ${addr.city}`)"
        >
          <div>
            <strong>{{ addr.label }}</strong>
            <div class="loc-sub">{{ addr.street }}, {{ addr.area }}</div>
          </div>
        </button>
      </div>
    </div>
    <template #footer>
      <UeButton variant="ghost" @click="store.locationModalOpen = false">Close</UeButton>
      <UeButton variant="brand" pill :disabled="!query.trim()" @click="applyCustom">
        Use address
      </UeButton>
    </template>
  </UeModal>
</template>

<script setup>
import { computed, ref } from 'vue';
import { UeButton, UeInput, UeModal } from '@/design-system';
import { notify, setDeliveryLocation, store } from '@/stores/appState';

const query = ref('');
const popularAreas = [
  'HSR Layout, Bengaluru',
  'Indiranagar, Bengaluru',
  'Koramangala, Bengaluru',
  'MG Road, Bengaluru',
  'Bellandur, Bengaluru',
  'Ashok Nagar, Bengaluru',
];

const filteredAreas = computed(() => {
  const q = query.value.toLowerCase().trim();
  if (!q) return popularAreas;
  return popularAreas.filter((a) => a.toLowerCase().includes(q));
});

function selectLocation(label) {
  setDeliveryLocation(label);
  store.locationModalOpen = false;
  query.value = '';
  notify(`Delivery area set to ${label}`, 'info');
}

function applyCustom() {
  if (!query.value.trim()) return;
  selectLocation(query.value.trim());
}
</script>

<style scoped>
.loc-modal {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.loc-heading {
  margin: 0 0 8px;
  font-size: var(--ue-text-xs);
  font-weight: 600;
  color: var(--ue-text-tertiary);
  text-transform: uppercase;
  letter-spacing: 0.05em;
}

.loc-list {
  display: flex;
  flex-direction: column;
  gap: 6px;
}

.loc-item {
  width: 100%;
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 11px 12px;
  border-radius: var(--ue-radius-md);
  border: 1px solid var(--ue-border-subtle);
  background: var(--ue-bg-surface);
  color: var(--ue-text-primary);
  font-size: var(--ue-text-sm);
  text-align: left;
  cursor: pointer;
}

.loc-item:hover,
.loc-item.is-active {
  border-color: var(--ue-brand);
  background: var(--ue-brand-soft);
}

.loc-check {
  font-size: var(--ue-text-xs);
  font-weight: 700;
  color: var(--ue-brand-text);
}

.loc-sub {
  font-size: var(--ue-text-xs);
  color: var(--ue-text-secondary);
}
</style>
