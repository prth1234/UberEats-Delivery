from __future__ import annotations

from datetime import datetime, timedelta, timezone
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import (
    Address,
    Favorite,
    MenuCategory,
    MenuItem,
    MenuItemOption,
    MenuItemOptionGroup,
    Order,
    OrderItem,
    PaymentMethod,
    PromoCode,
    Restaurant,
    Review,
    User,
)
from app.security import hash_password


def _img(url: str) -> str:
    return url


RESTAURANT_SEED = [
    {
        "slug": "chick-fil-a",
        "name": "Chick-fil-A",
        "address": "3707 State St",
        "area": "HSR Layout, Bengaluru",
        "description": "Hand-breaded chicken sandwiches, golden waffle fries, and signature sauces crafted fresh every day.",
        "cover_image": "https://d1fd34dzzl09j.cloudfront.net/2023/07/Catering%20Lifestyle%20Image%20-%20Chick-fil-A%C2%AE%20Nuggets%20Tray%202%201_master-2.jpg",
        "hero_image": "https://tb-static.uber.com/prod/image-proc/processed_images/4c7252776091efae1198aef7d3922e89/c9252e6c6cd289c588c3381bc77b1dfc.jpeg",
        "rating": 4.8,
        "rating_count": 1540,
        "delivery_fee": 1.99,
        "eta_min": 18,
        "eta_max": 28,
        "price_tier": 1,
        "section": "Best Overall Rating",
        "cuisine_tags": ["Fast Food", "American", "Chicken", "Burgers"],
        "dietary_tags": ["Gluten-Free Options"],
        "promo_label": "$0 Delivery on $15+",
        "hours": "Open 6:30 AM – 10:00 PM",
        "phone": "+1 (555) 210-3707",
        "distance_miles": 1.1,
        "starting_price": 4.98,
        "categories": [
            {
                "name": "Meals & Entrées",
                "items": [
                    {
                        "name": "Chick-fil-A® Nuggets Meal",
                        "description": "Bite-sized pieces of boneless chicken breast, freshly breaded and pressure cooked, served with Waffle Potato Fries and a drink.",
                        "price": 12.29,
                        "image": "https://images.unsplash.com/photo-1562967914-608f82629710?w=700&q=80",
                        "calories": 690,
                        "is_featured": True,
                        "badge": "#1 most liked",
                        "option_groups": [
                            {"name": "Choose Count", "is_required": True, "max_select": 1, "options": [("8-count", 0.0), ("12-count", 2.5), ("30-count Party", 11.0)]},
                            {"name": "Dipping Sauce", "is_required": False, "max_select": 2, "options": [("Chick-fil-A Sauce", 0.0), ("Polynesian", 0.0), ("Honey Mustard", 0.0), ("Zesty Buffalo", 0.0)]},
                        ],
                    },
                    {
                        "name": "Spicy Chicken Deluxe Sandwich",
                        "description": "Boneless breast of chicken seasoned with a spicy blend of peppers, topped with Pepper Jack cheese, lettuce, and tomato on a toasted bun.",
                        "price": 9.45,
                        "image": "https://images.unsplash.com/photo-1606755962773-d324e0a13086?w=700&q=80",
                        "calories": 550,
                        "is_featured": True,
                        "is_spicy": True,
                        "badge": "#2 most liked",
                        "option_groups": [
                            {"name": "Cheese", "is_required": True, "max_select": 1, "options": [("Pepper Jack", 0.0), ("American", 0.0), ("Colby Jack", 0.0), ("No Cheese", 0.0)]},
                            {"name": "Add-ons", "is_required": False, "max_select": 3, "options": [("Extra Pickles", 0.0), ("Bacon Strips", 1.75), ("Avocado Lime Ranch", 0.75)]},
                        ],
                    },
                    {
                        "name": "Grilled Chicken Club",
                        "description": "Lemon-herb marinated grilled chicken breast with Colby Jack, applewood smoked bacon, lettuce, and tomato.",
                        "price": 10.29,
                        "image": "https://images.unsplash.com/photo-1550547660-d9450f859349?w=700&q=80",
                        "calories": 520,
                        "is_gluten_free": False,
                    },
                ],
            },
            {
                "name": "Salads & Sides",
                "items": [
                    {
                        "name": "Spicy Southwest Salad",
                        "description": "Sliced grilled spicy chicken over mixed greens with grape tomatoes, cheddar, black beans, roasted corn, and tortilla strips.",
                        "price": 11.55,
                        "image": "https://images.unsplash.com/photo-1512621776951-a57141f2eefd?w=700&q=80",
                        "calories": 450,
                        "is_featured": True,
                        "is_gluten_free": True,
                        "is_spicy": True,
                        "badge": "#3 most liked",
                    },
                    {
                        "name": "Waffle Potato Fries",
                        "description": "Crispy waffle-cut potatoes cooked in canola oil and sprinkled with sea salt.",
                        "price": 3.45,
                        "image": "https://images.unsplash.com/photo-1573080496219-bb080dd4f877?w=700&q=80",
                        "calories": 420,
                        "is_vegetarian": True,
                        "is_vegan": True,
                        "is_gluten_free": True,
                    },
                    {
                        "name": "Mac & Cheese",
                        "description": "Classic baked blend of Parmesan, Cheddar, and Romano cheeses.",
                        "price": 4.99,
                        "image": "https://images.unsplash.com/photo-1543339494-b4cd4f7ba686?w=700&q=80",
                        "calories": 450,
                        "is_vegetarian": True,
                    },
                ],
            },
            {
                "name": "Drinks & Treats",
                "items": [
                    {
                        "name": "Fresh-Squeezed Lemonade",
                        "description": "Classic blend of real lemon juice, cane sugar, and filtered water.",
                        "price": 2.99,
                        "image": "https://images.unsplash.com/photo-1621263764928-df1444c5e859?w=700&q=80",
                        "calories": 220,
                        "is_vegetarian": True,
                        "is_vegan": True,
                        "is_gluten_free": True,
                    },
                    {
                        "name": "Cookies & Cream Milkshake",
                        "description": "Hand-spun Icedream dessert with chocolate cookie crumbles, topped with whipped cream and a cherry.",
                        "price": 5.49,
                        "image": "https://images.unsplash.com/photo-1572490122747-3968b75cc699?w=700&q=80",
                        "calories": 630,
                        "is_vegetarian": True,
                    },
                ],
            },
        ],
        "reviews": [
            ("Gracie M.", 5, "Crispy every single time. The waffle fries arrived piping hot and the sauce ratio was perfection."),
            ("Arnaldo K.", 5, "Spicy Chicken Deluxe is unbeatable. Super fast delivery even on Friday night."),
            ("Maya R.", 4, "Southwest salad was super fresh and generous. Would love an option for extra tortilla strips."),
        ],
    },
    {
        "slug": "little-caesars",
        "name": "Little Caesars",
        "address": "842 Mission Ave",
        "area": "Indiranagar, Bengaluru",
        "description": "Hot-N-Ready classic pizzas, Detroit-style deep dish, and buttery Crazy Bread straight from the oven.",
        "cover_image": "https://tb-static.uber.com/prod/image-proc/processed_images/7ab1e30c2b1251dfed70a083a74a8da9/783282f6131ef2258e5bcd87c46aa87e.jpeg",
        "hero_image": "https://images.unsplash.com/photo-1513104890138-7c749659a591?w=1200&q=80",
        "rating": 4.6,
        "rating_count": 980,
        "delivery_fee": 0.99,
        "eta_min": 20,
        "eta_max": 32,
        "price_tier": 1,
        "section": "Best Overall Rating",
        "cuisine_tags": ["Pizza", "Italian", "Fast Food"],
        "dietary_tags": ["Vegetarian"],
        "promo_label": "Buy 1 Get 1 Crazy Bread",
        "hours": "Open 11:00 AM – 11:30 PM",
        "phone": "+1 (555) 334-0842",
        "distance_miles": 1.6,
        "starting_price": 6.99,
        "categories": [
            {
                "name": "Signature Pizzas",
                "items": [
                    {
                        "name": "ExtraMostBestest Pepperoni",
                        "description": "Large round pizza loaded with extra pepperoni and extra mozzarella, finished with our signature sauce.",
                        "price": 9.99,
                        "image": "https://images.unsplash.com/photo-1628840042765-356cda07504e?w=700&q=80",
                        "calories": 2200,
                        "is_featured": True,
                        "badge": "#1 bestseller",
                        "option_groups": [
                            {"name": "Crust Style", "is_required": True, "max_select": 1, "options": [("Classic Hand-Tossed", 0.0), ("Stuffed Crust", 2.5), ("Thin Crust", 0.0)]},
                            {"name": "Extra Toppings", "is_required": False, "max_select": 3, "options": [("Extra Mozzarella", 1.5), ("Jalapeños", 0.75), ("Mushrooms", 0.75), ("Black Olives", 0.75)]},
                        ],
                    },
                    {
                        "name": "Detroit-Style Deep Dish",
                        "description": "8-corner rectangular deep dish with caramelized crispy cheese edges and roasted tomato sauce.",
                        "price": 12.99,
                        "image": "https://images.unsplash.com/photo-1574071318508-1cdbab80d002?w=700&q=80",
                        "calories": 2580,
                        "is_featured": True,
                        "badge": "Fan favorite",
                    },
                    {
                        "name": "Veggie Supreme Pizza",
                        "description": "Green peppers, red onions, button mushrooms, black olives, and Italian seasoning over mozzarella.",
                        "price": 10.99,
                        "image": "https://images.unsplash.com/photo-1565299624946-b28f40a0ae38?w=700&q=80",
                        "calories": 1920,
                        "is_vegetarian": True,
                    },
                ],
            },
            {
                "name": "Sides & Wings",
                "items": [
                    {
                        "name": "Crazy Bread (8 pcs)",
                        "description": "Oven-baked breadsticks brushed with garlic butter and dusted with Parmesan, served with warm Crazy Sauce.",
                        "price": 4.99,
                        "image": "https://images.unsplash.com/photo-1619535860434-ba1d8fa12536?w=700&q=80",
                        "calories": 800,
                        "is_featured": True,
                        "is_vegetarian": True,
                    },
                    {
                        "name": "Buffalo Caesar Wings (8 pcs)",
                        "description": "Oven-roasted chicken wings tossed in tangy buffalo sauce with ranch dip.",
                        "price": 9.49,
                        "image": "https://images.unsplash.com/photo-1608039755401-742074f0548d?w=700&q=80",
                        "calories": 680,
                        "is_spicy": True,
                    },
                ],
            },
        ],
        "reviews": [
            ("Derek L.", 5, "That Detroit-style crust edge is unreal for the price. Best game-night order."),
            ("Priya S.", 4, "Veggie Supreme had super generous toppings and came warm in 22 minutes."),
        ],
    },
    {
        "slug": "burger-king",
        "name": "Burger King",
        "address": "1190 Koramangala 4th Block",
        "area": "Koramangala, Bengaluru",
        "description": "Home of the flame-grilled Whopper, crispy chicken sandwiches, onion rings, and loaded fries.",
        "cover_image": "https://b.zmtcdn.com/data/pictures/chains/5/61555/08c9ca1fa6ab9ac6aeafe2f4dcda1600_featured_v2.jpg",
        "hero_image": "https://images.unsplash.com/photo-1568901346375-23c9450c58cd?w=1200&q=80",
        "rating": 4.5,
        "rating_count": 1210,
        "delivery_fee": 2.49,
        "eta_min": 22,
        "eta_max": 35,
        "price_tier": 1,
        "section": "Best Overall Rating",
        "cuisine_tags": ["Burgers", "Fast Food", "American"],
        "dietary_tags": ["Vegan Options"],
        "promo_label": "20% Off Orders $20+",
        "hours": "Open 9:00 AM – 2:00 AM",
        "phone": "+1 (555) 480-1190",
        "distance_miles": 1.3,
        "starting_price": 3.93,
        "categories": [
            {
                "name": "Flame-Grilled Burgers",
                "items": [
                    {
                        "name": "Double Whopper Meal",
                        "description": "Two flame-grilled beef patties topped with tomatoes, crisp lettuce, mayo, pickles, and sliced white onions on a sesame bun.",
                        "price": 11.49,
                        "image": "https://images.unsplash.com/photo-1553979459-d2229ba7433b?w=700&q=80",
                        "calories": 900,
                        "is_featured": True,
                        "badge": "#1 most ordered",
                        "option_groups": [
                            {"name": "Meal Side", "is_required": True, "max_select": 1, "options": [("Classic Fries", 0.0), ("Onion Rings", 0.5), ("Half & Half", 0.75)]},
                            {"name": "Extras", "is_required": False, "max_select": 2, "options": [("American Cheese", 0.8), ("Smoked Bacon", 1.5), ("Extra Patty", 2.5)]},
                        ],
                    },
                    {
                        "name": "Impossible™ Whopper",
                        "description": "Plant-based flame-grilled patty with fresh lettuce, tomatoes, pickles, ketchup, and onions.",
                        "price": 8.99,
                        "image": "https://images.unsplash.com/photo-1520072959219-c595dc870360?w=700&q=80",
                        "calories": 630,
                        "is_featured": True,
                        "is_vegetarian": True,
                        "is_vegan": True,
                    },
                ],
            },
            {
                "name": "Sides & Shakes",
                "items": [
                    {
                        "name": "Crispy Onion Rings",
                        "description": "Golden, thick-cut battered onion rings served with Zesty Sauce.",
                        "price": 3.99,
                        "image": "https://images.unsplash.com/photo-1639024471283-03518883512d?w=700&q=80",
                        "calories": 410,
                        "is_vegetarian": True,
                    },
                    {
                        "name": "Oreo® Shake",
                        "description": "Creamy vanilla soft serve blended with real Oreo cookie pieces.",
                        "price": 4.79,
                        "image": "https://images.unsplash.com/photo-1577805947697-89e18249d767?w=700&q=80",
                        "calories": 670,
                        "is_vegetarian": True,
                    },
                ],
            },
        ],
        "reviews": [
            ("Sam T.", 5, "Impossible Whopper tastes genuinely flame-grilled. Quick late-night saver!"),
            ("Neha P.", 4, "Onion rings stayed surprisingly crunchy during delivery."),
        ],
    },
    {
        "slug": "los-gatos-wines",
        "name": "Los Gatos Wines & Market",
        "address": "2140 Santa Cruz Ave",
        "area": "Lavelle Road, Bengaluru",
        "description": "Curated boutique wines, artisanal cheese boards, charcuterie packs, and chilled craft beverages delivered in under 30 minutes.",
        "cover_image": "https://tb-static.uber.com/prod/image-proc/processed_images/93b92a84c894b74e38d2015b012c761f/e00617ce8176680d1c4c1a6fb65963e2.png",
        "hero_image": "https://images.unsplash.com/photo-1510812431401-41d2bd2722f3?w=1200&q=80",
        "rating": 4.9,
        "rating_count": 412,
        "delivery_fee": 3.49,
        "eta_min": 25,
        "eta_max": 38,
        "price_tier": 3,
        "section": "Best Overall Rating",
        "cuisine_tags": ["Wine & Spirits", "Groceries", "Nightlife"],
        "dietary_tags": ["Vegan Options", "Gluten-Free Options"],
        "promo_label": "Free Cheese Pairing on $45+",
        "hours": "Open 12:00 PM – 1:00 AM",
        "phone": "+1 (555) 700-2140",
        "distance_miles": 2.4,
        "starting_price": 14.99,
        "categories": [
            {
                "name": "Cellar Picks (21+)",
                "items": [
                    {
                        "name": "Napa Valley Cabernet Sauvignon",
                        "description": "Full-bodied red with notes of blackberry, cedar, and dark chocolate. 750ml bottle.",
                        "price": 24.99,
                        "image": "https://images.unsplash.com/photo-1586370434639-0fe43b2d32e6?w=700&q=80",
                        "is_featured": True,
                        "badge": "Sommelier pick",
                        "is_vegan": True,
                        "is_gluten_free": True,
                    },
                    {
                        "name": "Prosecco Superiore DOCG",
                        "description": "Crisp sparkling Italian white with fine bubbles, green apple, and pear notes. Chilled.",
                        "price": 19.99,
                        "image": "https://images.unsplash.com/photo-1547595628-c61a29f496f0?w=700&q=80",
                        "is_featured": True,
                        "is_vegetarian": True,
                        "is_gluten_free": True,
                    },
                ],
            },
            {
                "name": "Boards & Snacks",
                "items": [
                    {
                        "name": "Artisan Cheese & Olive Board",
                        "description": "Aged manchego, triple-cream brie, Castelvetrano olives, figs, and sourdough crisps.",
                        "price": 16.50,
                        "image": "https://images.unsplash.com/photo-1541529086526-db283c563270?w=700&q=80",
                        "is_featured": True,
                        "is_vegetarian": True,
                    },
                    {
                        "name": "Sparkling Blood Orange Mocktail (4-pack)",
                        "description": "Zero-proof botanical citrus aperitif lightly sweetened with organic agave.",
                        "price": 12.99,
                        "image": "https://images.unsplash.com/photo-1551024709-8f23befc6f87?w=700&q=80",
                        "is_vegetarian": True,
                        "is_vegan": True,
                        "is_gluten_free": True,
                    },
                ],
            },
        ],
        "reviews": [
            ("Elena V.", 5, "Delivered chilled right before guests arrived. The cheese board looked straight from a wine bar."),
            ("Jordan B.", 5, "Great non-alcoholic selection too! Will definitely order again."),
        ],
    },
    {
        "slug": "stay-home-date",
        "name": "Stay-Home Date Kitchen",
        "address": "18 Church St",
        "area": "MG Road, Bengaluru",
        "description": "Chef-crafted harvest bowls, wood-fired proteins, sushi plates, and healthy candle-lit dinner bundles.",
        "cover_image": "https://media-cdn.tripadvisor.com/media/photo-s/1c/2f/33/2d/healthy-bowl-frische.jpg",
        "hero_image": "https://images.unsplash.com/photo-1546069901-ba9599a7e63c?w=1200&q=80",
        "rating": 4.9,
        "rating_count": 620,
        "delivery_fee": 0.0,
        "eta_min": 15,
        "eta_max": 25,
        "price_tier": 2,
        "section": "Best Overall Rating",
        "cuisine_tags": ["Healthy", "Bowls", "Sushi", "Dining"],
        "dietary_tags": ["Vegan Options", "Vegetarian", "Gluten-Free Options"],
        "promo_label": "$0 Delivery Fee",
        "hours": "Open 11:00 AM – 11:00 PM",
        "phone": "+1 (555) 890-0018",
        "distance_miles": 0.9,
        "starting_price": 10.99,
        "categories": [
            {
                "name": "Harvest Bowls",
                "items": [
                    {
                        "name": "Avocado Citrus Salmon Bowl",
                        "description": "Seared wild salmon, warm forbidden rice, ripe avocado, charred corn, edamame, and sesame yuzu dressing.",
                        "price": 15.99,
                        "image": "https://images.unsplash.com/photo-1546069901-ba9599a7e63c?w=700&q=80",
                        "calories": 580,
                        "is_featured": True,
                        "is_gluten_free": True,
                        "badge": "#1 chef pick",
                        "option_groups": [
                            {"name": "Base", "is_required": True, "max_select": 1, "options": [("Forbidden Rice", 0.0), ("Organic Quinoa", 1.0), ("Baby Greens", 0.0)]},
                            {"name": "Dressing on Side", "is_required": False, "max_select": 2, "options": [("Sesame Yuzu", 0.0), ("Spicy Tahini", 0.5), ("Ginger Miso", 0.0)]},
                        ],
                    },
                    {
                        "name": "Mediterranean Falafel Bowl",
                        "description": "Crispy herb falafel, lemon hummus, cucumber tomato salad, pickled red onions, and warm pita.",
                        "price": 12.99,
                        "image": "https://images.unsplash.com/photo-1512621776951-a57141f2eefd?w=700&q=80",
                        "calories": 520,
                        "is_featured": True,
                        "is_vegetarian": True,
                        "is_vegan": True,
                    },
                ],
            },
            {
                "name": "Dinner for Two",
                "items": [
                    {
                        "name": "Chef's Date Night Box",
                        "description": "Two signature bowls, crispy truffle sweet potato fries, and two dark chocolate sea salt tarts.",
                        "price": 34.99,
                        "image": "https://images.unsplash.com/photo-1504674900247-0877df9cc836?w=700&q=80",
                        "calories": 1480,
                        "is_featured": True,
                        "badge": "Best value",
                    },
                ],
            },
        ],
        "reviews": [
            ("Riya C.", 5, "Packaging is gorgeous and the salmon bowl tastes like fine dining at home."),
            ("Liam H.", 5, "The Date Night Box is our Sunday ritual. Always fresh and on time."),
        ],
    },
    {
        "slug": "wendys",
        "name": "Wendy's",
        "address": "415 80 Feet Rd",
        "area": "Koramangala, Bengaluru",
        "description": "Fresh, never-frozen square beef patties, spicy nuggets, baked potatoes, and classic Frosty desserts.",
        "cover_image": "https://images.unsplash.com/photo-1594212699903-ec8a3eca50f5?w=800&q=80",
        "hero_image": "https://images.unsplash.com/photo-1571091718767-18b5b1457add?w=1200&q=80",
        "rating": 4.4,
        "rating_count": 870,
        "delivery_fee": 1.49,
        "eta_min": 20,
        "eta_max": 30,
        "price_tier": 1,
        "section": "Cheat day",
        "cuisine_tags": ["Burgers", "Fast Food", "American"],
        "dietary_tags": [],
        "promo_label": "Free Frosty on $12+",
        "hours": "Open 10:00 AM – 1:00 AM",
        "phone": "+1 (555) 602-0415",
        "distance_miles": 1.5,
        "starting_price": 3.99,
        "categories": [
            {
                "name": "Burgers",
                "items": [
                    {
                        "name": "Baconator Double",
                        "description": "Two half-pound square patties, American cheese, six strips of applewood smoked bacon, ketchup, and mayo.",
                        "price": 10.49,
                        "image": "https://images.unsplash.com/photo-1594212699903-ec8a3eca50f5?w=700&q=80",
                        "calories": 960,
                        "is_featured": True,
                        "badge": "Cheat day king",
                    },
                    {
                        "name": "Spicy Chicken Sandwich",
                        "description": "Juicy chicken breast marinated in fiery spices with crisp lettuce, tomato, and mayo.",
                        "price": 7.49,
                        "image": "https://images.unsplash.com/photo-1626645738196-c2a7c87a8f58?w=700&q=80",
                        "calories": 500,
                        "is_spicy": True,
                    },
                ],
            },
            {
                "name": "Frosty & Fries",
                "items": [
                    {
                        "name": "Chocolate Frosty (Large)",
                        "description": "Our iconic thick and creamy chocolate dessert made to dip with fries.",
                        "price": 3.49,
                        "image": "https://images.unsplash.com/photo-1563805042-7684c019e1cb?w=700&q=80",
                        "calories": 470,
                        "is_vegetarian": True,
                        "is_featured": True,
                    },
                    {
                        "name": "Loaded Baconator Fries",
                        "description": "Natural-cut sea salt fries topped with warm cheese sauce, shredded cheddar, and crispy bacon.",
                        "price": 4.99,
                        "image": "https://images.unsplash.com/photo-1585109649139-366815a0d713?w=700&q=80",
                        "calories": 540,
                    },
                ],
            },
        ],
        "reviews": [
            ("Noah W.", 5, "Baconator fries + Chocolate Frosty is literally unbeatable."),
        ],
    },
    {
        "slug": "the-meltdown",
        "name": "The Meltdown",
        "address": "77 Residency Rd",
        "area": "Ashok Nagar, Bengaluru",
        "description": "Over-the-top artisan grilled melts piled high with slow-cooked brisket, caramelized onions, and triple-cheese blends.",
        "cover_image": "https://images.unsplash.com/photo-1528735602780-2552fd46c7af?w=800&q=80",
        "hero_image": "https://images.unsplash.com/photo-1528735602780-2552fd46c7af?w=1200&q=80",
        "rating": 4.7,
        "rating_count": 530,
        "delivery_fee": 2.99,
        "eta_min": 24,
        "eta_max": 36,
        "price_tier": 2,
        "section": "Cheat day",
        "cuisine_tags": ["Sandwiches", "American", "Comfort Food"],
        "dietary_tags": ["Vegetarian"],
        "promo_label": "$4 Off First Melt",
        "hours": "Open 11:30 AM – 12:30 AM",
        "phone": "+1 (555) 774-0077",
        "distance_miles": 1.8,
        "starting_price": 8.99,
        "categories": [
            {
                "name": "Signature Melts",
                "items": [
                    {
                        "name": "Giddy Up Melt",
                        "description": "Slow-smoked beef brisket, burnt ends, melted white cheddar, and BBQ sauce on toasted artisan bread.",
                        "price": 13.49,
                        "image": "https://images.unsplash.com/photo-1528735602780-2552fd46c7af?w=700&q=80",
                        "calories": 890,
                        "is_featured": True,
                        "badge": "#1 most liked",
                    },
                    {
                        "name": "Truffle Mushroom Grilled Cheese",
                        "description": "Roasted wild mushrooms, Gruyère, aged provolone, and black truffle oil on sourdough.",
                        "price": 11.49,
                        "image": "https://images.unsplash.com/photo-1475090169767-40ed8d18f67d?w=700&q=80",
                        "calories": 670,
                        "is_vegetarian": True,
                        "is_featured": True,
                    },
                ],
            },
            {
                "name": "Soups & Dips",
                "items": [
                    {
                        "name": "Roasted Tomato Basil Soup",
                        "description": "Velvety slow-roasted tomato soup topped with garlic herb croutons and cream.",
                        "price": 5.99,
                        "image": "https://images.unsplash.com/photo-1547592166-23ac45744acd?w=700&q=80",
                        "calories": 280,
                        "is_vegetarian": True,
                    },
                ],
            },
        ],
        "reviews": [
            ("Hannah D.", 5, "That cheese pull on the Truffle Mushroom Melt is genuinely art."),
            ("Omar A.", 5, "Brisket was tender and smoky. Best comfort food on the app."),
        ],
    },
    {
        "slug": "pizza-hut",
        "name": "Pizza Hut",
        "address": "1520 100 Feet Rd",
        "area": "Indiranagar, Bengaluru",
        "description": "Original Pan Pizza, crispy thin crust, stuffed crust favorites, and sizzling pasta bakes.",
        "cover_image": "https://images.unsplash.com/photo-1565299624946-b28f40a0ae38?w=800&q=80",
        "hero_image": "https://images.unsplash.com/photo-1590947132387-155cc02f3212?w=1200&q=80",
        "rating": 4.5,
        "rating_count": 1340,
        "delivery_fee": 1.99,
        "eta_min": 25,
        "eta_max": 38,
        "price_tier": 2,
        "section": "Cheat day",
        "cuisine_tags": ["Pizza", "Italian", "Pasta"],
        "dietary_tags": ["Vegetarian"],
        "promo_label": "Save 25% on Bundles",
        "hours": "Open 11:00 AM – 1:00 AM",
        "phone": "+1 (555) 901-1520",
        "distance_miles": 1.7,
        "starting_price": 10.99,
        "categories": [
            {
                "name": "Pan Pizzas",
                "items": [
                    {
                        "name": "Meat Lover's Stuffed Crust",
                        "description": "Pepperoni, Italian sausage, ham, bacon, and beef on our legendary cheese-stuffed crust.",
                        "price": 15.99,
                        "image": "https://images.unsplash.com/photo-1593560708920-61dd98c46a4e?w=700&q=80",
                        "calories": 2400,
                        "is_featured": True,
                        "badge": "#1 most ordered",
                    },
                    {
                        "name": "Margherita Pan Classic",
                        "description": "San Marzano-style tomato sauce, fresh mozzarella pearls, basil leaves, and olive oil.",
                        "price": 12.49,
                        "image": "https://images.unsplash.com/photo-1574071318508-1cdbab80d002?w=700&q=80",
                        "calories": 1820,
                        "is_vegetarian": True,
                        "is_featured": True,
                    },
                ],
            },
            {
                "name": "Pasta & Desserts",
                "items": [
                    {
                        "name": "Tuscani Chicken Alfredo",
                        "description": "Rotini pasta baked with creamy Alfredo sauce, seasoned chicken, and bubbly mozzarella.",
                        "price": 10.99,
                        "image": "https://images.unsplash.com/photo-1645112411341-6c4fd023714a?w=700&q=80",
                        "calories": 960,
                    },
                    {
                        "name": "Warm Hershey's Cookie",
                        "description": "Freshly baked 8-inch chocolate chip cookie cut into eight gooey slices.",
                        "price": 7.49,
                        "image": "https://images.unsplash.com/photo-1499636136210-6f4ee915583e?w=700&q=80",
                        "calories": 1240,
                        "is_vegetarian": True,
                    },
                ],
            },
        ],
        "reviews": [
            ("Kiran V.", 5, "Stuffed crust arrived steaming hot and the Alfredo pasta is underrated."),
        ],
    },
    {
        "slug": "subway",
        "name": "Subway",
        "address": "604 Outer Ring Rd",
        "area": "Bellandur, Bengaluru",
        "description": "Custom-built footlong subs, toasted ciabatta melts, protein bowls, and fresh-baked cookies.",
        "cover_image": "https://images.unsplash.com/photo-1509722747041-616f39b57569?w=800&q=80",
        "hero_image": "https://images.unsplash.com/photo-1509722747041-616f39b57569?w=1200&q=80",
        "rating": 4.4,
        "rating_count": 760,
        "delivery_fee": 0.99,
        "eta_min": 15,
        "eta_max": 25,
        "price_tier": 1,
        "section": "Cheat day",
        "cuisine_tags": ["Sandwiches", "Healthy", "Salads"],
        "dietary_tags": ["Vegetarian", "Vegan Options"],
        "promo_label": "$2 Off Footlongs",
        "hours": "Open 8:00 AM – 11:00 PM",
        "phone": "+1 (555) 211-0604",
        "distance_miles": 1.2,
        "starting_price": 6.49,
        "categories": [
            {
                "name": "Signature Footlongs",
                "items": [
                    {
                        "name": "Italian B.M.T.® Footlong",
                        "description": "Genoa salami, spicy pepperoni, and Black Forest ham layered with your choice of veggies and sauces.",
                        "price": 10.99,
                        "image": "https://images.unsplash.com/photo-1509722747041-616f39b57569?w=700&q=80",
                        "calories": 760,
                        "is_featured": True,
                        "option_groups": [
                            {"name": "Bread", "is_required": True, "max_select": 1, "options": [("Italian Herbs & Cheese", 0.0), ("Multigrain Wheat", 0.0), ("Artisan Italian", 0.0)]},
                            {"name": "Sauce", "is_required": False, "max_select": 2, "options": [("Baja Chipotle", 0.0), ("Honey Mustard", 0.0), ("Sweet Onion Teriyaki", 0.0), ("Olive Oil & Vinegar", 0.0)]},
                        ],
                    },
                    {
                        "name": "Veggie Delite® Wrap",
                        "description": "Spinach wrap stuffed with smashed avocado, lettuce, cucumber, peppers, olives, and chipotle mayo.",
                        "price": 7.99,
                        "image": "https://images.unsplash.com/photo-1626700051175-6818013e1d4f?w=700&q=80",
                        "calories": 420,
                        "is_vegetarian": True,
                        "is_featured": True,
                    },
                ],
            },
        ],
        "reviews": [
            ("Vikram S.", 4, "Super crisp veggies and toasted just right on Italian Herbs & Cheese."),
        ],
    },
    {
        "slug": "baskin-robbins",
        "name": "Baskin-Robbins",
        "address": "312 12th Main Rd",
        "area": "Indiranagar, Bengaluru",
        "description": "31 iconic ice cream flavors, hand-packed quarts, sundae cups, and celebration ice cream cakes.",
        "cover_image": "https://images.unsplash.com/photo-1563805042-7684c019e1cb?w=800&q=80",
        "hero_image": "https://images.unsplash.com/photo-1501443762994-82bd5dace89a?w=1200&q=80",
        "rating": 4.8,
        "rating_count": 690,
        "delivery_fee": 1.49,
        "eta_min": 18,
        "eta_max": 28,
        "price_tier": 1,
        "section": "Frozen desserts",
        "cuisine_tags": ["Desserts", "Ice Cream", "Snacks"],
        "dietary_tags": ["Vegetarian", "Gluten-Free Options"],
        "promo_label": "Free Topping Upgrade",
        "hours": "Open 12:00 PM – 1:30 AM",
        "phone": "+1 (555) 451-0312",
        "distance_miles": 0.8,
        "starting_price": 3.98,
        "categories": [
            {
                "name": "Scoops & Quarts",
                "items": [
                    {
                        "name": "Pralines 'n Cream Double Scoop",
                        "description": "Vanilla ice cream swirled with caramel ribbon and sugar-coated praline pecans.",
                        "price": 5.99,
                        "image": "https://images.unsplash.com/photo-1563805042-7684c019e1cb?w=700&q=80",
                        "calories": 480,
                        "is_featured": True,
                        "is_vegetarian": True,
                        "is_gluten_free": True,
                        "badge": "#1 most liked",
                        "option_groups": [
                            {"name": "Served In", "is_required": True, "max_select": 1, "options": [("Cup", 0.0), ("Fresh Waffle Cone", 1.25), ("Insulated Pint", 4.0)]},
                        ],
                    },
                    {
                        "name": "Mint Chocolate Chip Pint",
                        "description": "Cool mint ice cream packed with semisweet chocolate chips in an insulated take-home pint.",
                        "price": 8.49,
                        "image": "https://images.unsplash.com/photo-1501443762994-82bd5dace89a?w=700&q=80",
                        "calories": 960,
                        "is_vegetarian": True,
                        "is_featured": True,
                    },
                    {
                        "name": "Hot Fudge Brownie Sundae",
                        "description": "Warm double-fudge brownie topped with vanilla bean ice cream, hot fudge, whipped cream, and chopped almonds.",
                        "price": 7.99,
                        "image": "https://images.unsplash.com/photo-1551024506-0bccd828d307?w=700&q=80",
                        "calories": 710,
                        "is_vegetarian": True,
                    },
                ],
            },
        ],
        "reviews": [
            ("Ananya R.", 5, "Packed with dry ice so it arrived completely frozen! Pralines 'n Cream forever."),
        ],
    },
    {
        "slug": "polar-bear",
        "name": "Polar Bear Ice Cream Sundaes",
        "address": "95 27th Main Rd",
        "area": "HSR Layout, Bengaluru",
        "description": "Signature Death By Chocolate sundaes, waffle boats, thick fruit shakes, and midnight dessert cravings.",
        "cover_image": "https://images.unsplash.com/photo-1488900128323-21503983a07e?w=800&q=80",
        "hero_image": "https://images.unsplash.com/photo-1488900128323-21503983a07e?w=1200&q=80",
        "rating": 4.7,
        "rating_count": 820,
        "delivery_fee": 0.99,
        "eta_min": 14,
        "eta_max": 22,
        "price_tier": 1,
        "section": "Frozen desserts",
        "cuisine_tags": ["Desserts", "Ice Cream", "Nightlife"],
        "dietary_tags": ["Vegetarian"],
        "promo_label": "15% Off Midnight Sundaes",
        "hours": "Open 11:00 AM – 2:30 AM",
        "phone": "+1 (555) 882-0095",
        "distance_miles": 0.6,
        "starting_price": 3.93,
        "categories": [
            {
                "name": "Iconic Sundaes",
                "items": [
                    {
                        "name": "Death By Chocolate (DBC)",
                        "description": "Layers of warm chocolate cake, vanilla ice cream, rich hot fudge, roasted cashews, and a cherry on top.",
                        "price": 6.99,
                        "image": "https://images.unsplash.com/photo-1551024506-0bccd828d307?w=700&q=80",
                        "calories": 820,
                        "is_featured": True,
                        "is_vegetarian": True,
                        "badge": "Legend",
                    },
                    {
                        "name": "Mango Sorbet Waffle Bowl",
                        "description": "Alphonso mango sorbet paired with fresh mango compote and pistachio crunch.",
                        "price": 5.49,
                        "image": "https://images.unsplash.com/photo-1488900128323-21503983a07e?w=700&q=80",
                        "calories": 380,
                        "is_vegetarian": True,
                        "is_vegan": True,
                        "is_featured": True,
                    },
                ],
            },
        ],
        "reviews": [
            ("Siddharth M.", 5, "DBC at 1 AM after coding is pure happiness."),
        ],
    },
    {
        "slug": "pie-world",
        "name": "Pie World Bakery",
        "address": "401 Brigade Rd",
        "area": "Ashok Nagar, Bengaluru",
        "description": "Small-batch butter-crust pies, New York cheesecakes, salted caramel tarts, and artisan gelatos.",
        "cover_image": "https://images.unsplash.com/photo-1535920527002-b35e96722eb9?w=800&q=80",
        "hero_image": "https://images.unsplash.com/photo-1535920527002-b35e96722eb9?w=1200&q=80",
        "rating": 4.9,
        "rating_count": 340,
        "delivery_fee": 2.49,
        "eta_min": 22,
        "eta_max": 34,
        "price_tier": 2,
        "section": "Frozen desserts",
        "cuisine_tags": ["Desserts", "Bakery", "Coffee"],
        "dietary_tags": ["Vegetarian"],
        "promo_label": "Free Espresso With Slice",
        "hours": "Open 9:00 AM – 11:00 PM",
        "phone": "+1 (555) 318-0401",
        "distance_miles": 1.9,
        "starting_price": 5.99,
        "categories": [
            {
                "name": "Fresh Baked Pies",
                "items": [
                    {
                        "name": "Wild Blueberry Lattice Pie",
                        "description": "Flaky all-butter lattice crust overflowing with wild blueberries and lemon zest.",
                        "price": 6.49,
                        "image": "https://images.unsplash.com/photo-1535920527002-b35e96722eb9?w=700&q=80",
                        "calories": 410,
                        "is_featured": True,
                        "is_vegetarian": True,
                        "badge": "Top rated",
                    },
                    {
                        "name": "Salted Caramel Apple Pie à la Mode",
                        "description": "Honeycrisp apples spiced with cinnamon, topped with salted caramel and vanilla bean gelato.",
                        "price": 7.99,
                        "image": "https://images.unsplash.com/photo-1568571780765-9276ac8b75a2?w=700&q=80",
                        "calories": 560,
                        "is_vegetarian": True,
                        "is_featured": True,
                    },
                ],
            },
        ],
        "reviews": [
            ("Claire D.", 5, "That flaky butter crust tastes homemade. Blueberry pie is 10/10."),
        ],
    },
]

