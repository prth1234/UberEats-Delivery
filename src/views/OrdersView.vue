<template>
  <div class="orders-page">
    <AppNavbar :show-search="false" />

    <main class="ue-container orders-main">
      <h1>Orders & Live Tracking</h1>

      <UeEmptyState
        v-if="!store.user"
        icon="📦"
        title="Sign in to view your orders"
        description="Track live deliveries and reorder your favorites in one click."
      >
        <template #action>
          <UeButton variant="brand" pill to="/sign-in?redirect=/orders">Sign in</UeButton>
        </template>
      </UeEmptyState>

      <div v-else-if="loading" class="stack">
        <UeSkeleton v-for="n in 3" :key="n" height="140px" radius="16px" />
      </div>

      <UeEmptyState
        v-else-if="orders.length === 0"
        icon="🍔"
        title="No orders yet"
        description="When you place an order, you can track it live right here."
      >
        <template #action>
          <UeButton variant="brand" pill to="/main">Explore restaurants</UeButton>
        </template>
      </UeEmptyState>

      <div v-else class="stack">
        <UeCard v-for="order in orders" :key="order.id" padding="lg" elevated>
          <div class="order-top">
            <div class="order-brand">
              <img :src="order.restaurant_image" :alt="order.restaurant_name" class="order-img" />
              <div>
                <h3>{{ order.restaurant_name }}</h3>
                <div class="order-meta">
                  {{ order.order_number }} • {{ formatDate(order.created_at) }} • {{ order.payment_summary }}
                </div>
              </div>
            </div>
            <UeBadge :variant="statusVariant(order.status)" tone="solid" size="md">
              {{ statusLabel(order.status) }}
            </UeBadge>
          </div>

          <!-- Live tracking timeline for active orders -->
          <div v-if="order.status !== 'delivered'" class="tracker">
            <div class="tracker__eta">
              <strong>Estimated arrival: {{ order.eta_minutes }} mins</strong>
              <span>Courier: {{ order.courier_name }}</span>
            </div>
            <div class="tracker__steps">
              <div
                v-for="(step, idx) in steps"
                :key="step.key"
                class="tstep"
                :class="{ 'is-done': stepIndex(order.status) >= idx }"
              >
                <div class="tstep__dot" />
                <span>{{ step.label }}</span>
              </div>
            </div>
          </div>

          <div class="order-items">
            <div v-for="item in order.items" :key="item.id" class="oi">
              <span>{{ item.quantity }}× {{ item.name }}</span>
              <span>${{ (item.unit_price * item.quantity).toFixed(2) }}</span>
            </div>
          </div>

          <div class="order-foot">
            <div class="order-total">Total: <strong>${{ order.total.toFixed(2) }}</strong></div>
            <UeButton variant="secondary" size="sm" pill @click="handleReorder(order.id)">
              Reorder
            </UeButton>
          </div>
        </UeCard>
      </div>
    </main>
    <AppFooter />
  </div>
</template>

<script setup>
import { onBeforeUnmount, onMounted, ref } from 'vue';
import AppFooter from '@/components/app/AppFooter.vue';
import AppNavbar from '@/components/app/AppNavbar.vue';
import { UeBadge, UeButton, UeCard, UeEmptyState, UeSkeleton } from '@/design-system';
import { api } from '@/services/api';
import { notify, store } from '@/stores/appState';

const orders = ref([]);
const loading = ref(true);
let pollTimer = null;

const steps = [
  { key: 'confirmed', label: 'Confirmed' },
  { key: 'preparing', label: 'Preparing' },
  { key: 'out_for_delivery', label: 'On the way' },
  { key: 'delivered', label: 'Delivered' },
];

function stepIndex(status) {
  return steps.findIndex((s) => s.key === status);
}

function statusLabel(status) {
  return steps.find((s) => s.key === status)?.label || status;
}

function statusVariant(status) {
  if (status === 'delivered') return 'success';
  if (status === 'out_for_delivery') return 'info';
  if (status === 'preparing') return 'warning';
  return 'brand';
}

async function fetchOrders(silent = false) {
  if (!store.user) {
    loading.value = false;
    return;
  }
  if (!silent) loading.value = true;
  try {
    orders.value = await api.getOrders();
  } catch (err) {
    if (!silent) notify(err.message, 'error');
  } finally {
    loading.value = false;
  }
}

async function handleReorder(orderId) {
  try {
    store.cart = await api.reorder(orderId);
    store.cartDrawerOpen = true;
    notify('Order items added to your cart!');
  } catch (err) {
    notify(err.message, 'error');
  }
}

function formatDate(iso) {
  return new Date(iso).toLocaleString(undefined, {
    month: 'short',
    day: 'numeric',
    hour: '2-digit',
    minute: '2-digit',
  });
}

onMounted(() => {
  fetchOrders();
  pollTimer = setInterval(() => {
    const hasActive = orders.value.some((o) => o.status !== 'delivered' && o.status !== 'cancelled');
    if (hasActive) fetchOrders(true);
  }, 4000);
});

onBeforeUnmount(() => clearInterval(pollTimer));
</script>

<style scoped>
.orders-page { min-height: 100vh; display: flex; flex-direction: column; }
.orders-main { flex: 1; padding: 32px 24px 64px; }
.orders-main h1 { margin: 0 0 24px; font-size: var(--ue-text-3xl); }
.stack { display: flex; flex-direction: column; gap: 18px; }
.order-top { display: flex; justify-content: space-between; align-items: flex-start; gap: 12px; flex-wrap: wrap; }
.order-brand { display: flex; align-items: center; gap: 14px; }
.order-img { width: 58px; height: 58px; border-radius: var(--ue-radius-md); object-fit: cover; }
.order-brand h3 { margin: 0; font-size: var(--ue-text-lg); }
.order-meta { font-size: var(--ue-text-xs); color: var(--ue-text-secondary); margin-top: 2px; }

.tracker {
  margin-top: 16px;
  padding: 16px;
  border-radius: var(--ue-radius-md);
  background: var(--ue-bg-elevated);
  border: 1px solid var(--ue-border-subtle);
}
.tracker__eta { display: flex; justify-content: space-between; font-size: var(--ue-text-sm); margin-bottom: 14px; flex-wrap: wrap; gap: 6px; }
.tracker__steps { display: grid; grid-template-columns: repeat(4, 1fr); gap: 8px; }
.tstep { display: flex; flex-direction: column; align-items: center; gap: 6px; font-size: var(--ue-text-xs); color: var(--ue-text-tertiary); }
.tstep__dot { width: 100%; height: 6px; border-radius: 999px; background: var(--ue-bg-subtle); transition: background-color 0.3s ease; }
.tstep.is-done { color: var(--ue-brand-text); font-weight: 600; }
.tstep.is-done .tstep__dot { background: var(--ue-brand); }

.order-items { margin: 16px 0; padding: 12px 0; border-top: 1px solid var(--ue-border-subtle); border-bottom: 1px solid var(--ue-border-subtle); display: flex; flex-direction: column; gap: 6px; font-size: var(--ue-text-sm); }
.oi { display: flex; justify-content: space-between; color: var(--ue-text-secondary); }
.order-foot { display: flex; justify-content: space-between; align-items: center; }
.order-total { font-size: var(--ue-text-base); }
</style>
