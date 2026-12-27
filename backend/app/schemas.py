from __future__ import annotations

from datetime import datetime
from typing import Any, Dict, List, Optional

from pydantic import BaseModel, ConfigDict, EmailStr, Field


# ---------- Auth ----------
class RegisterRequest(BaseModel):
    name: str = Field(min_length=2, max_length=120)
    email: EmailStr
    password: str = Field(min_length=6, max_length=128)
    phone: Optional[str] = None


class LoginRequest(BaseModel):
    email: EmailStr
    password: str = Field(min_length=1, max_length=128)


class OAuthDemoRequest(BaseModel):
    provider: str = Field(pattern="^(google|apple)$")
    email: Optional[EmailStr] = None
    name: Optional[str] = None


class UserOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    email: str
    name: str
    phone: Optional[str] = None
    provider: str
    avatar_url: Optional[str] = None
    created_at: datetime


class AuthResponse(BaseModel):
    user: UserOut
    token: str


class UpdateProfileRequest(BaseModel):
    name: Optional[str] = Field(default=None, min_length=2, max_length=120)
    phone: Optional[str] = None


# ---------- Addresses ----------
class AddressCreate(BaseModel):
    label: str = "Home"
    street: str = Field(min_length=2, max_length=255)
    area: str = Field(min_length=2, max_length=120)
    city: str = Field(min_length=2, max_length=100)
    postal_code: str = ""
    instructions: str = ""
    is_default: bool = False


class AddressOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    label: str
    street: str
    area: str
    city: str
    postal_code: str
    instructions: str
    is_default: bool


# ---------- Payment Methods ----------
class PaymentMethodCreate(BaseModel):
    brand: str = "Visa"
    last4: str = Field(min_length=4, max_length=4)
    exp_month: int = Field(ge=1, le=12, default=12)
    exp_year: int = Field(ge=2025, le=2040, default=2028)
    holder_name: str = ""
    is_default: bool = False


class PaymentMethodOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    brand: str
    last4: str
    exp_month: int
    exp_year: int
    holder_name: str
    is_default: bool


# ---------- Restaurants & Menu ----------
class MenuItemOptionOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    price_delta: float


class MenuItemOptionGroupOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    is_required: bool
    max_select: int
    options: List[MenuItemOptionOut] = []


class MenuItemOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    restaurant_id: int
    category_id: int
    name: str
    description: str
    price: float
    image: str
    calories: Optional[int] = None
    is_featured: bool
    badge: Optional[str] = None
    is_vegetarian: bool
    is_vegan: bool
    is_gluten_free: bool
    is_spicy: bool
    is_available: bool
    option_groups: List[MenuItemOptionGroupOut] = []


class MenuCategoryOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    sort_order: int
    items: List[MenuItemOut] = []


class ReviewOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    restaurant_id: int
    author_name: str
    rating: int
    comment: str
    created_at: datetime


class ReviewCreate(BaseModel):
    rating: int = Field(ge=1, le=5)
    comment: str = Field(min_length=3, max_length=600)


class RestaurantSummaryOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    slug: str
    name: str
    address: str
    area: str
    description: str
    cover_image: str
    hero_image: str
    rating: float
    rating_count: int
    delivery_fee: float
    eta_min: int
    eta_max: int
    price_tier: int
    section: str
    cuisine_tags: List[str] = []
    dietary_tags: List[str] = []
    promo_label: Optional[str] = None
    hours: str
    is_open: bool
    supports_delivery: bool
    supports_pickup: bool
    distance_miles: float
    starting_price: float
    is_favorite: bool = False


class RestaurantDetailOut(RestaurantSummaryOut):
    phone: str
    featured_items: List[MenuItemOut] = []
    menu_categories: List[MenuCategoryOut] = []
    reviews: List[ReviewOut] = []


# ---------- Cart ----------
class SelectedOptionIn(BaseModel):
    group_name: str
    option_name: str
    price_delta: float = 0.0


class CartItemAddRequest(BaseModel):
    menu_item_id: int
    quantity: int = Field(ge=1, le=50, default=1)
    selected_options: List[SelectedOptionIn] = []
    special_instructions: str = Field(default="", max_length=300)
    replace_cart: bool = False


class CartItemUpdateRequest(BaseModel):
    quantity: int = Field(ge=0, le=50)


class CartItemOut(BaseModel):
    id: int
    restaurant_id: int
    restaurant_name: str
    menu_item_id: int
    name: str
    image: str
    quantity: int
    unit_price: float
    line_total: float
    selected_options: List[Dict[str, Any]] = []
    special_instructions: str


class CartOut(BaseModel):
    restaurant_id: Optional[int] = None
    restaurant_name: Optional[str] = None
    restaurant_image: Optional[str] = None
    delivery_fee: float = 0.0
    items: List[CartItemOut] = []
    item_count: int = 0
    subtotal: float = 0.0
    service_fee: float = 0.0
    tax: float = 0.0
    total: float = 0.0


# ---------- Promo ----------
class PromoValidateRequest(BaseModel):
    code: str
    subtotal: float = Field(ge=0)
    delivery_fee: float = Field(ge=0, default=0.0)


class PromoValidateResponse(BaseModel):
    valid: bool
    code: str
    description: str = ""
    discount: float = 0.0
    message: str


# ---------- Orders ----------
class OrderCreateRequest(BaseModel):
    fulfillment_type: str = Field(pattern="^(delivery|pickup)$", default="delivery")
    delivery_address: str = ""
    delivery_instructions: str = ""
    payment_method_id: Optional[int] = None
    tip: float = Field(ge=0, le=200, default=0.0)
    promo_code: Optional[str] = None


class OrderItemOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    menu_item_id: Optional[int] = None
    name: str
    image: str
    quantity: int
    unit_price: float
    selected_options: List[Dict[str, Any]] = []
    special_instructions: str


class OrderOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    order_number: str
    restaurant_id: Optional[int] = None
    restaurant_name: str
    restaurant_image: str
    fulfillment_type: str
    status: str
    subtotal: float
    delivery_fee: float
    service_fee: float
    tax: float
    tip: float
    discount: float
    total: float
    promo_code: Optional[str] = None
    delivery_address: str
    delivery_instructions: str
    payment_summary: str
    courier_name: str
    eta_minutes: int
    created_at: datetime
    updated_at: datetime
    items: List[OrderItemOut] = []
