import streamlit as st

st.set_page_config(
    page_title="Support Chatbot",
    page_icon="💬",
    layout="wide"
)

st.title("💬 MiniStore Support Chatbot")

st.write(
    "Ask questions about products, delivery, "
    "refunds, returns, payments, or orders."
)

# ---------------------------------------------------------
# Product Knowledge Base
# ---------------------------------------------------------
PRODUCTS = {
    "wireless bluetooth headphones": {
        "price": 2999,
        "category": "Electronics"
    },
    "smart fitness watch": {
        "price": 4999,
        "category": "Electronics"
    },
    "cotton casual t-shirt": {
        "price": 799,
        "category": "Fashion"
    },
    "leather wallet": {
        "price": 1299,
        "category": "Accessories"
    },
    "ceramic coffee mug": {
        "price": 399,
        "category": "Home"
    },
    "portable laptop stand": {
        "price": 1499,
        "category": "Office"
    }
}

# ---------------------------------------------------------
# Chat History
# ---------------------------------------------------------
if "messages" not in st.session_state:

    st.session_state.messages = [
        {
            "role": "assistant",
            "content":
            "Hello! I'm MiniStore Support. "
            "How can I help you today?"
        }
    ]

# Display Chat History
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.write(message["content"])

# ---------------------------------------------------------
# Rule-Based Chatbot Logic
# ---------------------------------------------------------
def get_response(user_input):

    query = user_input.lower()

    # Product Questions
    for product, info in PRODUCTS.items():

        if product in query:

            return (
                f"{product.title()} costs "
                f"₹{info['price']:,} and belongs to "
                f"our {info['category']} category."
            )

    # Delivery
    if any(word in query for word in
           ["delivery", "shipping"]):

        return (
            "Standard delivery takes 3–5 business "
            "days. Express delivery takes 1–2 days."
        )

    # Refunds
    if "refund" in query:

        return (
            "Refunds are processed within 5–7 "
            "business days after approval."
        )

    # Returns
    if "return" in query:

        return (
            "Products can be returned within "
            "30 days if unused and in their "
            "original packaging."
        )

    # Payments
    if any(word in query for word in
           ["payment", "pay", "upi", "card"]):

        return (
            "We accept UPI, debit cards, "
            "credit cards, net banking, "
            "and cash on delivery."
        )

    # Order Status
    if any(word in query for word in
           ["order", "status", "track"]):

        return (
            "Please provide your order ID to "
            "track your order status."
        )

    return (
        "I'm sorry, I didn't understand that. "
        "Please ask about products, delivery, "
        "refunds, returns, payments, or orders."
    )

# ---------------------------------------------------------
# User Input
# ---------------------------------------------------------
prompt = st.chat_input("Type your question...")

if prompt:

    # Save user message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    with st.chat_message("user"):
        st.write(prompt)

    # Generate response
    response = get_response(prompt)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": response
        }
    )

    with st.chat_message("assistant"):
        st.write(response)