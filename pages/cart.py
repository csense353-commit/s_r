import json
from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components


st.set_page_config(
    page_title="Cart & Orders",
    page_icon="🛒",
    layout="wide",
)

ORDERS_FILE = Path("orders.json")

import random

_rng = random.SystemRandom()


def generate_six_digit_otp() -> str:
    return f"{_rng.randint(100000, 999999):06d}"

def normalize_mobile(raw_mobile: str | None) -> str:
    digits = "".join(ch for ch in str(raw_mobile or "") if ch.isdigit())
    return digits if len(digits) == 10 else ""

def load_customer_orders(mobile: str) -> list[dict]:
    """Load orders.json only when a valid 10-digit customer mobile is known."""
    clean_mobile = normalize_mobile(mobile)
    if not clean_mobile or not ORDERS_FILE.exists():
        return []

    try:
        data = json.loads(ORDERS_FILE.read_text(encoding="utf-8"))
        if not isinstance(data, list):
            return []
    except (json.JSONDecodeError, OSError):
        return []

    return [
        order
        for order in data
        if normalize_mobile(order.get("mobile")) == clean_mobile
    ]

def load_orders() -> list[dict]:
    if not ORDERS_FILE.exists():
        return []
    try:
        data = json.loads(ORDERS_FILE.read_text(encoding="utf-8"))
        return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        return []

def save_orders(orders: list[dict]) -> None:
    ORDERS_FILE.write_text(json.dumps(orders, indent=2), encoding="utf-8")

