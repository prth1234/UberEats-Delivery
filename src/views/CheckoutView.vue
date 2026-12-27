<template>
  <div class="checkout-page">
    <AppNavbar :show-search="false" />

    <main class="ue-container checkout-main">
      <h1>Checkout</h1>

      <UeEmptyState
        v-if="!store.user"
        icon="🔒"
        title="Sign in to checkout"
        description="Log in to place your order and track delivery in real time."
      >
        <template #action>
          <UeButton variant="brand" pill to="/sign-in?redirect=/checkout">Sign in</UeButton>
        </template>
      </UeEmptyState>

      <UeEmptyState
        v-else-if="store.cart.items.length === 0"
        icon="🛒"
        title="Your cart is empty"
        description="Add delicious items from any restaurant before checking out."
      >
        <template #action>
          <UeButton variant="brand" pill to="/main">Browse restaurants</UeButton>
        </template>
      </UeEmptyState>

      <div v-else class="checkout-grid">
        <div class="checkout-left">
          <UeCard padding="lg">
            <h2>Fulfillment</h2>
            <UeSegmentedControl
              v-model="fulfillment"
              :options="[
                { label: 'Delivery', value: 'delivery' },
                { label: 'Pickup', value: 'pickup' },
              ]"
            />

            <div v-if="fulfillment === 'delivery'" class="field-stack">
              <UeInput v-model="deliveryAddress" label="Delivery address" placeholder="Street, area, city" required />
              <UeInput v-model="instructions" label="Delivery instructions" placeholder="Leave at door, gate code, call on arrival..." />
            </div>
            <p v-else class="muted">Pick up directly from <strong>{{ store.cart.restaurant_name }}</strong>. Delivery fee waived!</p>
          </UeCard>

          <UeCard padding="lg">
            <div class="card-head">
              <h2>Payment method</h2>
              <UeButton variant="ghost" size="sm" @click="addCardOpen = true">+ Add card</UeButton>
            </div>
            <div class="pay-list">
              <button
                v-for="pm in paymentMethods"
                :key="pm.id"
                type="button"
                class="pay-row"
                :class="{ 'is-selected': selectedPmId === pm.id }"
                @click="selectedPmId = pm.id"
              >
                <span>💳 {{ pm.brand }} •••• {{ pm.last4 }}</span>
                <span class="muted">{{ pm.exp_month }}/{{ pm.exp_year }}</span>
              </button>
              <button
                v-if="paymentMethods.length === 0"
                type="button"
                class="pay-row is-selected"
              >
                <span>💳 Visa •••• 4242 (Simulated)</span>
                <span class="muted">Default</span>
              </button>
            </div>
          </UeCard>

          <UeCard padding="lg">
            <h2>Tip your courier</h2>
            <div class="tip-row">
              <UeChip v-for="t in tipOptions" :key="t" :active="tip === t" @click="tip = t">
                {{ t === 0 ? 'No tip' : `$${t.toFixed(2)}` }}
              </UeChip>
            </div>
          </UeCard>
        </div>

        <aside class="checkout-right">
          <UeCard padding="lg" elevated>
            <h2>Order summary</h2>
            <p class="rest-label">{{ store.cart.restaurant_name }}</p>

            <div class="summary-items">
              <div v-for="item in store.cart.items" :key="item.id" class="sum-item">
                <span>{{ item.quantity }}× {{ item.name }}</span>
                <span>${{ item.line_total.toFixed(2) }}</span>
              </div>
            </div>

            <div class="promo-row">
              <UeInput v-model="promoInput" placeholder="Promo code (e.g. WELCOME20)" size="sm" />
              <UeButton variant="secondary" size="sm" :loading="validatingPromo" @click="applyPromo">Apply</UeButton>
            </div>
            <p v-if="promoMsg" class="promo-msg" :class="{ 'is-ok': appliedPromo }">
              {{ promoMsg }}
            </p>

            <div class="totals">
              <div><span>Subtotal</span><span>${{ store.cart.subtotal.toFixed(2) }}</span></div>
              <div><span>Delivery fee</span><span>{{ effectiveDeliveryFee === 0 ? 'Free' : `$${effectiveDeliveryFee.toFixed(2)}` }}</span></div>
              <div><span>Service fee</span><span>${{ store.cart.service_fee.toFixed(2) }}</span></div>
              <div><span>Tax</span><span>${{ store.cart.tax.toFixed(2) }}</span></div>
              <div><span>Tip</span><span>${{ tip.toFixed(2) }}</span></div>
              <div v-if="discount > 0" class="is-discount"><span>Promo ({{ appliedPromo }})</span><span>-${{ discount.toFixed(2) }}</span></div>
              <div class="is-total"><span>Total</span><span>${{ grandTotal.toFixed(2) }}</span></div>
            </div>

            <UeButton variant="brand" size="lg" pill block :loading="placing" @click="placeOrder">
              Place Order • ${{ grandTotal.toFixed(2) }}
            </UeButton>
            <p class="sim-note">Simulated checkout — no real card will be charged.</p>
          </UeCard>
        </aside>
      </div>
    </main>

    <UeModal v-model="addCardOpen" title="Add payment card (simulated)" size="sm">
      <div class="field-stack">
        <UeInput v-model="newCard.brand" label="Card brand" placeholder="Visa / Mastercard" />
        <UeInput v-model="newCard.last4" label="Last 4 digits" placeholder="1234" />
        <UeInput v-model="newCard.holder_name" label="Name on card" placeholder="Parth Singh" />
      </div>
      <template #footer>
        <UeButton variant="ghost" @click="addCardOpen = false">Cancel</UeButton>
        <UeButton variant="brand" pill @click="saveCard">Save card</UeButton>
      </template>
    </UeModal>
  </div>
