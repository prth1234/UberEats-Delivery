<template>
  <footer class="app-footer">
    <div class="ue-container app-footer__inner">
      <div>
        <div class="footer-brand">Uber <span>Eats</span></div>
        <p class="footer-copy">Full-stack food delivery built with Vue 3, FastAPI & our standardized Design System.</p>
      </div>
      <div class="footer-links">
        <router-link to="/main">Browse</router-link>
        <router-link to="/orders">Orders</router-link>
        <router-link to="/favorites">Saved</router-link>
        <router-link to="/green">Uber Green</router-link>
        <router-link to="/join-us">Partner with us</router-link>
      </div>
    </div>
  </footer>
</template>

<style scoped>
.app-footer {
  margin-top: var(--ue-space-16);
  border-top: 1px solid var(--ue-border-subtle);
  background: var(--ue-bg-surface);
  padding: var(--ue-space-10) 0;
}

.app-footer__inner {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 20px;
}

.footer-brand {
  font-size: 20px;
  font-weight: 700;
}

.footer-brand span {
  color: var(--ue-brand);
}

.footer-copy {
  margin: 6px 0 0;
  font-size: var(--ue-text-xs);
  color: var(--ue-text-tertiary);
}

.footer-links {
  display: flex;
  flex-wrap: wrap;
  gap: 18px;
  font-size: var(--ue-text-sm);
  color: var(--ue-text-secondary);
}

.footer-links a:hover {
  color: var(--ue-text-primary);
}
</style>
