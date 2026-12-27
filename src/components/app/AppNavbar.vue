<template>
  <header class="app-nav">
    <div class="ue-container app-nav__inner">
      <div class="app-nav__left">
        <router-link to="/main" class="brand" aria-label="Uber Eats Home">
          <span class="brand__uber">Uber</span>
          <span class="brand__eats">Eats</span>
        </router-link>

        <button
          type="button"
          class="loc-pill ue-focus-ring"
          @click="store.locationModalOpen = true"
        >
          <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2">
            <path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z" />
            <circle cx="12" cy="10" r="3" />
          </svg>
          <span class="loc-pill__text">{{ store.location }}</span>
          <span class="loc-pill__dot">·</span>
          <span class="loc-pill__now">Now</span>
          <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2">
            <path d="m6 9 6 6 6-6" stroke-linecap="round" stroke-linejoin="round" />
          </svg>
        </button>
      </div>

      <div v-if="showSearch" class="app-nav__search">
        <UeInput
          :model-value="searchQuery"
          pill
          clearable
          size="sm"
          placeholder="Search restaurants or dishes..."
          @update:model-value="$emit('update:searchQuery', $event)"
          @enter="$emit('search')"
        >
          <template #prefix>
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2">
              <circle cx="11" cy="11" r="8" />
              <path d="m21 21-4.3-4.3" stroke-linecap="round" />
            </svg>
          </template>
        </UeInput>
      </div>

      <div class="app-nav__right">
        <router-link to="/orders" class="nav-link" active-class="is-active">Orders</router-link>
        <router-link to="/favorites" class="nav-link" active-class="is-active">Saved</router-link>

        <button
          type="button"
          class="icon-btn ue-focus-ring"
          :title="store.theme === 'dark' ? 'Switch to light mode' : 'Switch to dark mode'"
          aria-label="Toggle theme"
          @click="toggleTheme"
        >
          <svg v-if="store.theme === 'dark'" width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <circle cx="12" cy="12" r="4" />
            <path d="M12 2v2m0 16v2M4.93 4.93l1.41 1.41m11.32 11.32 1.41 1.41M2 12h2m16 0h2M6.34 17.66l-1.41 1.41M19.07 4.93l-1.41 1.41" stroke-linecap="round" />
          </svg>
          <svg v-else width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z" />
          </svg>
        </button>

        <button
          type="button"
          class="cart-btn ue-focus-ring"
          aria-label="Open cart"
          @click="store.cartDrawerOpen = true"
        >
          <svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1">
            <circle cx="9" cy="21" r="1" />
            <circle cx="20" cy="21" r="1" />
            <path d="M1 1h4l2.68 13.39a2 2 0 0 0 2 1.61h9.72a2 2 0 0 0 2-1.61L23 6H6" stroke-linecap="round" stroke-linejoin="round" />
          </svg>
          <span class="cart-btn__label">Cart</span>
          <span class="cart-btn__count" :class="{ 'has-items': store.cart.item_count > 0 }">
            {{ store.cart.item_count }}
          </span>
        </button>

        <template v-if="store.user">
          <div class="user-menu">
            <button type="button" class="user-btn ue-focus-ring" @click="menuOpen = !menuOpen">
              <UeAvatar :src="store.user.avatar_url" :name="store.user.name" size="sm" />
            </button>
            <div v-if="menuOpen" class="user-dropdown" @click="menuOpen = false">
              <div class="user-dropdown__head">
                <strong>{{ store.user.name }}</strong>
                <span>{{ store.user.email }}</span>
              </div>
              <router-link to="/profile" class="user-dropdown__item">Account & Addresses</router-link>
              <router-link to="/orders" class="user-dropdown__item">Orders & Tracking</router-link>
              <router-link to="/favorites" class="user-dropdown__item">Saved Restaurants</router-link>
              <router-link to="/green" class="user-dropdown__item">Uber Green</router-link>
              <button type="button" class="user-dropdown__item is-danger" @click="handleSignOut">
                Sign out
              </button>
            </div>
          </div>
        </template>
        <template v-else>
          <UeButton variant="secondary" size="sm" pill to="/sign-in">Sign in</UeButton>
        </template>
      </div>
    </div>
  </header>
</template>

<script setup>
import { onBeforeUnmount, onMounted, ref } from 'vue';
import { useRouter } from 'vue-router';
import { UeAvatar, UeButton, UeInput } from '@/design-system';
import { signOut, store, toggleTheme } from '@/stores/appState';

defineProps({
  showSearch: { type: Boolean, default: true },
  searchQuery: { type: String, default: '' },
});

defineEmits(['update:searchQuery', 'search']);

const router = useRouter();
const menuOpen = ref(false);

async function handleSignOut() {
  await signOut();
  router.push('/main');
}

function onDocClick(e) {
  if (!e.target.closest?.('.user-menu')) {
    menuOpen.value = false;
  }
}

onMounted(() => document.addEventListener('click', onDocClick));
onBeforeUnmount(() => document.removeEventListener('click', onDocClick));
</script>

