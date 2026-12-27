<template>
  <UeDrawer v-model="store.cartDrawerOpen" :title="store.cart.restaurant_name || 'Your Cart'">
    <div v-if="!store.user" class="drawer-empty">
      <UeEmptyState
        icon="🛍️"
        title="Sign in to view your cart"
        description="Your cart syncs securely with your account across devices."
      >
        <template #action>
          <UeButton variant="brand" pill @click="goSignIn">Sign in</UeButton>
        </template>
      </UeEmptyState>
    </div>

    <div v-else-if="store.cart.items.length === 0" class="drawer-empty">
      <UeEmptyState
        icon="🍽️"
        title="Your cart is empty"
        description="Add items from a restaurant menu to start your order."
      >
        <template #action>
          <UeButton variant="secondary" pill @click="store.cartDrawerOpen = false">
            Browse restaurants
          </UeButton>
        </template>
      </UeEmptyState>
    </div>

    <div v-else class="cart-list">
      <div class="cart-meta">
        <span>{{ store.cart.item_count }} item{{ store.cart.item_count === 1 ? '' : 's' }}</span>
        <button type="button" class="clear-link" @click="handleClear">Clear cart</button>
      </div>

      <div v-for="item in store.cart.items" :key="item.id" class="cart-row">
        <img :src="item.image" :alt="item.name" class="cart-row__img" />
        <div class="cart-row__info">
          <div class="cart-row__name">{{ item.name }}</div>
          <div v-if="item.selected_options?.length" class="cart-row__opts">
            {{ item.selected_options.map((o) => o.option_name).join(', ') }}
          </div>
          <div v-if="item.special_instructions" class="cart-row__note">
            “{{ item.special_instructions }}”
          </div>
          <div class="cart-row__bottom">
            <span class="cart-row__price">${{ item.line_total.toFixed(2) }}</span>
            <UeQuantityStepper
              size="sm"
              :model-value="item.quantity"
              :min="0"
              @change="(q) => onQtyChange(item.id, q)"
            />
          </div>
        </div>
      </div>

      <div class="cart-totals">
        <div class="cart-totals__row">
          <span>Subtotal</span>
          <span>${{ store.cart.subtotal.toFixed(2) }}</span>
        </div>
        <div class="cart-totals__row">
          <span>Delivery fee</span>
          <span>{{ store.cart.delivery_fee === 0 ? 'Free' : `$${store.cart.delivery_fee.toFixed(2)}` }}</span>
        </div>
        <div class="cart-totals__row">
          <span>Taxes & service fee</span>
          <span>${{ (store.cart.tax + store.cart.service_fee).toFixed(2) }}</span>
        </div>
        <div class="cart-totals__row is-total">
          <span>Estimated total</span>
          <span>${{ store.cart.total.toFixed(2) }}</span>
        </div>
      </div>
    </div>

    <template v-if="store.user && store.cart.items.length > 0" #footer>
      <UeButton variant="brand" size="lg" pill block @click="goCheckout">
        Go to checkout • ${{ store.cart.total.toFixed(2) }}
      </UeButton>
    </template>
  </UeDrawer>
</template>

<script setup>
import { useRouter } from 'vue-router';
import { UeButton, UeDrawer, UeEmptyState, UeQuantityStepper } from '@/design-system';
import { api } from '@/services/api';
import { notify, store, updateCartQty } from '@/stores/appState';

const router = useRouter();

function goSignIn() {
  store.cartDrawerOpen = false;
  router.push('/sign-in');
}

function goCheckout() {
  store.cartDrawerOpen = false;
  router.push('/checkout');
}

async function onQtyChange(id, qty) {
  try {
    await updateCartQty(id, qty);
  } catch (err) {
    notify(err.message, 'error');
  }
}

async function handleClear() {
  try {
    store.cart = await api.clearCart();
    notify('Cart cleared', 'info');
  } catch (err) {
    notify(err.message, 'error');
  }
}
</script>

<style scoped>
.cart-meta {
  display: flex;
  align-items: center;
  justify-content: space-between;
  font-size: var(--ue-text-xs);
  color: var(--ue-text-secondary);
  margin-bottom: 14px;
}

.clear-link {
  background: transparent;
  border: none;
  color: #f87171;
  font-size: var(--ue-text-xs);
  font-weight: 600;
  cursor: pointer;
}

.cart-list {
  display: flex;
  flex-direction: column;
}

.cart-row {
  display: flex;
  gap: 12px;
  padding: 14px 0;
  border-bottom: 1px solid var(--ue-border-subtle);
}

.cart-row__img {
  width: 68px;
  height: 68px;
  border-radius: var(--ue-radius-md);
  object-fit: cover;
  flex-shrink: 0;
  background: var(--ue-bg-subtle);
}

.cart-row__info {
  flex: 1;
  min-width: 0;
}

.cart-row__name {
  font-weight: 600;
  font-size: var(--ue-text-sm);
}

.cart-row__opts,
.cart-row__note {
  font-size: var(--ue-text-xs);
  color: var(--ue-text-secondary);
  margin-top: 2px;
}

.cart-row__bottom {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-top: 10px;
}

.cart-row__price {
  font-weight: 600;
  font-size: var(--ue-text-sm);
}

.cart-totals {
  margin-top: 18px;
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.cart-totals__row {
  display: flex;
  justify-content: space-between;
  font-size: var(--ue-text-sm);
  color: var(--ue-text-secondary);
}

.cart-totals__row.is-total {
  margin-top: 6px;
  padding-top: 10px;
  border-top: 1px solid var(--ue-border-default);
  font-size: var(--ue-text-base);
  font-weight: 700;
  color: var(--ue-text-primary);
}
</style>
