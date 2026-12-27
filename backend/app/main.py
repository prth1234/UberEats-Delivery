from __future__ import annotations

import math
import random
import string
from contextlib import asynccontextmanager
from datetime import datetime, timezone
from typing import List, Optional

from fastapi import Depends, FastAPI, HTTPException, Query, Response, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import func, or_, select
from sqlalchemy.orm import Session, selectinload

from app.config import settings
from app.database import Base, SessionLocal, engine, get_db
from app.models import (
    Address,
    CartItem,
    Favorite,
    MenuCategory,
    MenuItem,
    MenuItemOptionGroup,
    Order,
    OrderItem,
    PaymentMethod,
    PromoCode,
    Restaurant,
    Review,
    User,
)
from app.schemas import (
    AddressCreate,
    AddressOut,
    AuthResponse,
    CartItemAddRequest,
    CartItemOut,
    CartItemUpdateRequest,
    CartOut,
    LoginRequest,
    MenuCategoryOut,
    MenuItemOut,
    OAuthDemoRequest,
    OrderCreateRequest,
    OrderOut,
    PaymentMethodCreate,
    PaymentMethodOut,
    PromoValidateRequest,
    PromoValidateResponse,
    RegisterRequest,
    RestaurantDetailOut,
    RestaurantSummaryOut,
    ReviewCreate,
    ReviewOut,
    UpdateProfileRequest,
    UserOut,
)
from app.security import (
    clear_auth_cookie,
    create_access_token,
    get_current_user,
    get_optional_user,
    hash_password,
    set_auth_cookie,
    verify_password,
)
from app.seed import seed_database


@asynccontextmanager
async def lifespan(_app: FastAPI):
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        seed_database(db)
    finally:
        db.close()
    yield