def next_order_id(orders: list[dict]) -> int:
    if not orders:
        return 1
    max_id = max(int(order.get("unique_id", 0)) for order in orders)
    return max_id + 1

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
    .st-key-back_to_menu_btn button,
    [class*="st-key-back_to_menu_btn"] button {
        background-color: #16a34a !important;
        color: #ffffff !important;
        border: none !important;
    }
    .st-key-back_to_menu_btn button:hover,
    [class*="st-key-back_to_menu_btn"] button:hover {
        background-color: #15803d !important;
        color: #ffffff !important;
    }

    .st-key-place_order_btn button,
    [class*="st-key-place_order_btn"] button {
        background-color: #059669 !important;
        color: #ffffff !important;
        border: none !important;
    }
    .st-key-place_order_btn button:hover,
    [class*="st-key-place_order_btn"] button:hover {
        background-color: #047857 !important;
        color: #ffffff !important;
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

import math

# Replace with your restaurant / kitchen origin coordinates
ORIGIN_LAT = 13.3352209
ORIGIN_LON = 77.0880667


def calculate_distance_km(
    origin_lat: float,
    origin_lon: float,
    dest_lat: float,
    dest_lon: float,
) -> float:
    """Calculate distance in kilometers between two lat/lon points using Haversine."""
    earth_radius_km = 6371.0

    lat1 = math.radians(float(origin_lat))
    lon1 = math.radians(float(origin_lon))
    lat2 = math.radians(float(dest_lat))
    lon2 = math.radians(float(dest_lon))

    dlat = lat2 - lat1
    dlon = lon2 - lon1

    a = (
        math.sin(dlat / 2) ** 2
        + math.cos(lat1) * math.cos(lat2) * math.sin(dlon / 2) ** 2
    )
    c = 2 * math.asin(math.sqrt(a))
    return round(earth_radius_km * c, 2)


def get_delivery_charge(
    dest_lat: float,
    dest_lon: float,
    origin_lat: float = ORIGIN_LAT,
    origin_lon: float = ORIGIN_LON,
) -> tuple[float, float]:
    """Return (distance_km, delivery_charge) based on distance from origin."""
    distance_km = calculate_distance_km(origin_lat, origin_lon, dest_lat, dest_lon)

    if distance_km <= 3.0:
        charge = 25.0
    elif distance_km <= 7.0:
        charge = 45.0
    elif distance_km <= 12.0:
        charge = 70.0
    else:
        # Base 70 + 10 per extra km beyond 12 km
        extra_km = math.ceil(distance_km - 12.0)
        charge = 70.0 + (extra_km * 10.0)

    return distance_km, round(float(charge), 2)


if "cart" not in st.session_state:
    st.session_state.cart = {}

if "order_placed_msg" not in st.session_state:
    st.session_state.order_placed_msg = None

with st.container():
    st.image("oo_test_ads.png", caption="SLOT 6 - ₹59,999", use_container_width=True)

st.title("🛒 Your Shopping Cart")

if st.session_state.order_placed_msg:
    st.success(st.session_state.order_placed_msg)
    st.session_state.order_placed_msg = None

if st.button("← Back to Food Ordering", width="stretch", key="back_to_menu_btn"):
    st.switch_page("menu.py")

if not st.session_state.cart:
    st.info("Your cart is empty.")
else:
    total_amount = 0.0

    for item_id, entry in list(st.session_state.cart.items()):
        line_total = entry["price"] * entry["qty"]
        total_amount += line_total

        c1, c2, c3 = st.columns([4, 2, 1])
        with c1:
            st.write(f"**{entry['name']}** — `${entry['price']:.2f}` each")
        with c2:
            st.write(f"Qty: **{entry['qty']}** | Subtotal: **${line_total:.2f}**")
        with c3:
            if st.button(
                "Remove",
                key=f"cart_remove_{item_id}",
                type="primary",
                width="stretch",
            ):
                del st.session_state.cart[item_id]
                st.rerun()

    st.divider()
    st.markdown(f"### Total: `${total_amount:.2f}`")

    import re
    import streamlit as st
    import streamlit.components.v1 as components


    def extract_coords_from_url(url: str) -> tuple[float, float] | None:
        if not url:
            return None
        # Matches ?q=lat,lon, query=lat,lon, or @lat,lon in Google Maps URLs
        match = re.search(r"(?:[?&](?:q|query)=|@)(-?\d+\.\d+),\s*(-?\d+\.\d+)", url)
        if not match:
            return None
        lat, lon = float(match.group(1)), float(match.group(2))
        if -90.0 <= lat <= 90.0 and -180.0 <= lon <= 180.0:
            return lat, lon
        return None


    if "order_maps_link" not in st.session_state:
        st.session_state.order_maps_link = ""

    if "gps_coords" not in st.session_state:
        st.session_state.gps_coords = None  # {"lat": str, "lon": str}

    # Read coordinates sent from the HTML component via URL query params
    lat_param = st.query_params.get("lat")
    lon_param = st.query_params.get("lon")
    if lat_param is not None and lon_param is not None:
        try:
            lat_val = float(lat_param)
            lon_val = float(lon_param)
            if -90.0 <= lat_val <= 90.0 and -180.0 <= lon_val <= 180.0:
                st.session_state.gps_coords = {"lat": str(lat_val), "lon": str(lon_val)}
        except ValueError:
            pass
        finally:
            if "lat" in st.query_params:
                del st.query_params["lat"]
            if "lon" in st.query_params:
                del st.query_params["lon"]

    st.subheader("📍 Delivery Details")

    with st.expander("Optional: Auto-Fill Location Using GPS"):
        st.caption(
            "Uses fast network/location lookup first so it doesn't hang indoors. Click below to generate a Google Maps link."
        )
        components.html(
            """
            <div style="font-family: sans-serif; font-size: 14px;">
                <button
                    id="gps-btn"
                    type="button"
                    onclick="useGpsCoords()"
                    style="padding: 6px 14px; border-radius: 6px; border: 1px solid #059669; background: #059669; color: #fff; cursor: pointer;"
                >
                    Use Current GPS Location
                </button>
                <div id="gps-result" style="margin-top: 8px; color: #0f172a;"></div>
            </div>
            <script>
            function useGpsCoords() {
                const btn = document.getElementById("gps-btn");
                const result = document.getElementById("gps-result");

                if (!navigator.geolocation) {
                    result.textContent = "Geolocation is not supported in this browser.";
                    return;
                }

                btn.disabled = true;
                result.textContent = "Checking location (up to 5s)...";

                navigator.geolocation.getCurrentPosition(
                    (pos) => {
                        btn.disabled = false;
                        const lat = pos.coords.latitude.toFixed(6);
                        const lon = pos.coords.longitude.toFixed(6);
                        const mapsUrl = `https://www.google.com/maps?q=${lat},${lon}`;

                        result.innerHTML = `
                            <div>Coords: <b>${lat}, ${lon}</b></div>
                            <div style="margin-top: 4px;">
                                <a href="${mapsUrl}" target="_blank" rel="noopener noreferrer">${mapsUrl}</a>
                                <button
                                    type="button"
                                    onclick="navigator.clipboard?.writeText('${mapsUrl}')"
                                    style="margin-left: 8px; padding: 2px 8px; border-radius: 4px; border: 1px solid #cbd5e1; background: #f8fafc; cursor: pointer;"
                                >
                                    Copy Link
                                </button>
                            </div>
                        `;
                    },
                    (err) => {
                        btn.disabled = false;
                        result.textContent = "Location error: " + err.message;
                    },
                    {
                        enableHighAccuracy: false,
                        timeout: 5000,
                        maximumAge: 60000
                    }
                );
            }
            </script>
            """,
            height=95,
        )

    manual_maps_link = ""
    active_coords: tuple[float, float] | None = None

    coords = st.session_state.get("gps_coords")
    if isinstance(coords, dict) and coords.get("lat") is not None and coords.get("lon") is not None:
        try:
            active_coords = (float(coords["lat"]), float(coords["lon"]))
            st.info(f"Using GPS Coordinates: `{active_coords[0]:.6f}, {active_coords[1]:.6f}`")
            if st.button("Use Manual Link Instead", key="clear_gps_btn"):
                st.session_state.gps_coords = None
                active_coords = None
                st.rerun()
        except (TypeError, ValueError):
            st.warning("Saved GPS coordinates were invalid; resetting GPS state.")
            st.session_state.gps_coords = None

    if active_coords is None:
        manual_maps_link = st.text_input(
            "Location (Google Maps Link)",
            placeholder="https://maps.google.com/?q=...",
            key="order_maps_link",
        )
        active_coords = extract_coords_from_url(manual_maps_link.strip())

    mobile = st.text_input(
        "Whatsapp Mobile Number",
        placeholder="Enter 10-digit Mobile Number Whatsapp",
        max_chars=10,
        key="order_mobile",
    )
    address = st.text_input(
        "Address",
        placeholder="Enter full Address",
        key="order_area",
    )
    landmark = st.text_input(
        "Landmark",
        placeholder="Nearby landmark",
        key="order_landmark",
    )

    delivery_fee = 0.0
    distance_km = None

    if active_coords is not None:
        dest_lat, dest_lon = active_coords
        distance_km, delivery_fee = get_delivery_charge(dest_lat, dest_lon)
    else:
        st.caption(
            "Paste a Google Maps link with coordinates (e.g., `?q=13.338030,77.095150`) to calculate distance-based delivery charge."
        )

    st.divider()
    items_subtotal = round(
        sum(float(entry["price"]) * int(entry["qty"]) for entry in st.session_state.cart.values()),
        2,
    )
    delivery_fee = round(float(delivery_fee), 2)
    grand_total = round(items_subtotal + delivery_fee, 2)

    b_col1, b_col2 = st.columns([2, 1])
    with b_col1:
        st.markdown("### Final Bill")
        if distance_km is not None:
            st.caption(f"Delivery distance: **{distance_km} km** | Delivery fee: **${delivery_fee:.2f}**")
        else:
            st.caption("Delivery fee will calculate once a valid Google Maps link with coordinates is provided.")
    with b_col2:
        st.markdown(f"### `${grand_total:.2f}`")

    with st.expander("🧾 Bill Breakdown", expanded=False):
        for item_id, entry in st.session_state.cart.items():
            name = entry["name"]
            qty = int(entry["qty"])
            price = float(entry["price"])
            line_total = round(price * qty, 2)
            c1, c2 = st.columns([3, 1])
            with c1:
                st.write(f"{name} × {qty} *(@ ${price:.2f})*")
            with c2:
                st.write(f"`${line_total:.2f}`")

        st.divider()

        s1, s2 = st.columns([3, 1])
        with s1:
            st.write("Items Subtotal")
        with s2:
            st.write(f"`${items_subtotal:.2f}`")

        d1, d2 = st.columns([3, 1])
        with d1:
            label_dist = f"Delivery Charges" if distance_km is not None else "Delivery Charges"
            st.write(label_dist)
        with d2:
            st.write(f"`${delivery_fee:.2f}`")

        st.divider()

        t1, t2 = st.columns([3, 1])
        with t1:
            st.markdown("**Total Payable**")
        with t2:
            st.markdown(f"**`${grand_total:.2f}`**")

    from pathlib import Path

    UPI_PAYMENTS_DIR = Path("upi_payments")
    
    st.image("ooem.png", caption="UPI QR Code")
    utr_input = st.text_input(
        "UPI UTR / Reference Number",
        placeholder="Enter 12-digit UTR number",
        max_chars=22,
        key="order_utr",
    )
    clean_utr = utr_input.strip()

    DELIVERY_WINDOWS = [
        "Before Maghrib (5:00PM - 6:00PM)",
        "After Isha (10:00PM - 12:00AM)",
    ]

    st.subheader("⏱️ Delivery Window")
    chosen_window = st.radio(
        "Choose Delivery Window",
        options=DELIVERY_WINDOWS,
        horizontal=True,
        key="cart_delivery_window_radio",
    )


    col_checkout, col_clear = st.columns([1, 1])
    with col_checkout:
        if st.button("Place Order", width="stretch", key="place_order_btn"):
            clean_mobile = mobile.strip()
            if st.session_state.gps_coords:
                lat = st.session_state.gps_coords["lat"]
                lon = st.session_state.gps_coords["lon"]
                clean_maps = f"https://www.google.com/maps?q={lat},{lon}"
            else:
                clean_maps = manual_maps_link.strip()
            clean_address = address.strip()
            clean_landmark = landmark.strip()

            if not (clean_mobile.isdigit() and len(clean_mobile) == 10):
                st.error("Please enter a valid 10-digit mobile number.")
            elif not clean_maps:
                st.error("Please enter a Google Maps location link (or copy one from GPS above).")
            elif not clean_address:
                st.error("Please enter your address.")
            elif not (clean_utr.isdigit() and len(clean_utr) == 12):
                st.error("Please enter a valid 12-digit UTR number.")
            else:
                orders = load_orders()
                order_id = next_order_id(orders)
                delivery_otp = generate_six_digit_otp()
                new_order = {
                    "unique_id": order_id,
                    "delivery_otp":delivery_otp,
                    "status": "PENDING",
                    "delivery_window":chosen_window,
                    "mobile": clean_mobile,
                    "location_maps_link": clean_maps,
                    "address": clean_address,
                    "landmark": clean_landmark,
                    "distance_km": distance_km,
                    "items": [
                        {
                            "id": item_id,
                            "name": entry["name"],
                            "price": entry["price"],
                            "qty": entry["qty"],
                            "subtotal": round(float(entry["price"]) * int(entry["qty"]), 2),
                        }
                        for item_id, entry in st.session_state.cart.items()
                    ],
                    "items_subtotal": items_subtotal,
                    "delivery_fee": delivery_fee,
                    "total": grand_total,
                    "utr": clean_utr,
                }
                orders.append(new_order)
                save_orders(orders)
                st.session_state["active_customer_mobile"] = clean_mobile
                st.session_state["last_placed_order_otp"] = {
                    "order_id": order_id,
                    "otp": delivery_otp,
                }
                st.success(
                    f"Order #{order_id} placed! Your 6-digit Delivery OTP is **{delivery_otp}** — share this with your rider at delivery."
                )

                st.session_state.cart.clear()
                st.session_state.gps_coords = None
                st.session_state.order_placed_msg = (
                    f"Order #{new_order['unique_id']} placed! Thank you for ordering."
                )
                st.rerun()

    with col_clear:
        if st.button("Clear Cart", width="stretch", type="primary"):
            st.session_state.cart.clear()
            st.rerun()

ORDER_STAGES = [
    "PENDING",
    "CONFIRMED",
    "PREPARING",
    "OUT FOR DELIVERY",
    "DELIVERED",
]


def _normalize_mobile(raw_mobile: str | None) -> str:
    digits = "".join(ch for ch in str(raw_mobile or "") if ch.isdigit())
    return digits if len(digits) == 10 else ""


def _load_orders_for_mobile(customer_mobile: str) -> list[dict]:
    clean_mobile = _normalize_mobile(customer_mobile)
    if not clean_mobile or not ORDERS_FILE.exists():
        return []
    try:
        data = json.loads(ORDERS_FILE.read_text(encoding="utf-8"))
        if not isinstance(data, list):
            return []
    except (json.JSONDecodeError, OSError):
        return []

    return [
        order
        for order in data
        if _normalize_mobile(order.get("mobile")) == clean_mobile
    ]


def get_order_progress(status: str) -> tuple[float, str, int]:
    normalized = (status or "PENDING").strip().upper()
    if normalized not in ORDER_STAGES:
        normalized = "PENDING"
    idx = ORDER_STAGES.index(normalized)
    # 0.20 at PENDING up to 1.00 at DELIVERED
    ratio = (idx + 1) / len(ORDER_STAGES)
    return ratio, normalized, idx

# Orders Section under Cart Section
st.divider()
with st.container():
    st.image("oo_test_ads.png", caption="SLOT 7 - ₹49,999", use_container_width=True)
st.divider()
st.subheader("📦 Orders")

seed_mobile = (
    _normalize_mobile(st.session_state.get("customer_mobile"))
    or _normalize_mobile(st.session_state.get("active_customer_mobile"))
    or ""
)

lookup_mobile_raw = st.text_input(
    "Customer Mobile Number",
    value=seed_mobile,
    placeholder="Enter 10-digit mobile number to view your orders",
    max_chars=15,
    key="orders_lookup_mobile",
)

known_mobile = _normalize_mobile(lookup_mobile_raw)
if known_mobile:
    st.session_state["active_customer_mobile"] = known_mobile

if not known_mobile:
    st.info("Enter your 10-digit mobile number above to load and view your orders.")
else:
    customer_orders = _load_orders_for_mobile(known_mobile)
    if not customer_orders:
        st.info(f"No orders found for mobile number `{known_mobile}`.")
    else:
        for order in reversed(customer_orders):
            ratio, current_stage, stage_idx = get_order_progress(order.get("status", "PENDING"))
            with st.container(border=True):
                h1, h2, h3 = st.columns([2, 1, 1])
                with h1:
                    st.markdown(f"**Order ID:** `#{order.get('unique_id')}` | **Mobile:** `{order.get('mobile')}`")
                with h2:
                    utr_val = str(order.get("utr") or "").strip()
                    if utr_val:
                        st.caption(f"UTR: `{utr_val}`")
                with h3:
                    st.markdown(f"**Total:** `${float(order.get('total', 0.0)):.2f}`")

                st.progress(ratio, text=f"**Status:** {current_stage}")

                stage_cols = st.columns(len(ORDER_STAGES))
                for i, stage_name in enumerate(ORDER_STAGES):
                    with stage_cols[i]:
                        if i < stage_idx:
                            st.caption(f"✓ {stage_name}")
                        elif i == stage_idx:
                            st.markdown(f"**● {stage_name}**")
                        else:
                            st.caption(f"○ {stage_name}")

                address_text = order.get("address", order.get("area", ""))
                landmark_text = order.get("landmark", "")
                maps_url = order.get("location_maps_link", "")
                rider_name = str(order.get("rider_name") or "").strip()
                delivery_otp = str(order.get("delivery_otp") or "").strip()
                delivery_window = str(
                    order.get("delivery_window") or "Standard (30–45 mins)"
                ).strip()
                addr_line = f"**Address:** {address_text}"
                if landmark_text:
                    addr_line += f" | **Landmark:** {landmark_text}"
                st.write(addr_line)
                meta_bits = [f"**Window:** `{delivery_window}`"]
                meta_bits = []
                if rider_name:
                    meta_bits.append(f"**Rider:** {rider_name}")
                if delivery_otp:
                    otp_col, _ = st.columns([1, 3])
                    with otp_col:
                        st.metric(
                            label="Delivery OTP",
                            value=delivery_otp,
                            help="Share this 6-digit code with your rider upon delivery.",
                        )
                if meta_bits:
                    st.markdown(" | ".join(meta_bits))

                if maps_url.startswith(("http://", "https://")):
                    st.markdown(f"**Google Maps:** [Open Location]({maps_url})")
                elif maps_url:
                    st.write(f"**Location:** {maps_url}")

                items_summary = ", ".join(
                    f"{it['name']} × {it['qty']} (${float(it['subtotal']):.2f})"
                    for it in order.get("items", [])
                )
                
                st.caption(f"Items: {items_summary}")
                delivery_otp = str(order.get("delivery_otp") or "").strip()
                if delivery_otp:
                    st.info(f"🔐 **Delivery OTP:** {delivery_otp} (share with rider upon arrival)")
