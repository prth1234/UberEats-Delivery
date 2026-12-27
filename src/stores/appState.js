import { reactive } from 'vue';
import { api, getToken, setToken } from '@/services/api';

const THEME_KEY = 'ue_theme';
const LOCATION_KEY = 'ue_delivery_location';

function getInitialTheme() {
  try {
    return localStorage.getItem(THEME_KEY) || 'dark';
  } catch {
    return 'dark';
  }
}

function getInitialLocation() {
  try {
    return localStorage.getItem(LOCATION_KEY) || 'HSR Layout, Bengaluru';
  } catch {
    return 'HSR Layout, Bengaluru';
  }
}

const emptyCart = () => ({
  restaurant_id: null,
  restaurant_name: null,
  restaurant_image: null,
  delivery_fee: 0,
  items: [],
  item_count: 0,
  subtotal: 0,
  service_fee: 0,
  tax: 0,
  total: 0,
});

export const store = reactive({
  // Auth
  user: null,
  authChecked: false,

  // Theme & UI
  theme: getInitialTheme(),
  cartDrawerOpen: false,
  locationModalOpen: false,
  toasts: [],

  // Location
  location: getInitialLocation(),
  addresses: [],

  // Cached Restaurants (prevents reload flash on back navigation!)
  restaurants: [],
  restaurantsLoaded: false,
  restaurantCache: {},

  // Cart
  cart: emptyCart(),
});

let toastId = 1;
export function notify(message, type = 'success', duration = 3200) {
  const id = toastId++;
  store.toasts.push({ id, message, type });
  if (duration > 0) {
    setTimeout(() => dismissToast(id), duration);
  }
}

export function dismissToast(id) {
  const idx = store.toasts.findIndex((t) => t.id === id);
  if (idx !== -1) store.toasts.splice(idx, 1);
}

export function applyTheme(theme) {
  store.theme = theme === 'light' ? 'light' : 'dark';
  document.documentElement.setAttribute('data-theme', store.theme);
  try {
    localStorage.setItem(THEME_KEY, store.theme);
  } catch {
    // ignore
  }
}

export function toggleTheme() {
  applyTheme(store.theme === 'dark' ? 'light' : 'dark');
}

export function setDeliveryLocation(label) {
  store.location = label;
  try {
    localStorage.setItem(LOCATION_KEY, label);
  } catch {
    // ignore
  }
}

export async function initAuth() {
  if (!getToken()) {
    // Try cookie session silently
    try {
      store.user = await api.me();
      await Promise.allSettled([fetchCart(), fetchAddresses()]);
    } catch {
      store.user = null;
    } finally {
      store.authChecked = true;
    }
    return;
  }

  try {
    store.user = await api.me();
    await Promise.allSettled([fetchCart(), fetchAddresses()]);
  } catch {
    setToken('');
    store.user = null;
  } finally {
    store.authChecked = true;
  }
}

export function setSession(authRes) {
  setToken(authRes.token);
  store.user = authRes.user;
  store.authChecked = true;
  fetchCart();
  fetchAddresses();
}

export async function signOut() {
  try {
    await api.logout();
  } catch {
    // ignore
  }
  setToken('');
  store.user = null;
  store.cart = emptyCart();
  store.addresses = [];
  store.restaurants = store.restaurants.map((r) => ({ ...r, is_favorite: false }));
  notify('Signed out', 'info');
}

export async function fetchCart() {
  if (!store.user) {
    store.cart = emptyCart();
    return;
  }
  try {
    store.cart = await api.getCart();
  } catch {
    store.cart = emptyCart();
  }
}

export async function fetchAddresses() {
  if (!store.user) {
    store.addresses = [];
    return;
  }
  try {
    store.addresses = await api.getAddresses();
    const def = store.addresses.find((a) => a.is_default);
    if (def && !localStorage.getItem(LOCATION_KEY)) {
      setDeliveryLocation(`${def.area}, ${def.city}`);
    }
  } catch {
    store.addresses = [];
  }
}

export async function fetchRestaurants(params = {}, { force = false } = {}) {
  const hasFilters = Object.values(params).some((v) => v !== undefined && v !== null && v !== '' && v !== false);
  if (!hasFilters && store.restaurantsLoaded && !force) {
    return store.restaurants;
  }
  const data = await api.getRestaurants(params);
  if (!hasFilters) {
    store.restaurants = data;
    store.restaurantsLoaded = true;
  }
  return data;
}

export async function fetchRestaurantDetail(idOrSlug, { force = false } = {}) {
  const key = String(idOrSlug);
  if (store.restaurantCache[key] && !force) {
    return store.restaurantCache[key];
  }
  const data = await api.getRestaurant(key);
  store.restaurantCache[key] = data;
  store.restaurantCache[String(data.id)] = data;
  store.restaurantCache[data.slug] = data;
  return data;
}

export async function toggleFavoriteRestaurant(restaurantId) {
  if (!store.user) {
    notify('Sign in to save favorites', 'warning');
    return null;
  }
  const res = await api.toggleFavorite(restaurantId);
  const flag = res.is_favorite;
  store.restaurants = store.restaurants.map((r) =>
    r.id === restaurantId ? { ...r, is_favorite: flag } : r,
  );
  if (store.restaurantCache[String(restaurantId)]) {
    store.restaurantCache[String(restaurantId)].is_favorite = flag;
  }
  notify(flag ? 'Added to favorites' : 'Removed from favorites', 'info');
  return flag;
}

export async function addToCart(payload) {
  const data = await api.addCartItem(payload);
  store.cart = data;
  return data;
}

export async function updateCartQty(cartItemId, quantity) {
  const data = await api.updateCartItem(cartItemId, quantity);
  store.cart = data;
  return data;
}

export async function removeCartItemById(cartItemId) {
  const data = await api.removeCartItem(cartItemId);
  store.cart = data;
  return data;
}
