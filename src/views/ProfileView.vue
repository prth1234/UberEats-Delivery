<template>
  <div class="profile-page">
    <AppNavbar :show-search="false" />
    <main class="ue-container profile-main">
      <h1>Account & Addresses</h1>

      <UeEmptyState
        v-if="!store.user"
        icon="👤"
        title="Sign in to manage your account"
      >
        <template #action>
          <UeButton variant="brand" pill to="/sign-in?redirect=/profile">Sign in</UeButton>
        </template>
      </UeEmptyState>

      <div v-else class="profile-grid">
        <UeCard padding="lg">
          <h2>Profile</h2>
          <div class="field-stack">
            <UeInput v-model="profileForm.name" label="Full name" />
            <UeInput :model-value="store.user.email" label="Email" disabled />
            <UeInput v-model="profileForm.phone" label="Phone" placeholder="+91 98765 43210" />
            <UeButton variant="brand" pill :loading="saving" @click="saveProfile">Save changes</UeButton>
          </div>
        </UeCard>

        <UeCard padding="lg">
          <h2>Saved addresses</h2>
          <div class="list">
            <div v-for="a in addresses" :key="a.id" class="row">
              <div>
                <strong>{{ a.label }}</strong>
                <div class="sub">{{ a.street }}, {{ a.area }}, {{ a.city }}</div>
              </div>
              <UeButton variant="ghost" size="sm" @click="deleteAddr(a.id)">Remove</UeButton>
            </div>
          </div>
          <div class="field-stack" style="margin-top: 16px;">
            <UeInput v-model="newAddr.label" label="Label" placeholder="Home / Work" />
            <UeInput v-model="newAddr.street" label="Street" placeholder="24, 14th Main Rd" />
            <UeInput v-model="newAddr.area" label="Area" placeholder="HSR Layout" />
            <UeInput v-model="newAddr.city" label="City" placeholder="Bengaluru" />
            <UeButton variant="secondary" pill @click="addAddr">Add address</UeButton>
          </div>
        </UeCard>
      </div>
    </main>
    <AppFooter />
  </div>
</template>

<script setup>
import { onMounted, reactive, ref } from 'vue';
import AppFooter from '@/components/app/AppFooter.vue';
import AppNavbar from '@/components/app/AppNavbar.vue';
import { UeButton, UeCard, UeEmptyState, UeInput } from '@/design-system';
import { api } from '@/services/api';
import { fetchAddresses, notify, store } from '@/stores/appState';

const saving = ref(false);
const addresses = ref([]);
const profileForm = reactive({ name: store.user?.name || '', phone: store.user?.phone || '' });
const newAddr = reactive({ label: 'Home', street: '', area: '', city: 'Bengaluru' });

async function saveProfile() {
  saving.value = true;
  try {
    store.user = await api.updateProfile({ name: profileForm.name, phone: profileForm.phone });
    notify('Profile updated');
  } catch (err) {
    notify(err.message, 'error');
  } finally {
    saving.value = false;
  }
}

async function loadAddresses() {
  if (!store.user) return;
  addresses.value = await api.getAddresses();
}

async function addAddr() {
  if (!newAddr.street.trim() || !newAddr.area.trim()) {
    notify('Street and area are required.', 'warning');
    return;
  }
  try {
    await api.createAddress({ ...newAddr, is_default: addresses.value.length === 0 });
    newAddr.street = '';
    newAddr.area = '';
    await loadAddresses();
    await fetchAddresses();
    notify('Address added');
  } catch (err) {
    notify(err.message, 'error');
  }
}

async function deleteAddr(id) {
  try {
    await api.deleteAddress(id);
    await loadAddresses();
    await fetchAddresses();
    notify('Address removed', 'info');
  } catch (err) {
    notify(err.message, 'error');
  }
}

onMounted(loadAddresses);
</script>

<style scoped>
.profile-page { min-height: 100vh; display: flex; flex-direction: column; }
.profile-main { flex: 1; padding: 32px 24px 64px; }
.profile-main h1 { margin: 0 0 24px; font-size: var(--ue-text-3xl); }
.profile-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); gap: 20px; }
.profile-grid h2 { margin: 0 0 14px; font-size: var(--ue-text-xl); }
.field-stack { display: flex; flex-direction: column; gap: 12px; }
.list { display: flex; flex-direction: column; gap: 8px; }
.row { display: flex; justify-content: space-between; align-items: center; padding: 10px 12px; border-radius: var(--ue-radius-sm); background: var(--ue-bg-elevated); border: 1px solid var(--ue-border-subtle); }
.sub { font-size: var(--ue-text-xs); color: var(--ue-text-secondary); }
</style>