</template>

<script setup>
import { computed, onMounted, reactive, ref } from 'vue';
import { useRouter } from 'vue-router';
import AppNavbar from '@/components/app/AppNavbar.vue';
import {
  UeButton,
  UeCard,
  UeChip,
  UeEmptyState,
  UeInput,
  UeModal,
  UeSegmentedControl,
} from '@/design-system';
import { api } from '@/services/api';
import { fetchCart, notify, store } from '@/stores/appState';

const router = useRouter();
const fulfillment = ref('delivery');
const deliveryAddress = ref(store.location);
const instructions = ref('');
const paymentMethods = ref([]);
const selectedPmId = ref(null);

const tipOptions = [0, 2, 4, 6];
const tip = ref(4);

const promoInput = ref('');
const appliedPromo = ref('');
const discount = ref(0);
const promoMsg = ref('');
const validatingPromo = ref(false);
const placing = ref(false);

const addCardOpen = ref(false);
const newCard = reactive({ brand: 'Visa', last4: '4242', holder_name: '' });

const effectiveDeliveryFee = computed(() => (fulfillment.value === 'pickup' ? 0 : store.cart.delivery_fee));

const grandTotal = computed(() =>
  Math.max(
    0,
    store.cart.subtotal +
      effectiveDeliveryFee.value +
      store.cart.service_fee +
      store.cart.tax +
      tip.value -
      discount.value,
  ),
);

async function loadExtras() {
  if (!store.user) return;
  try {
    const pms = await api.getPaymentMethods();
    paymentMethods.value = pms;
    selectedPmId.value = pms.find((p) => p.is_default)?.id || pms[0]?.id || null;
  } catch {
    // ignore
  }
}

async function applyPromo() {
  if (!promoInput.value.trim()) return;
  validatingPromo.value = true;
  try {
    const res = await api.validatePromo({
      code: promoInput.value.trim(),
      subtotal: store.cart.subtotal,
      delivery_fee: effectiveDeliveryFee.value,
    });
    promoMsg.value = res.message;
    if (res.valid) {
      appliedPromo.value = res.code;
      discount.value = res.discount;
    } else {
      appliedPromo.value = '';
      discount.value = 0;
    }
  } catch (err) {
    promoMsg.value = err.message;
  } finally {
    validatingPromo.value = false;
  }
}

