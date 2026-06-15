import streamlit as st

# ---------------------------------------------------------
# Page Configuration
# ---------------------------------------------------------
st.set_page_config(
    page_title="MiniStore",
    page_icon="🛍️",
    layout="wide"
)

# ---------------------------------------------------------
# Product Data (Shared with chatbot)
# ---------------------------------------------------------
PRODUCTS = [
    {
        "name": "Wireless Bluetooth Headphones",
        "price": 2999,
        "description": "Premium over-ear headphones with noise cancellation.",
        "category": "Electronics"
    },
    {
        "name": "Smart Fitness Watch",
        "price": 4999,
        "description": "Track workouts, heart rate, and sleep patterns.",
        "category": "Electronics"
    },
    {
        "name": "Cotton Casual T-Shirt",
        "price": 799,
        "description": "Comfortable and stylish everyday wear.",
        "category": "Fashion"
    },
    {
        "name": "Leather Wallet",
        "price": 1299,
        "description": "Elegant genuine leather wallet.",
        "category": "Accessories"
    },
    {
        "name": "Ceramic Coffee Mug",
        "price": 399,
        "description": "Minimalist mug for coffee lovers.",
        "category": "Home"
    },
    {
        "name": "Portable Laptop Stand",
        "price": 1499,
        "description": "Ergonomic aluminum laptop stand.",
        "category": "Office"
    }
]

# ---------------------------------------------------------
# Session State Initialization
# ---------------------------------------------------------
if "cart" not in st.session_state:
    st.session_state.cart = []

# ---------------------------------------------------------
# Custom CSS
# ---------------------------------------------------------
st.markdown("""
<style>
.stApp {
    background-color: #f5f7fa;
}

.hero {
    background: linear-gradient(135deg,#4F46E5,#7C3AED);
    color: white;
    padding: 40px;
    border-radius: 20px;
    text-align: center;
    margin-bottom: 30px;
}

.product-card {
    background: white;
    padding: 20px;
    border-radius: 15px;
    box-shadow: 0 4px 12px rgba(0,0,0,0.1);
    margin-bottom: 20px;
    height: 320px;
}

.price {
    color: green;
    font-size: 24px;
    font-weight: bold;
}

/* Floating Support Button */
.support-btn {
    position: fixed;
    bottom: 25px;
    right: 25px;
    background-color: #4F46E5;
    color: white;
    padding: 15px 20px;
    border-radius: 50px;
    text-decoration: none;
    font-weight: bold;
    box-shadow: 0 4px 12px rgba(0,0,0,0.3);
    z-index: 999;
}

.support-btn:hover {
    background-color: #3730A3;
}
</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------------
# Sidebar
# ---------------------------------------------------------
st.sidebar.title("🛒 MiniStore")

categories = ["All"] + sorted(
    list(set(p["category"] for p in PRODUCTS))
)

selected_category = st.sidebar.selectbox(
    "Categories",
    categories
)

st.sidebar.markdown("---")
st.sidebar.subheader("Shopping Cart")

cart_count = len(st.session_state.cart)
cart_total = sum(item["price"] for item in st.session_state.cart)

st.sidebar.write(f"Items: {cart_count}")
st.sidebar.write(f"Total: ₹{cart_total:,}")

# ---------------------------------------------------------
# Hero Section
# ---------------------------------------------------------
st.markdown("""
<div class="hero">
    <h1>🛍️ Welcome to MiniStore</h1>
    <p>Your one-stop destination for amazing products.</p>
</div>
""", unsafe_allow_html=True)

st.header("Featured Products")

# Filter Products
if selected_category == "All":
    filtered_products = PRODUCTS
else:
    filtered_products = [
        p for p in PRODUCTS
        if p["category"] == selected_category
    ]

# ---------------------------------------------------------
# Product Display
# ---------------------------------------------------------
for i in range(0, len(filtered_products), 3):

    cols = st.columns(3)

    for col, product in zip(cols, filtered_products[i:i+3]):

        with col:

            st.markdown(f"""
            <div class="product-card">
                <h4>{product['name']}</h4>
                <p><b>{product['category']}</b></p>
                <p>{product['description']}</p>
                <div class="price">
                    ₹{product['price']:,}
                </div>
            </div>
            """, unsafe_allow_html=True)

            if st.button(
                "Add to Cart",
                key=product["name"]
            ):
                st.session_state.cart.append(product)
                st.success("Added to cart!")

# ---------------------------------------------------------
# Floating Support Button
# ---------------------------------------------------------
st.markdown("""
<a class="support-btn"
href="/Support_Chatbot"
target="_self">
💬 Support
</a>
""", unsafe_allow_html=True)