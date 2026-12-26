from pathlib import Path
import streamlit as st

st.set_page_config(
    page_title="Food Ordering",
    page_icon="🍽️",
    layout="wide",
)
st.markdown(
    """
    <style>
    /* Keep Streamlit column rows horizontal on mobile */
    @media (max-width: 768px) {
        [data-testid="stHorizontalBlock"] {
            flex-direction: row !important;
            flex-wrap: nowrap !important;
            overflow-x: auto !important;
            gap: 0.5rem !important;
            -webkit-overflow-scrolling: touch;
        }
        [data-testid="stHorizontalBlock"] > [data-testid="column"] {
            min-width: 240px !important;
            flex: 0 0 auto !important;
        }
        .block-container {
            padding-left: 0.75rem !important;
            padding-right: 0.75rem !important;
            padding-top: 1rem !important;
        }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <style>
    /* Green Cart button (key="cart-button") */
    .st-key-cart-button button,
    [class*="st-key-cart-button"] button {
        background-color: #16a34a !important;
        color: #ffffff !important;
        border: none !important;
    }
    /* Different green shade (emerald) for all Add to Cart buttons */
[class*="st-key-add_"] button {
    background-color: #059669 !important;
    color: #ffffff !important;
    border: none !important;
}
[class*="st-key-add_"] button:hover {
    background-color: #047857 !important;
    color: #ffffff !important;
}

    .st-key-cart-button button:hover,
    [class*="st-key-cart-button"] button:hover {
        background-color: #15803d !important;
        color: #ffffff !important;
    }

    /* Outer number input box styling */
    [data-testid="stNumberInput"] > div > div {
        background-color: #f8fafc !important;
        border: 2px solid #0f172a !important;
        border-radius: 8px !important;
        overflow: hidden !important;
    }

    /* Numeric text box itself */
    [data-testid="stNumberInput"] input {
        background-color: #ffffff !important;
        color: #0f172a !important;
        font-weight: 700 !important;
        text-align: center !important;
    }

    /* Minus (-) button */
    [data-testid*="NumberInputStepDown"],
    [data-testid*="NumberInputStepDown"] button {
        background-color: #dc2626 !important;
        color: #ffffff !important;
        border: none !important;
    }
    [data-testid*="NumberInputStepDown"] svg,
    [data-testid*="NumberInputStepDown"] button svg {
        color: #ffffff !important;
        fill: #ffffff !important;
    }

    /* Plus (+) button */
    [data-testid*="NumberInputStepUp"],
    [data-testid*="NumberInputStepUp"] button {
        background-color: #16a34a !important;
        color: #ffffff !important;
        border: none !important;
    }
    [data-testid*="NumberInputStepUp"] svg,
    [data-testid*="NumberInputStepUp"] button svg {
        color: #ffffff !important;
        fill: #ffffff !important;
    }
    /* Hide Streamlit top header bar and deploy button */
[data-testid="stHeader"],
.stAppDeployButton {
  display: none !important;
}

/* Remove extra top padding left behind by the hidden header */
.stMainBlockContainer,
.block-container {
  padding-top: 1.5rem !important;
}

    </style>
    """,
    unsafe_allow_html=True,
)

with st.container():
    st.image("oo_test_ads.png", caption="SLOT 5 - ₹59,999", use_container_width=True)

col1, col2 = st.columns([6, 1], vertical_alignment="center")
with col1:
    st.title("🍽️ Food Ordering")

with col2:
    if st.button("🛒 Cart & Orders", width="stretch", key="cart-button"):
        st.switch_page("pages/cart.py")

MENU_ITEMS = [
    {"id": "biryani", "name": "Chicken Biryani", "price": 12.00, "image": "ooem.png"},
    {"id": "samosa", "name": "Crispy Samosa", "price": 4.50, "image": "ooem.png"},
    {"id": "kebab", "name": "Seekh Kebab", "price": 9.00, "image": "ooem.png"},
    {"id": "haleem", "name": "Spiced Haleem", "price": 8.50, "image": "ooem.png"},
    {"id": "falafel", "name": "Herb Falafel", "price": 6.00, "image": "ooem.png"},
    {"id": "kunafa", "name": "Cheese Kunafa", "price": 7.50, "image": "ooem.png"},
    {"id": "shawarma", "name": "Shawarma Wrap", "price": 8.00, "image": "ooem.png"},
    {"id": "lassi", "name": "Mango Lassi", "price": 4.00, "image": "ooem.png"},
]

if "cart" not in st.session_state:
    st.session_state.cart = {}

cols_per_row = 4  # Change to 5 for 5 columns

for start in range(0, len(MENU_ITEMS), cols_per_row):
    cols = st.columns(cols_per_row)
    row_items = MENU_ITEMS[start : start + cols_per_row]

    for col, item in zip(cols, row_items):
        qty_key = f"qty_{item['id']}"
        if qty_key not in st.session_state:
            st.session_state[qty_key] = 1

        with col:
            with st.container(border=True):
                img_path = Path(item["image"])
                if img_path.exists() or item["image"].startswith(("http://", "https://")):
                    st.image(item["image"], caption=item["name"], width="stretch")
                else:
                    st.info(f"Image not found: `{item['image']}`")

                st.markdown(f"**{item['name']}** — `${item['price']:.2f}`")

                st.number_input(
                    "Quantity",
                    min_value=0,
                    max_value=50,
                    step=1,
                    key=qty_key,
                )

                if st.button("Add to Cart", key=f"add_{item['id']}", width="stretch"):
                    selected_qty = int(st.session_state[qty_key])
                    current = st.session_state.cart.get(item["id"])
                    new_qty = (current["qty"] if current else 0) + selected_qty

                    st.session_state.cart[item["id"]] = {
                        "name": item["name"],
                        "price": item["price"],
                        "qty": new_qty,
                    }
                    st.toast(f"Added {selected_qty} × {item['name']} to cart",icon="✔️")

st.divider()
