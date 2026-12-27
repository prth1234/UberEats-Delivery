<template>
  <div class="auth-page">
    <header class="auth-nav">
      <div class="ue-container auth-nav__inner">
        <router-link to="/main" class="brand">Uber <span>Eats</span></router-link>
        <UeButton variant="ghost" size="sm" pill to="/main">Browse as guest</UeButton>
      </div>
    </header>

    <main class="auth-main">
      <UeCard elevated padding="lg" class="auth-card ue-animate-in">
        <div class="auth-header">
          <h1>{{ isSignup ? 'Create your account' : 'Welcome back' }}</h1>
          <p>{{ isSignup ? 'Sign up to save addresses, favorites, and track orders live.' : 'Sign in with your email and password to continue.' }}</p>
        </div>

        <div class="auth-tabs">
          <UeSegmentedControl
            v-model="mode"
            :options="[
              { label: 'Sign in', value: 'signin' },
              { label: 'Sign up', value: 'signup' },
            ]"
          />
        </div>

        <div v-if="errorMsg" class="auth-alert" role="alert">
          {{ errorMsg }}
        </div>

        <form class="auth-form" @submit.prevent="submit">
          <UeInput
            v-if="isSignup"
            v-model="form.name"
            label="Full name"
            placeholder="Parth Singh"
            required
          />
          <UeInput
            v-model="form.email"
            label="Email address"
            type="email"
            autocomplete="email"
            placeholder="you@example.com"
            required
          />
          <UeInput
            v-if="isSignup"
            v-model="form.phone"
            label="Phone number (optional)"
            type="tel"
            placeholder="+91 98765 43210"
          />
          <UeInput
            v-model="form.password"
            label="Password"
            type="password"
            :autocomplete="isSignup ? 'new-password' : 'current-password'"
            :placeholder="isSignup ? 'Minimum 6 characters' : 'Enter your password'"
            required
          />

          <UeButton type="submit" variant="brand" size="lg" pill block :loading="loading">
            {{ isSignup ? 'Create account' : 'Sign in' }}
          </UeButton>
        </form>

        <div class="auth-demo">
          <span>Want to test right away?</span>
          <button type="button" class="demo-btn" @click="fillDemo">Fill demo account</button>
        </div>

        <div class="auth-divider"><span>or continue with</span></div>

        <div class="auth-oauth">
          <UeButton variant="outline" size="md" pill block :loading="oauthLoading === 'google'" @click="oauthSignIn('google')">
            <svg width="16" height="16" viewBox="0 0 256 262" xmlns="http://www.w3.org/2000/svg">
              <path d="M255.9 133.5c0-10.8-.9-18.6-2.8-26.7H130.6v48.4h71.9a63.8 63.8 0 01-26.7 42.4l-.2 1.6 38.7 30 2.7.3c24.7-22.8 38.9-56.3 38.9-96" fill="#4285F4" />
              <path d="M130.6 261.1c35.2 0 64.8-11.6 86.4-31.6l-41.2-32c-11 7.8-25.8 13.1-45.2 13.1a78.6 78.6 0 01-74.3-54.2l-1.5.1-40.3 31.2-.6 1.5C35.4 231.8 79.5 261 130.6 261" fill="#34A853" />
              <path d="M56.3 156.4a80.4 80.4 0 01-.2-51.7V103L15.3 71.3l-1.4.6a130.7 130.7 0 000 117.3l42.4-32.8" fill="#FBBC05" />
              <path d="M130.6 50.5c24.5 0 41 10.6 50.4 19.4L218 34C195.2 13 165.8 0 130.6 0 79.5 0 35.4 29.3 13.9 72l42.2 32.7a79 79 0 0174.4-54.2" fill="#EB4335" />
            </svg>
            Continue with Google
          </UeButton>
          <UeButton variant="outline" size="md" pill block :loading="oauthLoading === 'apple'" @click="oauthSignIn('apple')">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor">
              <path d="M16.365 1.43c0 1.14-.493 2.27-1.177 3.08-.744.9-1.99 1.57-2.987 1.57-.12 0-.23-.02-.3-.03-.01-.06-.04-.22-.04-.39 0-1.15.572-2.27 1.206-2.98.804-.94 2.142-1.64 3.248-1.68.03.13.05.28.05.43zm4.565 15.71c-.03.07-.463 1.58-1.518 3.12-.945 1.34-1.94 2.71-3.43 2.71-1.517 0-1.9-.88-3.63-.88-1.698 0-2.302.91-3.67.91-1.377 0-2.332-1.26-3.428-2.8-1.287-1.82-2.323-4.63-2.323-7.28 0-4.28 2.797-6.55 5.552-6.55 1.448 0 2.675.95 3.6.95.865 0 2.222-1.01 3.902-1.01.613 0 2.886.06 4.374 2.19-.13.09-2.383 1.37-2.383 4.19 0 3.26 2.854 4.42 2.955 4.45z" />
            </svg>
            Continue with Apple
          </UeButton>
        </div>
      </UeCard>
    </main>
  </div>