PROMO_SEED = [
    {
        "code": "WELCOME20",
        "description": "20% off your order (up to $10)",
        "discount_type": "percent",
        "discount_value": 20.0,
        "min_order": 10.0,
        "max_discount": 10.0,
    },
    {
        "code": "FREEDEL",
        "description": "Free delivery on orders over $12",
        "discount_type": "free_delivery",
        "discount_value": 0.0,
        "min_order": 12.0,
        "max_discount": None,
    },
    {
        "code": "SAVE5",
        "description": "$5 off orders of $20 or more",
        "discount_type": "flat",
        "discount_value": 5.0,
        "min_order": 20.0,
        "max_discount": 5.0,
    },
]


def seed_database(db: Session) -> None:
    existing_restaurants = db.execute(select(Restaurant.id).limit(1)).first()
    if not existing_restaurants:
        for r_data in RESTAURANT_SEED:
            categories_data = r_data["categories"]
            reviews_data = r_data["reviews"]
            restaurant = Restaurant(
                slug=r_data["slug"],
                name=r_data["name"],
                address=r_data["address"],
                area=r_data["area"],
                description=r_data["description"],
                cover_image=r_data["cover_image"],
                hero_image=r_data["hero_image"],
                rating=r_data["rating"],
                rating_count=r_data["rating_count"],
                delivery_fee=r_data["delivery_fee"],
                eta_min=r_data["eta_min"],
                eta_max=r_data["eta_max"],
                price_tier=r_data["price_tier"],
                section=r_data["section"],
                cuisine_tags=r_data["cuisine_tags"],
                dietary_tags=r_data["dietary_tags"],
                promo_label=r_data.get("promo_label"),
                hours=r_data["hours"],
                phone=r_data["phone"],
                distance_miles=r_data["distance_miles"],
                starting_price=r_data["starting_price"],
            )
            db.add(restaurant)
            db.flush()

            for c_idx, c_data in enumerate(categories_data):
                category = MenuCategory(
                    restaurant_id=restaurant.id,
                    name=c_data["name"],
                    sort_order=c_idx,
                )
                db.add(category)
                db.flush()

                for i_idx, i_data in enumerate(c_data["items"]):
                    item = MenuItem(
                        restaurant_id=restaurant.id,
                        category_id=category.id,
                        name=i_data["name"],
                        description=i_data.get("description", ""),
                        price=i_data["price"],
                        image=i_data.get("image", restaurant.cover_image),
                        calories=i_data.get("calories"),
                        is_featured=i_data.get("is_featured", False),
                        badge=i_data.get("badge"),
                        is_vegetarian=i_data.get("is_vegetarian", False),
                        is_vegan=i_data.get("is_vegan", False),
                        is_gluten_free=i_data.get("is_gluten_free", False),
                        is_spicy=i_data.get("is_spicy", False),
                        sort_order=i_idx,
                    )
                    db.add(item)
                    db.flush()

                    for g_data in i_data.get("option_groups", []):
                        group = MenuItemOptionGroup(
                            menu_item_id=item.id,
                            name=g_data["name"],
                            is_required=g_data.get("is_required", False),
                            max_select=g_data.get("max_select", 1),
                        )
                        db.add(group)
                        db.flush()
                        for opt_name, delta in g_data.get("options", []):
                            db.add(
                                MenuItemOption(
                                    group_id=group.id,
                                    name=opt_name,
                                    price_delta=delta,
                                )
                            )

            now = datetime.now(timezone.utc)
            for idx, (author, rating, comment) in enumerate(reviews_data):
                db.add(
                    Review(
                        restaurant_id=restaurant.id,
                        author_name=author,
                        rating=rating,
                        comment=comment,
                        created_at=now - timedelta(days=(idx + 1) * 4),
                    )
                )

    for p_data in PROMO_SEED:
        exists = db.execute(select(PromoCode).where(PromoCode.code == p_data["code"])).scalar_one_or_none()
        if not exists:
            db.add(PromoCode(**p_data))

    demo_user = db.execute(select(User).where(User.email == "demo@ubereats.com")).scalar_one_or_none()
    if not demo_user:
        demo_user = User(
            email="demo@ubereats.com",
            name="Parth Singh",
            phone="+91 98765 43210",
            password_hash=hash_password("Demo@1234"),
            provider="email",
            avatar_url="https://api.dicebear.com/9.x/initials/svg?seed=Parth+Singh&backgroundColor=06c167",
        )
        db.add(demo_user)
        db.flush()

        db.add(
            Address(
                user_id=demo_user.id,
                label="Home",
                street="24, 14th Main Rd, Sector 7",
                area="HSR Layout",
                city="Bengaluru",
                postal_code="560102",
                instructions="Leave at the front desk.",
                is_default=True,
            )
        )
        db.add(
            Address(
                user_id=demo_user.id,
                label="Work",
                street="100 Feet Rd, HAL 2nd Stage",
                area="Indiranagar",
                city="Bengaluru",
                postal_code="560038",
                instructions="Call on arrival.",
                is_default=False,
            )
        )
        db.add(
            PaymentMethod(
                user_id=demo_user.id,
                brand="Visa",
                last4="4242",
                exp_month=9,
                exp_year=2029,
                holder_name="Parth Singh",
                is_default=True,
            )
        )
        db.add(
            PaymentMethod(
                user_id=demo_user.id,
                brand="Mastercard",
                last4="8899",
                exp_month=4,
                exp_year=2028,
                holder_name="Parth Singh",
                is_default=False,
            )
        )

        # Add a sample past order and favorite
        first_rest = db.execute(select(Restaurant).where(Restaurant.slug == "stay-home-date")).scalar_one_or_none()
        if first_rest:
            db.add(Favorite(user_id=demo_user.id, restaurant_id=first_rest.id))
            past_order = Order(
                order_number="UE-2026-1042",
                user_id=demo_user.id,
                restaurant_id=first_rest.id,
                restaurant_name=first_rest.name,
                restaurant_image=first_rest.cover_image,
                fulfillment_type="delivery",
                status="delivered",
                subtotal=28.98,
                delivery_fee=0.0,
                service_fee=2.90,
                tax=2.32,
                tip=4.00,
                discount=5.00,
                total=33.20,
                promo_code="SAVE5",
                delivery_address="24, 14th Main Rd, Sector 7, HSR Layout, Bengaluru",
                payment_summary="Visa •••• 4242",
                courier_name="Rohan K.",
                eta_minutes=0,
                created_at=datetime.now(timezone.utc) - timedelta(days=3),
                updated_at=datetime.now(timezone.utc) - timedelta(days=3),
            )
            db.add(past_order)
            db.flush()
            db.add(
                OrderItem(
                    order_id=past_order.id,
                    name="Avocado Citrus Salmon Bowl",
                    image="https://images.unsplash.com/photo-1546069901-ba9599a7e63c?w=700&q=80",
                    quantity=1,
                    unit_price=15.99,
                    selected_options=[{"group_name": "Base", "option_name": "Forbidden Rice", "price_delta": 0.0}],
                )
            )
            db.add(
                OrderItem(
                    order_id=past_order.id,
                    name="Mediterranean Falafel Bowl",
                    image="https://images.unsplash.com/photo-1512621776951-a57141f2eefd?w=700&q=80",
                    quantity=1,
                    unit_price=12.99,
                    selected_options=[],
                )
            )

    db.commit()