async function saveCard() {
  if (newCard.last4.trim().length !== 4) {
    notify('Please enter 4 digits.', 'warning');
    return;
  }
  try {
    const saved = await api.createPaymentMethod({
      brand: newCard.brand || 'Visa',
      last4: newCard.last4.trim(),
      holder_name: newCard.holder_name || store.user.name,
      is_default: true,
    });
    paymentMethods.value.unshift(saved);
    selectedPmId.value = saved.id;
    addCardOpen.value = false;
    notify('Payment card saved');
  } catch (err) {
    notify(err.message, 'error');
  }
}

async function placeOrder() {
  if (fulfillment.value === 'delivery' && !deliveryAddress.value.trim()) {
    notify('Please enter a delivery address.', 'warning');
    return;
  }
  placing.value = true;
  try {
    await api.createOrder({
      fulfillment_type: fulfillment.value,
      delivery_address: fulfillment.value === 'delivery' ? deliveryAddress.value.trim() : 'Pickup at store',
      delivery_instructions: instructions.value.trim(),
      payment_method_id: selectedPmId.value,
      tip: tip.value,
      promo_code: appliedPromo.value || undefined,
    });
    await fetchCart();
    notify('Order placed! Tracking live updates now.');
    router.push('/orders');
  } catch (err) {
    notify(err.message || 'Could not place order', 'error');
  } finally {
    placing.value = false;
  }
}

onMounted(loadExtras);
</script>

<style scoped>
.checkout-page { min-height: 100vh; }
.checkout-main { padding: 32px 24px 64px; }
.checkout-main h1 { margin: 0 0 24px; font-size: var(--ue-text-3xl); }
.checkout-grid { display: grid; grid-template-columns: 1.4fr 1fr; gap: 24px; align-items: start; }
.checkout-left { display: flex; flex-direction: column; gap: 18px; }
.checkout-left h2, .checkout-right h2 { margin: 0 0 14px; font-size: var(--ue-text-xl); }
.field-stack { display: flex; flex-direction: column; gap: 12px; margin-top: 16px; }
.card-head { display: flex; justify-content: space-between; align-items: center; margin-bottom: 10px; }
.card-head h2 { margin: 0; }
.pay-list { display: flex; flex-direction: column; gap: 8px; }
.pay-row {
  display: flex;
  justify-content: space-between;
  padding: 12px 14px;
  border-radius: var(--ue-radius-md);
  border: 1px solid var(--ue-border-subtle);
  background: var(--ue-bg-elevated);
  color: var(--ue-text-primary);
  cursor: pointer;
}
.pay-row.is-selected { border-color: var(--ue-brand); background: var(--ue-brand-soft); }
.tip-row { display: flex; flex-wrap: wrap; gap: 8px; }
.rest-label { margin: -6px 0 14px; font-size: var(--ue-text-sm); color: var(--ue-text-secondary); }
.summary-items { display: flex; flex-direction: column; gap: 8px; padding-bottom: 14px; border-bottom: 1px solid var(--ue-border-subtle); }
.sum-item { display: flex; justify-content: space-between; font-size: var(--ue-text-sm); }
.promo-row { display: flex; gap: 8px; margin-top: 14px; }
.promo-msg { margin: 6px 0 0; font-size: var(--ue-text-xs); color: #f87171; }
.promo-msg.is-ok { color: var(--ue-brand-text); }
.totals { display: flex; flex-direction: column; gap: 8px; margin: 16px 0 20px; font-size: var(--ue-text-sm); color: var(--ue-text-secondary); }
.totals > div { display: flex; justify-content: space-between; }
.totals .is-discount { color: var(--ue-brand-text); font-weight: 600; }
.totals .is-total { padding-top: 10px; border-top: 1px solid var(--ue-border-default); font-size: var(--ue-text-lg); font-weight: 700; color: var(--ue-text-primary); }
.muted { color: var(--ue-text-secondary); font-size: var(--ue-text-sm); }
.sim-note { margin: 10px 0 0; text-align: center; font-size: var(--ue-text-xs); color: var(--ue-text-tertiary); }

@media (max-width: 860px) {
  .checkout-grid { grid-template-columns: 1fr; }
}
</style>