app = FastAPI(
    title="Uber Eats Full-Stack API",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ---------- Helpers ----------
def _round2(value: float) -> float:
    return round(float(value), 2)


def _compute_order_status(order: Order) -> Order:
    if order.status in ("delivered", "cancelled"):
        return order
    now = datetime.now(timezone.utc)
    created = order.created_at
    if created.tzinfo is None:
        created = created.replace(tzinfo=timezone.utc)
    elapsed_sec = (now - created).total_seconds()
    # Smooth demo progression: confirmed (0-12s), preparing (12-30s), out_for_delivery (30-55s), delivered (55s+)
    if elapsed_sec >= 55:
        order.status = "delivered"
        order.eta_minutes = 0
    elif elapsed_sec >= 30:
        order.status = "out_for_delivery"
        order.eta_minutes = max(1, int((55 - elapsed_sec) / 4))
    elif elapsed_sec >= 12:
        order.status = "preparing"
        order.eta_minutes = max(8, int(22 - (elapsed_sec - 12) / 2))
    else:
        order.status = "confirmed"
        order.eta_minutes = max(20, 28 - int(elapsed_sec / 2))
    return order


def _favorite_ids(db: Session, user: Optional[User]) -> set:
    if not user:
        return set()
    rows = db.execute(select(Favorite.restaurant_id).where(Favorite.user_id == user.id)).all()
    return {r[0] for r in rows}


def _restaurant_to_summary(r: Restaurant, fav_ids: set) -> RestaurantSummaryOut:
    data = RestaurantSummaryOut.model_validate(r)
    data.is_favorite = r.id in fav_ids
    return data


def _build_cart_response(db: Session, user: User) -> CartOut:
    items = (
        db.execute(
            select(CartItem)
            .where(CartItem.user_id == user.id)
            .options(selectinload(CartItem.menu_item), selectinload(CartItem.restaurant))
            .order_by(CartItem.created_at.asc())
        )
        .scalars()
        .all()
    )
    if not items:
        return CartOut()

    restaurant = items[0].restaurant
    cart_items_out: List[CartItemOut] = []
    subtotal = 0.0
    item_count = 0
    for ci in items:
        line_total = _round2(ci.unit_price * ci.quantity)
        subtotal += line_total
        item_count += ci.quantity
        cart_items_out.append(
            CartItemOut(
                id=ci.id,
                restaurant_id=ci.restaurant_id,
                restaurant_name=ci.restaurant.name,
                menu_item_id=ci.menu_item_id,
                name=ci.menu_item.name,
                image=ci.menu_item.image,
                quantity=ci.quantity,
                unit_price=_round2(ci.unit_price),
                line_total=line_total,
                selected_options=ci.selected_options or [],
                special_instructions=ci.special_instructions or "",
            )
        )
    subtotal = _round2(subtotal)
    delivery_fee = _round2(restaurant.delivery_fee)
    service_fee = _round2(subtotal * 0.10)
    tax = _round2(subtotal * 0.08)
    total = _round2(subtotal + delivery_fee + service_fee + tax)
    return CartOut(
        restaurant_id=restaurant.id,
        restaurant_name=restaurant.name,
        restaurant_image=restaurant.cover_image,
        delivery_fee=delivery_fee,
        items=cart_items_out,
        item_count=item_count,
        subtotal=subtotal,
        service_fee=service_fee,
        tax=tax,
        total=total,
    )


def _evaluate_promo(db: Session, code: str, subtotal: float, delivery_fee: float) -> PromoValidateResponse:
    normalized = code.strip().upper()
    if not normalized:
        return PromoValidateResponse(valid=False, code="", message="Please enter a promo code.")
    promo = db.execute(
        select(PromoCode).where(PromoCode.code == normalized, PromoCode.is_active == True)
    ).scalar_one_or_none()
    if not promo:
        return PromoValidateResponse(valid=False, code=normalized, message="Promo code not found or expired.")
    if subtotal < promo.min_order:
        return PromoValidateResponse(
            valid=False,
            code=promo.code,
            description=promo.description,
            message=f"Add ${_round2(promo.min_order - subtotal):.2f} more to use {promo.code}.",
        )
    if promo.discount_type == "percent":
        discount = subtotal * (promo.discount_value / 100.0)
        if promo.max_discount is not None:
            discount = min(discount, promo.max_discount)
    elif promo.discount_type == "flat":
        discount = promo.discount_value
    elif promo.discount_type == "free_delivery":
        discount = delivery_fee
    else:
        discount = 0.0
    discount = _round2(min(discount, subtotal + delivery_fee))
    return PromoValidateResponse(
        valid=True,
        code=promo.code,
        description=promo.description,
        discount=discount,
        message=f"Applied! You saved ${discount:.2f}.",
    )


def _generate_order_number() -> str:
    suffix = "".join(random.choices(string.digits, k=4))
    return f"UE-2026-{suffix}"


# ---------- Health ----------
@app.get("/api/health")
def health():
    return {"status": "ok", "service": "ubereats-api"}


# ---------- Auth ----------
@app.post("/api/auth/register", response_model=AuthResponse, status_code=status.HTTP_201_CREATED)
def register(payload: RegisterRequest, response: Response, db: Session = Depends(get_db)):
    email = payload.email.lower().strip()
    existing = db.execute(select(User).where(User.email == email)).scalar_one_or_none()
    if existing:
        raise HTTPException(status_code=409, detail="An account with this email already exists.")
    user = User(
        email=email,
        name=payload.name.strip(),
        phone=payload.phone,
        password_hash=hash_password(payload.password),
        provider="email",
        avatar_url=f"https://api.dicebear.com/9.x/initials/svg?seed={payload.name.strip().replace(' ', '+')}&backgroundColor=06c167",
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    token = create_access_token(user.id, user.email)
    set_auth_cookie(response, token)
    return AuthResponse(user=UserOut.model_validate(user), token=token)


@app.post("/api/auth/login", response_model=AuthResponse)
def login(payload: LoginRequest, response: Response, db: Session = Depends(get_db)):
    email = payload.email.lower().strip()
    user = db.execute(select(User).where(User.email == email)).scalar_one_or_none()
    if not user or not user.password_hash or not verify_password(payload.password, user.password_hash):
        raise HTTPException(status_code=401, detail="Invalid email or password.")
    token = create_access_token(user.id, user.email)
    set_auth_cookie(response, token)
    return AuthResponse(user=UserOut.model_validate(user), token=token)


@app.post("/api/auth/oauth-demo", response_model=AuthResponse)
def oauth_demo(payload: OAuthDemoRequest, response: Response, db: Session = Depends(get_db)):
    default_email = f"{payload.provider}.demo@ubereats.com"
    default_name = "Alex Demo" if payload.provider == "google" else "Taylor Demo"
    email = (payload.email or default_email).lower().strip()
    user = db.execute(select(User).where(User.email == email)).scalar_one_or_none()
    if not user:
        user = User(
            email=email,
            name=(payload.name or default_name).strip(),
            provider=payload.provider,
            avatar_url=f"https://api.dicebear.com/9.x/initials/svg?seed={(payload.name or default_name).replace(' ', '+')}&backgroundColor=06c167",
        )
        db.add(user)
        db.commit()
        db.refresh(user)
    token = create_access_token(user.id, user.email)
    set_auth_cookie(response, token)
    return AuthResponse(user=UserOut.model_validate(user), token=token)


@app.post("/api/auth/logout")
def logout(response: Response):
    clear_auth_cookie(response)
    return {"message": "Signed out successfully."}


@app.get("/api/auth/me", response_model=UserOut)
def get_me(user: User = Depends(get_current_user)):
    return UserOut.model_validate(user)


@app.patch("/api/auth/me", response_model=UserOut)
def update_me(
    payload: UpdateProfileRequest,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if payload.name is not None:
        user.name = payload.name.strip()
    if payload.phone is not None:
        user.phone = payload.phone.strip()
    db.commit()
    db.refresh(user)
    return UserOut.model_validate(user)


# ---------- Addresses ----------
@app.get("/api/addresses", response_model=List[AddressOut])
def list_addresses(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    rows = (
        db.execute(select(Address).where(Address.user_id == user.id).order_by(Address.is_default.desc(), Address.id.desc()))
        .scalars()
        .all()
    )
    return [AddressOut.model_validate(a) for a in rows]


@app.post("/api/addresses", response_model=AddressOut, status_code=status.HTTP_201_CREATED)
def create_address(
    payload: AddressCreate,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if payload.is_default:
        db.query(Address).where(Address.user_id == user.id).update({"is_default": False})
    addr = Address(user_id=user.id, **payload.model_dump())
    db.add(addr)
    db.commit()
    db.refresh(addr)
    return AddressOut.model_validate(addr)


@app.delete("/api/addresses/{address_id}")
def delete_address(
    address_id: int,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    addr = db.execute(
        select(Address).where(Address.id == address_id, Address.user_id == user.id)
    ).scalar_one_or_none()
    if not addr:
        raise HTTPException(status_code=404, detail="Address not found.")
    db.delete(addr)
    db.commit()
    return {"message": "Address deleted."}


# ---------- Payment Methods ----------
@app.get("/api/payment-methods", response_model=List[PaymentMethodOut])
def list_payment_methods(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    rows = (
        db.execute(
            select(PaymentMethod)
            .where(PaymentMethod.user_id == user.id)
            .order_by(PaymentMethod.is_default.desc(), PaymentMethod.id.desc())
        )
        .scalars()
        .all()
    )
    return [PaymentMethodOut.model_validate(p) for p in rows]


@app.post("/api/payment-methods", response_model=PaymentMethodOut, status_code=status.HTTP_201_CREATED)
def create_payment_method(
    payload: PaymentMethodCreate,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if payload.is_default:
        db.query(PaymentMethod).where(PaymentMethod.user_id == user.id).update({"is_default": False})
    pm = PaymentMethod(user_id=user.id, **payload.model_dump())
    db.add(pm)
    db.commit()
    db.refresh(pm)
    return PaymentMethodOut.model_validate(pm)


@app.delete("/api/payment-methods/{pm_id}")
def delete_payment_method(
    pm_id: int,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    pm = db.execute(
        select(PaymentMethod).where(PaymentMethod.id == pm_id, PaymentMethod.user_id == user.id)
    ).scalar_one_or_none()
    if not pm:
        raise HTTPException(status_code=404, detail="Payment method not found.")
    db.delete(pm)
    db.commit()
    return {"message": "Payment method removed."}


# ---------- Restaurants ----------
@app.get("/api/restaurants", response_model=List[RestaurantSummaryOut])
def list_restaurants(
    q: Optional[str] = Query(default=None),
    cuisine: Optional[str] = Query(default=None),
    dietary: Optional[str] = Query(default=None),
    section: Optional[str] = Query(default=None),
    offers_only: bool = Query(default=False),
    under_30: bool = Query(default=False),
    max_fee: Optional[float] = Query(default=None),
    min_rating: Optional[float] = Query(default=None),
    price_tier: Optional[int] = Query(default=None, ge=1, le=3),
    sort: str = Query(default="recommended"),
    db: Session = Depends(get_db),
    user: Optional[User] = Depends(get_optional_user),
):
    rows = db.execute(select(Restaurant)).scalars().all()
    fav_ids = _favorite_ids(db, user)

    filtered: List[Restaurant] = []
    q_lower = q.lower().strip() if q else ""
    cuisine_lower = cuisine.lower().strip() if cuisine else ""
    dietary_lower = dietary.lower().strip() if dietary else ""

    for r in rows:
        if q_lower:
            haystack = " ".join([r.name, r.description, r.area, r.section, *(r.cuisine_tags or [])]).lower()
            if q_lower not in haystack:
                continue
        if cuisine_lower and cuisine_lower != "all":
            tags = [t.lower() for t in (r.cuisine_tags or [])]
            if not any(cuisine_lower in t for t in tags):
                continue
        if dietary_lower:
            d_tags = [t.lower() for t in (r.dietary_tags or [])]
            if not any(dietary_lower in t for t in d_tags):
                continue
        if section and r.section.lower() != section.lower():
            continue
        if offers_only and not r.promo_label:
            continue
        if under_30 and r.eta_max > 30:
            continue
        if max_fee is not None and r.delivery_fee > max_fee:
            continue
        if min_rating is not None and r.rating < min_rating:
            continue
        if price_tier is not None and r.price_tier > price_tier:
            continue
        filtered.append(r)

    if sort == "rating":
        filtered.sort(key=lambda x: (-x.rating, -x.rating_count))
    elif sort == "fastest":
        filtered.sort(key=lambda x: (x.eta_min, x.eta_max))
    elif sort == "delivery_fee":
        filtered.sort(key=lambda x: (x.delivery_fee, -x.rating))
    elif sort == "price_asc":
        filtered.sort(key=lambda x: (x.price_tier, x.starting_price))
    else:
        filtered.sort(key=lambda x: (x.id))

    return [_restaurant_to_summary(r, fav_ids) for r in filtered]


@app.get("/api/restaurants/{identifier}", response_model=RestaurantDetailOut)
def get_restaurant(
    identifier: str,
    db: Session = Depends(get_db),
    user: Optional[User] = Depends(get_optional_user),
):
    stmt = (
        select(Restaurant)
        .options(
            selectinload(Restaurant.menu_categories)
            .selectinload(MenuCategory.items)
            .selectinload(MenuItem.option_groups)
            .selectinload(MenuItemOptionGroup.options),
            selectinload(Restaurant.reviews),
        )
    )
    if identifier.isdigit():
        stmt = stmt.where(Restaurant.id == int(identifier))
    else:
        stmt = stmt.where(Restaurant.slug == identifier)

    restaurant = db.execute(stmt).scalar_one_or_none()
    if not restaurant:
        raise HTTPException(status_code=404, detail="Restaurant not found.")

    fav_ids = _favorite_ids(db, user)
    featured = [
        MenuItemOut.model_validate(item)
        for cat in restaurant.menu_categories
        for item in cat.items
        if item.is_featured
    ]
    categories_out = [MenuCategoryOut.model_validate(cat) for cat in restaurant.menu_categories]
    reviews_out = [ReviewOut.model_validate(rev) for rev in restaurant.reviews]

    summary = _restaurant_to_summary(restaurant, fav_ids)
    return RestaurantDetailOut(
        **summary.model_dump(),
        phone=restaurant.phone,
        featured_items=featured,
        menu_categories=categories_out,
        reviews=reviews_out,
    )


# ---------- Reviews ----------
@app.post("/api/restaurants/{restaurant_id}/reviews", response_model=ReviewOut, status_code=status.HTTP_201_CREATED)
def add_review(
    restaurant_id: int,
    payload: ReviewCreate,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    restaurant = db.get(Restaurant, restaurant_id)
    if not restaurant:
        raise HTTPException(status_code=404, detail="Restaurant not found.")
    review = Review(
        restaurant_id=restaurant.id,
        user_id=user.id,
        author_name=user.name,
        rating=payload.rating,
        comment=payload.comment.strip(),
    )
    db.add(review)
    db.flush()

    total_count = restaurant.rating_count + 1
    new_avg = ((restaurant.rating * restaurant.rating_count) + payload.rating) / total_count
    restaurant.rating = round(new_avg, 1)
    restaurant.rating_count = total_count
    db.commit()
    db.refresh(review)
    return ReviewOut.model_validate(review)


# ---------- Favorites ----------
@app.get("/api/favorites", response_model=List[RestaurantSummaryOut])
def list_favorites(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    rows = (
        db.execute(
            select(Restaurant)
            .join(Favorite, Favorite.restaurant_id == Restaurant.id)
            .where(Favorite.user_id == user.id)
            .order_by(Favorite.created_at.desc())
        )
        .scalars()
        .all()
    )
    fav_ids = {r.id for r in rows}
    return [_restaurant_to_summary(r, fav_ids) for r in rows]


@app.post("/api/favorites/{restaurant_id}/toggle")
def toggle_favorite(
    restaurant_id: int,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    restaurant = db.get(Restaurant, restaurant_id)
    if not restaurant:
        raise HTTPException(status_code=404, detail="Restaurant not found.")
    existing = db.execute(
        select(Favorite).where(Favorite.user_id == user.id, Favorite.restaurant_id == restaurant_id)
    ).scalar_one_or_none()
    if existing:
        db.delete(existing)
        db.commit()
        return {"is_favorite": False, "restaurant_id": restaurant_id}
    db.add(Favorite(user_id=user.id, restaurant_id=restaurant_id))
    db.commit()
    return {"is_favorite": True, "restaurant_id": restaurant_id}


# ---------- Cart ----------
@app.get("/api/cart", response_model=CartOut)
def get_cart(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return _build_cart_response(db, user)


@app.post("/api/cart/items", response_model=CartOut)
def add_to_cart(
    payload: CartItemAddRequest,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    menu_item = db.get(MenuItem, payload.menu_item_id)
    if not menu_item:
        raise HTTPException(status_code=404, detail="Menu item not found.")

    existing_items = (
        db.execute(select(CartItem).where(CartItem.user_id == user.id)).scalars().all()
    )
    if existing_items and existing_items[0].restaurant_id != menu_item.restaurant_id:
        if not payload.replace_cart:
            other_rest = db.get(Restaurant, existing_items[0].restaurant_id)
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail={
                    "code": "DIFFERENT_RESTAURANT",
                    "message": f"Your cart has items from {other_rest.name if other_rest else 'another restaurant'}. Replace cart?",
                    "current_restaurant_name": other_rest.name if other_rest else "",
                },
            )
        for old in existing_items:
            db.delete(old)
        db.flush()

    options_list = [opt.model_dump() for opt in payload.selected_options]
    options_extra = sum(float(opt.price_delta) for opt in payload.selected_options)
    unit_price = _round2(menu_item.price + options_extra)

    # Merge identical line items
    for ci in existing_items:
        if (
            ci.restaurant_id == menu_item.restaurant_id
            and ci.menu_item_id == menu_item.id
            and (ci.selected_options or []) == options_list
            and (ci.special_instructions or "") == payload.special_instructions.strip()
        ):
            ci.quantity += payload.quantity
            db.commit()
            return _build_cart_response(db, user)

    db.add(
        CartItem(
            user_id=user.id,
            restaurant_id=menu_item.restaurant_id,
            menu_item_id=menu_item.id,
            quantity=payload.quantity,
            selected_options=options_list,
            special_instructions=payload.special_instructions.strip(),
            unit_price=unit_price,
        )
    )
    db.commit()
    return _build_cart_response(db, user)


@app.patch("/api/cart/items/{cart_item_id}", response_model=CartOut)
def update_cart_item(
    cart_item_id: int,
    payload: CartItemUpdateRequest,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    ci = db.execute(
        select(CartItem).where(CartItem.id == cart_item_id, CartItem.user_id == user.id)
    ).scalar_one_or_none()
    if not ci:
        raise HTTPException(status_code=404, detail="Cart item not found.")
    if payload.quantity <= 0:
        db.delete(ci)
    else:
        ci.quantity = payload.quantity
    db.commit()
    return _build_cart_response(db, user)


@app.delete("/api/cart/items/{cart_item_id}", response_model=CartOut)
def remove_cart_item(
    cart_item_id: int,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    ci = db.execute(
        select(CartItem).where(CartItem.id == cart_item_id, CartItem.user_id == user.id)
    ).scalar_one_or_none()
    if not ci:
        raise HTTPException(status_code=404, detail="Cart item not found.")
    db.delete(ci)
    db.commit()
    return _build_cart_response(db, user)


@app.delete("/api/cart", response_model=CartOut)
def clear_cart(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    db.query(CartItem).where(CartItem.user_id == user.id).delete()
    db.commit()
    return CartOut()


# ---------- Promo Codes ----------
@app.post("/api/promos/validate", response_model=PromoValidateResponse)
def validate_promo(payload: PromoValidateRequest, db: Session = Depends(get_db)):
    return _evaluate_promo(db, payload.code, payload.subtotal, payload.delivery_fee)


# ---------- Orders ----------
@app.get("/api/orders", response_model=List[OrderOut])
def list_orders(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    orders = (
        db.execute(
            select(Order)
            .where(Order.user_id == user.id)
            .options(selectinload(Order.items))
            .order_by(Order.created_at.desc())
        )
        .scalars()
        .all()
    )
    changed = False
    for order in orders:
        prev = order.status
        _compute_order_status(order)
        if order.status != prev:
            changed = True
    if changed:
        db.commit()
    return [OrderOut.model_validate(o) for o in orders]


@app.get("/api/orders/{order_id}", response_model=OrderOut)
def get_order(
    order_id: int,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    order = (
        db.execute(
            select(Order)
            .where(Order.id == order_id, Order.user_id == user.id)
            .options(selectinload(Order.items))
        )
        .scalar_one_or_none()
    )
    if not order:
        raise HTTPException(status_code=404, detail="Order not found.")
    prev = order.status
    _compute_order_status(order)
    if order.status != prev:
        db.commit()
        db.refresh(order)
    return OrderOut.model_validate(order)


@app.post("/api/orders", response_model=OrderOut, status_code=status.HTTP_201_CREATED)
def create_order(
    payload: OrderCreateRequest,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    cart = _build_cart_response(db, user)
    if not cart.items or not cart.restaurant_id:
        raise HTTPException(status_code=400, detail="Your cart is empty.")

    delivery_fee = 0.0 if payload.fulfillment_type == "pickup" else cart.delivery_fee
    discount = 0.0
    applied_promo = None
    if payload.promo_code:
        promo_res = _evaluate_promo(db, payload.promo_code, cart.subtotal, delivery_fee)
        if promo_res.valid:
            discount = promo_res.discount
            applied_promo = promo_res.code

    payment_summary = "Visa •••• 4242"
    if payload.payment_method_id:
        pm = db.execute(
            select(PaymentMethod).where(
                PaymentMethod.id == payload.payment_method_id,
                PaymentMethod.user_id == user.id,
            )
        ).scalar_one_or_none()
        if pm:
            payment_summary = f"{pm.brand} •••• {pm.last4}"

    tip = _round2(payload.tip)
    total = _round2(max(0.0, cart.subtotal + delivery_fee + cart.service_fee + cart.tax + tip - discount))

    order_number = _generate_order_number()
    while db.execute(select(Order.id).where(Order.order_number == order_number)).first():
        order_number = _generate_order_number()

    couriers = ["Alex R.", "Maya K.", "Liam S.", "Rohan P.", "Sofia M."]
    order = Order(
        order_number=order_number,
        user_id=user.id,
        restaurant_id=cart.restaurant_id,
        restaurant_name=cart.restaurant_name or "",
        restaurant_image=cart.restaurant_image or "",
        fulfillment_type=payload.fulfillment_type,
        status="confirmed",
        subtotal=cart.subtotal,
        delivery_fee=delivery_fee,
        service_fee=cart.service_fee,
        tax=cart.tax,
        tip=tip,
        discount=discount,
        total=total,
        promo_code=applied_promo,
        delivery_address=payload.delivery_address or "Pickup at store",
        delivery_instructions=payload.delivery_instructions.strip(),
        payment_summary=payment_summary,
        courier_name=random.choice(couriers),
        eta_minutes=26 if payload.fulfillment_type == "delivery" else 15,
    )
    db.add(order)
    db.flush()

    for ci in cart.items:
        db.add(
            OrderItem(
                order_id=order.id,
                menu_item_id=ci.menu_item_id,
                name=ci.name,
                image=ci.image,
                quantity=ci.quantity,
                unit_price=ci.unit_price,
                selected_options=ci.selected_options,
                special_instructions=ci.special_instructions,
            )
        )

    db.query(CartItem).where(CartItem.user_id == user.id).delete()
    db.commit()
    db.refresh(order)
    order = (
        db.execute(select(Order).where(Order.id == order.id).options(selectinload(Order.items)))
        .scalar_one()
    )
    return OrderOut.model_validate(order)


@app.post("/api/orders/{order_id}/reorder", response_model=CartOut)
def reorder(
    order_id: int,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    order = (
        db.execute(
            select(Order)
            .where(Order.id == order_id, Order.user_id == user.id)
            .options(selectinload(Order.items))
        )
        .scalar_one_or_none()
    )
    if not order or not order.restaurant_id:
        raise HTTPException(status_code=404, detail="Order not found.")

    db.query(CartItem).where(CartItem.user_id == user.id).delete()
    db.flush()

    for oi in order.items:
        menu_item = db.get(MenuItem, oi.menu_item_id) if oi.menu_item_id else None
        if not menu_item:
            menu_item = db.execute(
                select(MenuItem).where(
                    MenuItem.restaurant_id == order.restaurant_id,
                    MenuItem.name == oi.name,
                )
            ).scalar_one_or_none()
        if menu_item:
            db.add(
                CartItem(
                    user_id=user.id,
                    restaurant_id=order.restaurant_id,
                    menu_item_id=menu_item.id,
                    quantity=oi.quantity,
                    selected_options=oi.selected_options or [],
                    special_instructions=oi.special_instructions or "",
                    unit_price=oi.unit_price,
                )
            )
    db.commit()
    return _build_cart_response(db, user)
