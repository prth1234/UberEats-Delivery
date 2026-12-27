<template>
  <div class="landing">
    <header class="landing__nav">
      <div class="ue-container landing__nav-inner">
        <router-link to="/main" class="brand">Uber <span>Eats</span></router-link>
        <div class="landing__nav-actions">
          <UeButton variant="ghost" pill to="/green">Uber Green</UeButton>
          <UeButton variant="ghost" pill to="/join-us">Deliver</UeButton>
          <UeButton variant="secondary" pill to="/sign-in">Sign in</UeButton>
          <UeButton variant="brand" pill to="/sign-in?mode=signup">Sign up</UeButton>
        </div>
      </div>
    </header>

    <main class="landing__hero">
      <div class="landing__bg" aria-hidden="true" />
      <div class="ue-container landing__content">
        <UeBadge variant="brand" size="md">Now delivering across Bengaluru</UeBadge>
        <h1 class="landing__title">Order delivery near you</h1>
        <p class="landing__subtitle">
          Top-rated restaurants, live order tracking, customizable menus, and instant checkout—all in one place.
        </p>

        <form class="landing__bar" @submit.prevent="startBrowsing">
          <div class="landing__bar-input">
            <UeInput
              v-model="address"
              size="lg"
              pill
              placeholder="Enter delivery neighborhood (e.g. HSR Layout)"
            >
              <template #prefix>
                <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                  <path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z" />
                  <circle cx="12" cy="10" r="3" />
                </svg>
              </template>
            </UeInput>
          </div>
          <UeButton type="submit" variant="brand" size="lg" pill>Find Food</UeButton>
        </form>

        <div class="landing__quick">
          <span>Or</span>
          <router-link to="/sign-in" class="landing__link">Sign in</router-link>
          <span>for your saved addresses & past orders.</span>
        </div>
      </div>
    </main>

    <section class="ue-container landing__features">
      <UeCard padding="lg" elevated>
        <div class="feat-icon">⚡</div>
        <h3>Fast local delivery</h3>
        <p>Filter by under 30 minutes and track every order live from kitchen to doorstep.</p>
      </UeCard>
      <UeCard padding="lg" elevated>
        <div class="feat-icon">🍔</div>
        <h3>Unique full menus</h3>
        <p>Every restaurant has its own curated menu, modifiers, calories, and verified reviews.</p>
      </UeCard>
      <UeCard padding="lg" elevated>
        <div class="feat-icon">🎨</div>
        <h3>Design system + Storybook</h3>
        <p>Consistent dark & light themes built with Uber Move typography and reusable tokens.</p>
      </UeCard>
    </section>
  </div>
</template>

<script setup>
import { ref } from 'vue';
import { useRouter } from 'vue-router';
import { UeBadge, UeButton, UeCard, UeInput } from '@/design-system';
import { setDeliveryLocation, store } from '@/stores/appState';

const router = useRouter();
const address = ref(store.location);

function startBrowsing() {
  if (address.value.trim()) {
    setDeliveryLocation(address.value.trim());
  }
  router.push('/main');
}
</script>

<style scoped>
.landing {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
}

.landing__nav {
  position: sticky;
  top: 0;
  z-index: 20;
  background: var(--ue-bg-glass);
  backdrop-filter: blur(12px);
  border-bottom: 1px solid var(--ue-border-subtle);
}

.landing__nav-inner {
  height: var(--ue-navbar-height);
  display: flex;
  align-items: center;
  justify-content: space-between;
}

.brand {
  font-size: 24px;
  font-weight: 700;
  letter-spacing: -0.04em;
}

.brand span {
  color: var(--ue-brand);
}

.landing__nav-actions {
  display: flex;
  align-items: center;
  gap: 8px;
}

.landing__hero {
  position: relative;
  padding: 96px 0 80px;
  overflow: hidden;
}

.landing__bg {
  position: absolute;
  inset: 0;
  background:
    radial-gradient(circle at 20% 20%, rgba(6, 193, 103, 0.22), transparent 45%),
    radial-gradient(circle at 80% 30%, rgba(59, 130, 246, 0.14), transparent 40%),
    linear-gradient(180deg, rgba(11, 11, 12, 0.35), var(--ue-bg-canvas));
  pointer-events: none;
}

.landing__content {
  position: relative;
  max-width: 780px;
  text-align: center;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 18px;
}

.landing__title {
  margin: 0;
  font-size: clamp(2.4rem, 5vw, 4rem);
  font-weight: 700;
  letter-spacing: -0.035em;
  line-height: 1.04;
}

.landing__subtitle {
  margin: 0;
  max-width: 560px;
  font-size: var(--ue-text-lg);
  color: var(--ue-text-secondary);
}

.landing__bar {
  width: 100%;
  max-width: 600px;
  display: flex;
  gap: 12px;
  margin-top: 10px;
}

.landing__bar-input {
  flex: 1;
}

.landing__quick {
  font-size: var(--ue-text-sm);
  color: var(--ue-text-secondary);
  display: flex;
  gap: 5px;
  flex-wrap: wrap;
  justify-content: center;
}

.landing__link {
  color: var(--ue-brand-text);
  font-weight: 600;
  text-decoration: underline;
}

.landing__features {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
  gap: 18px;
  padding-bottom: 64px;
}

.feat-icon {
  font-size: 28px;
  margin-bottom: 10px;
}

.landing__features h3 {
  margin: 0 0 6px;
  font-size: var(--ue-text-lg);
}

.landing__features p {
  margin: 0;
  font-size: var(--ue-text-sm);
  color: var(--ue-text-secondary);
}

@media (max-width: 640px) {
  .landing__bar {
    flex-direction: column;
  }
  .landing__nav-actions :nth-child(1),
  .landing__nav-actions :nth-child(2) {
    display: none;
  }
}
</style>
