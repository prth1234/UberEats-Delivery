const TOKEN_KEY = 'ue_auth_token';
const API_BASE = import.meta.env.VITE_API_URL || '';

export function getToken() {
  try {
    return localStorage.getItem(TOKEN_KEY) || '';
  } catch {
    return '';
  }
}

export function setToken(token) {
  try {
    if (token) localStorage.setItem(TOKEN_KEY, token);
    else localStorage.removeItem(TOKEN_KEY);
  } catch {
    // ignore storage errors
  }
}

async function request(path, options = {}) {
  const token = getToken();
  const headers = {
    'Content-Type': 'application/json',
    ...(options.headers || {}),
  };
  if (token) {
    headers.Authorization = `Bearer ${token}`;
  }

  const res = await fetch(`${API_BASE}${path}`, {
    ...options,
    headers,
    credentials: 'include',
  });

  const isJson = res.headers.get('content-type')?.includes('application/json');
  const data = isJson ? await res.json() : null;

  if (!res.ok) {
    const err = new Error(
      typeof data?.detail === 'string'
        ? data.detail
        : data?.detail?.message || `Request failed (${res.status})`,
    );
    err.status = res.status;
    err.detail = data?.detail;
    throw err;
  }

  return data;
}

export const api = {
  // Auth
  register: (payload) => request('/api/auth/register', { method: 'POST', body: JSON.stringify(payload) }),
  login: (payload) => request('/api/auth/login', { method: 'POST', body: JSON.stringify(payload) }),
  oauthDemo: (payload) => request('/api/auth/oauth-demo', { method: 'POST', body: JSON.stringify(payload) }),
  logout: () => request('/api/auth/logout', { method: 'POST' }),
  me: () => request('/api/auth/me'),
  updateProfile: (payload) => request('/api/auth/me', { method: 'PATCH', body: JSON.stringify(payload) }),

  // Restaurants
  getRestaurants: (params = {}) => {
    const qs = new URLSearchParams();
    Object.entries(params).forEach(([k, v]) => {
      if (v !== undefined && v !== null && v !== '' && v !== false) {
        qs.set(k, String(v));
      }
    });
    const suffix = qs.toString() ? `?${qs.toString()}` : '';
    return request(`/api/restaurants${suffix}`);
  },
  getRestaurant: (idOrSlug) => request(`/api/restaurants/${encodeURIComponent(idOrSlug)}`),
  addReview: (restaurantId, payload) =>
    request(`/api/restaurants/${restaurantId}/reviews`, { method: 'POST', body: JSON.stringify(payload) }),

  // Favorites
  getFavorites: () => request('/api/favorites'),
  toggleFavorite: (restaurantId) => request(`/api/favorites/${restaurantId}/toggle`, { method: 'POST' }),

  // Addresses & Payments
  getAddresses: () => request('/api/addresses'),
  createAddress: (payload) => request('/api/addresses', { method: 'POST', body: JSON.stringify(payload) }),
  deleteAddress: (id) => request(`/api/addresses/${id}`, { method: 'DELETE' }),
  getPaymentMethods: () => request('/api/payment-methods'),
  createPaymentMethod: (payload) => request('/api/payment-methods', { method: 'POST', body: JSON.stringify(payload) }),
  deletePaymentMethod: (id) => request(`/api/payment-methods/${id}`, { method: 'DELETE' }),

  // Cart
  getCart: () => request('/api/cart'),
  addCartItem: (payload) => request('/api/cart/items', { method: 'POST', body: JSON.stringify(payload) }),
  updateCartItem: (id, quantity) =>
    request(`/api/cart/items/${id}`, { method: 'PATCH', body: JSON.stringify({ quantity }) }),
  removeCartItem: (id) => request(`/api/cart/items/${id}`, { method: 'DELETE' }),
  clearCart: () => request('/api/cart', { method: 'DELETE' }),

  // Promo & Orders
  validatePromo: (payload) => request('/api/promos/validate', { method: 'POST', body: JSON.stringify(payload) }),
  getOrders: () => request('/api/orders'),
  getOrder: (id) => request(`/api/orders/${id}`),
  createOrder: (payload) => request('/api/orders', { method: 'POST', body: JSON.stringify(payload) }),
  reorder: (orderId) => request(`/api/orders/${orderId}/reorder`, { method: 'POST' }),
};