</template>

<script setup>
import { computed, reactive, ref, watch } from 'vue';
import { useRoute, useRouter } from 'vue-router';
import { UeButton, UeCard, UeInput, UeSegmentedControl } from '@/design-system';
import { api } from '@/services/api';
import { notify, setSession } from '@/stores/appState';

const route = useRoute();
const router = useRouter();

const mode = ref(route.query.mode === 'signup' ? 'signup' : 'signin');
const isSignup = computed(() => mode.value === 'signup');
const loading = ref(false);
const oauthLoading = ref('');
const errorMsg = ref('');

const form = reactive({
  name: '',
  email: '',
  phone: '',
  password: '',
});

watch(mode, () => {
  errorMsg.value = '';
});

function fillDemo() {
  mode.value = 'signin';
  form.email = 'demo@ubereats.com';
  form.password = 'Demo@1234';
  errorMsg.value = '';
}

function redirectAfterAuth() {
  const target = typeof route.query.redirect === 'string' ? route.query.redirect : '/main';
  router.replace(target);
}

async function submit() {
  errorMsg.value = '';
  if (!form.email.trim() || !form.password) {
    errorMsg.value = 'Please fill in all required fields.';
    return;
  }
  if (isSignup.value && form.password.length < 6) {
    errorMsg.value = 'Password must be at least 6 characters.';
    return;
  }
  loading.value = true;
  try {
    const res = isSignup.value
      ? await api.register({
          name: form.name.trim(),
          email: form.email.trim(),
          phone: form.phone.trim() || undefined,
          password: form.password,
        })
      : await api.login({
          email: form.email.trim(),
          password: form.password,
        });
    setSession(res);
    notify(isSignup.value ? 'Account created! Welcome to Uber Eats.' : `Welcome back, ${res.user.name}!`);
    redirectAfterAuth();
  } catch (err) {
    errorMsg.value = err.message || 'Authentication failed. Please try again.';
  } finally {
    loading.value = false;
  }
}

async function oauthSignIn(provider) {
  errorMsg.value = '';
  oauthLoading.value = provider;
  try {
    const res = await api.oauthDemo({ provider });
    setSession(res);
    notify(`Signed in with ${provider === 'google' ? 'Google' : 'Apple'} (demo)`);
    redirectAfterAuth();
  } catch (err) {
    errorMsg.value = err.message || 'Could not complete sign-in.';
  } finally {
    oauthLoading.value = '';
  }
}
</script>

<style scoped>
.auth-page {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
  background:
    radial-gradient(circle at 15% 20%, rgba(6, 193, 103, 0.12), transparent 40%),
    var(--ue-bg-canvas);
}

.auth-nav {
  border-bottom: 1px solid var(--ue-border-subtle);
  background: var(--ue-bg-glass);
  backdrop-filter: blur(10px);
}

.auth-nav__inner {
  height: var(--ue-navbar-height);
  display: flex;
  align-items: center;
  justify-content: space-between;
}

.brand {
  font-size: 22px;
  font-weight: 700;
  letter-spacing: -0.04em;
}

.brand span {
  color: var(--ue-brand);
}

.auth-main {
  flex: 1;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 40px 16px;
}

.auth-card {
  width: 100%;
  max-width: 440px;
}

.auth-header {
  text-align: center;
  margin-bottom: 20px;
}

.auth-header h1 {
  margin: 0 0 6px;
  font-size: var(--ue-text-2xl);
  font-weight: 700;
}

.auth-header p {
  margin: 0;
  font-size: var(--ue-text-sm);
  color: var(--ue-text-secondary);
}

.auth-tabs {
  display: flex;
  justify-content: center;
  margin-bottom: 20px;
}

.auth-alert {
  padding: 10px 14px;
  margin-bottom: 14px;
  border-radius: var(--ue-radius-sm);
  background: rgba(239, 68, 68, 0.14);
  border: 1px solid rgba(239, 68, 68, 0.3);
  color: #f87171;
  font-size: var(--ue-text-sm);
}

.auth-form {
  display: flex;
  flex-direction: column;
  gap: 14px;
}

.auth-demo {
  margin-top: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 6px;
  font-size: var(--ue-text-xs);
  color: var(--ue-text-secondary);
}

.demo-btn {
  background: transparent;
  border: none;
  color: var(--ue-brand-text);
  font-weight: 600;
  font-size: var(--ue-text-xs);
  cursor: pointer;
  text-decoration: underline;
  padding: 0;
}

.auth-divider {
  display: flex;
  align-items: center;
  gap: 12px;
  margin: 20px 0 16px;
  color: var(--ue-text-tertiary);
  font-size: var(--ue-text-xs);
}

.auth-divider::before,
.auth-divider::after {
  content: '';
  flex: 1;
  height: 1px;
  background: var(--ue-border-subtle);
}

.auth-oauth {
  display: flex;
  flex-direction: column;
  gap: 10px;
}
</style>