<style scoped>
.app-nav {
  position: sticky;
  top: 0;
  z-index: var(--ue-z-nav);
  height: var(--ue-navbar-height);
  background: var(--ue-bg-glass);
  backdrop-filter: blur(14px);
  -webkit-backdrop-filter: blur(14px);
  border-bottom: 1px solid var(--ue-border-subtle);
}

.app-nav__inner {
  height: 100%;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16px;
}

.app-nav__left {
  display: flex;
  align-items: center;
  gap: 16px;
  min-width: 0;
}

.brand {
  display: inline-flex;
  align-items: baseline;
  gap: 4px;
  font-size: 22px;
  letter-spacing: -0.04em;
  white-space: nowrap;
}

.brand__uber {
  font-weight: 500;
  color: var(--ue-text-primary);
}

.brand__eats {
  font-weight: 700;
  color: var(--ue-brand);
}

.loc-pill {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  height: 36px;
  padding: 0 12px;
  border-radius: var(--ue-radius-pill);
  border: 1px solid var(--ue-border-subtle);
  background: var(--ue-bg-subtle);
  color: var(--ue-text-primary);
  font-size: var(--ue-text-xs);
  font-weight: 500;
  cursor: pointer;
  max-width: 240px;
  transition: background-color var(--ue-duration-fast) var(--ue-ease);
}

.loc-pill:hover {
  background: var(--ue-bg-hover);
}

.loc-pill__text {
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.loc-pill__dot,
.loc-pill__now {
  color: var(--ue-text-secondary);
}

.app-nav__search {
  flex: 1;
  max-width: 420px;
  min-width: 180px;
}

.app-nav__right {
  display: flex;
  align-items: center;
  gap: 10px;
}

.nav-link {
  padding: 7px 10px;
  border-radius: var(--ue-radius-sm);
  font-size: var(--ue-text-sm);
  font-weight: 500;
  color: var(--ue-text-secondary);
  transition: color var(--ue-duration-fast) var(--ue-ease), background-color var(--ue-duration-fast) var(--ue-ease);
}

.nav-link:hover,
.nav-link.is-active {
  color: var(--ue-text-primary);
  background: var(--ue-bg-subtle);
}

.icon-btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 36px;
  height: 36px;
  border-radius: 50%;
  border: 1px solid var(--ue-border-subtle);
  background: var(--ue-bg-subtle);
  color: var(--ue-text-primary);
  cursor: pointer;
}

.icon-btn:hover {
  background: var(--ue-bg-hover);
}

.cart-btn {
  display: inline-flex;
  align-items: center;
  gap: 7px;
  height: 36px;
  padding: 0 13px;
  border-radius: var(--ue-radius-pill);
  border: none;
  background: var(--ue-accent-bg);
  color: var(--ue-accent-text);
  font-size: var(--ue-text-sm);
  font-weight: 600;
  cursor: pointer;
  transition: transform var(--ue-duration-fast) var(--ue-ease), opacity var(--ue-duration-fast) var(--ue-ease);
}

.cart-btn:hover {
  opacity: 0.92;
}

.cart-btn__count {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-width: 20px;
  height: 20px;
  padding: 0 5px;
  border-radius: 999px;
  font-size: 11px;
  font-weight: 700;
  background: rgba(128, 128, 128, 0.25);
}

.cart-btn__count.has-items {
  background: var(--ue-brand);
  color: #041b0f;
}

.user-menu {
  position: relative;
}

.user-btn {
  border: 2px solid transparent;
  padding: 0;
  background: transparent;
  border-radius: 50%;
  cursor: pointer;
}

.user-btn:hover {
  border-color: var(--ue-brand);
}

.user-dropdown {
  position: absolute;
  right: 0;
  top: calc(100% + 10px);
  width: 230px;
  background: var(--ue-bg-elevated);
  border: 1px solid var(--ue-border-default);
  border-radius: var(--ue-radius-lg);
  box-shadow: var(--ue-shadow-lg);
  padding: 8px;
  display: flex;
  flex-direction: column;
  gap: 2px;
  z-index: var(--ue-z-dropdown);
}

.user-dropdown__head {
  padding: 8px 10px 10px;
  border-bottom: 1px solid var(--ue-border-subtle);
  margin-bottom: 4px;
  display: flex;
  flex-direction: column;
}

.user-dropdown__head strong { font-size: var(--ue-text-sm); }
.user-dropdown__head span { font-size: var(--ue-text-xs); color: var(--ue-text-secondary); }

.user-dropdown__item {
  width: 100%;
  text-align: left;
  padding: 9px 10px;
  border-radius: var(--ue-radius-sm);
  border: none;
  background: transparent;
  color: var(--ue-text-primary);
  font-size: var(--ue-text-sm);
  cursor: pointer;
}

.user-dropdown__item:hover { background: var(--ue-bg-subtle); }
.user-dropdown__item.is-danger { color: #f87171; }

@media (max-width: 900px) {
  .nav-link,
  .cart-btn__label,
  .loc-pill__dot,
  .loc-pill__now {
    display: none;
  }
  .loc-pill {
    max-width: 140px;
  }
}

@media (max-width: 640px) {
  .app-nav__search {
    display: none;
  }
}
</style>
