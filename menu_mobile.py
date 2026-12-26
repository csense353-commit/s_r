import streamlit as st
from PIL import Image, ImageOps

img = Image.open("oo_test_ads.png")
# Crops/resizes to an exact 200px height while keeping aspect ratio (adjust width as needed)
img = ImageOps.fit(img, (600, 200))
    
st.html(
    """
    <style>
    [class*="st-key-green_"] button {
        background-color: #16a34a;
        color: #ffffff;
        border: none;
    }
    [class*="st-key-green_"] button:hover {
        background-color: #15803d;
        color: #ffffff;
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
    """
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

st.set_page_config(page_title="Ramadan Food Fair",page_icon="🌙",layout='wide')

st.title("Souq Ramazan")

if "ad_dismissed" not in st.session_state:
    st.session_state.ad_dismissed = False


def close_ad():
    st.session_state.ad_dismissed = True


@st.dialog("Featured Sponsor",width="large", dismissible=True, on_dismiss=close_ad)
def show_ad_popup():
    st.image(img, caption="SLOT 8 - ₹69,999", use_container_width=True)
    st.write("30-Day Ramadan Food Fest — 1,500+ daily visitors.")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("Claim Offer",width="stretch"):
            st.session_state.ad_dismissed = True
            st.rerun()
    with col2:
        if st.button("Close Ad",width="stretch",type="primary"):
            st.session_state.ad_dismissed = True
            st.rerun()

# Trigger pop-up once per session unless dismissed
if not st.session_state.ad_dismissed:
    show_ad_popup()

st.divider()
with st.container():
    st.image("ooem.png", caption="SLOT 1 - ₹59,999", use_container_width=True)
st.divider()

col1,col2,col3,col4,col5=st.columns(5)
with col1:
    st.image("ooem.png",caption="Order Below:")
    if st.button("Stall 1",use_container_width=True,key="green_stall_1"):
        st.switch_page("pages/stall1.py")

    st.image("ooem.png",caption="Order Below:")
    st.button("Stall 2",use_container_width=True,key="green_stall_2")

    st.image("ooem.png",caption="Order Below:")
    st.button("Stall 3",use_container_width=True,key="green_stall_3")

with col2:
    st.image("ooem.png",caption="Order Below:")
    st.button("Stall 4",use_container_width=True,key="green_stall_4")
    
    st.image("ooem.png",caption="Order Below:")
    st.button("Stall 5",use_container_width=True,key="green_stall_5")

    st.image("ooem.png",caption="Order Below:")
    st.button("Stall 11",use_container_width=True,key="green_stall-11")

with col3:
    st.image("ooem.png",caption="Order Below:")
    st.button("Stall 12",use_container_width=True,key="green_stall-12")
    
    st.image("ooem.png",caption="Order Below:")
    st.button("Stall 13",use_container_width=True,key="green_stall-13")
    
    st.image("ooem.png",caption="Order Below:")
    st.button("Stall 14",use_container_width=True,key="green_stall-14")

with col4:
    st.image("ooem.png",caption="Order Below:")
    st.button("Stall 15",use_container_width=True,key="green_stall-15")

    st.image("ooem.png",caption="Order Below:")
    st.button("Stall 21",use_container_width=True,key="green_stall-21")
    
    st.image("ooem.png",caption="Order Below:")
    st.button("Stall 22",use_container_width=True,key="green_stall-22")

with col5:
    st.image("ooem.png",caption="Order Below:")
    st.button("Stall 23",use_container_width=True,key="green_stall-23")
    
    st.image("ooem.png",caption="Order Below:")
    st.button("Stall 24",use_container_width=True,key="green_stall-24")
    
    st.image("ooem.png",caption="Order Below:")
    st.button("Stall 25",use_container_width=True,key="green_stall-25")

st.divider()
with st.container():
    st.image(img, caption="SLOT 2 - ₹49,999", use_container_width=True)
st.divider()

col1,col2,col3,col4,col5=st.columns(5)
with col1:
    st.image("ooem.png",caption="Order Below:")
    st.button("Stall 31",use_container_width=True,key="green_stall-31")
    
    st.image("ooem.png",caption="Order Below:")
    st.button("Stall 32",use_container_width=True,key="green_stall-32")
    
    st.image("ooem.png",caption="Order Below:")
    st.button("Stall 33",use_container_width=True,key="green_stall-33")

with col2:
    st.image("ooem.png",caption="Order Below:")
    st.button("Stall 34",use_container_width=True,key="green_stall-34")
    
    st.image("ooem.png",caption="Order Below:")
    st.button("Stall 35",use_container_width=True,key="green_stall-35")
    
    st.image("ooem.png",caption="Order Below:")
    st.button("Stall 41",use_container_width=True,key="green_stall-41")

with col3:
    st.image("ooem.png",caption="Order Below:")
    st.button("Stall 42",use_container_width=True,key="green_stall-42")
    
    st.image("ooem.png",caption="Order Below:")
    st.button("Stall 43",use_container_width=True,key="green_stall-43")
    
    st.image("ooem.png",caption="Order Below:")
    st.button("Stall 44",use_container_width=True,key="green_stall-44")

with col4:
    st.image("ooem.png",caption="Order Below:")
    st.button("Stall 45",use_container_width=True,key="green_stall-45")

    st.image("ooem.png",caption="Order Below:")
    st.button("Stall 6",use_container_width=True,key="green_stall_6")
    
    st.image("ooem.png",caption="Order Below:")
    st.button("Stall 7",use_container_width=True,key="green_stall_7")

with col5:    
    st.image("ooem.png",caption="Order Below:")
    st.button("Stall 8",use_container_width=True,key="green_stall-8")
    
    st.image("ooem.png",caption="Order Below:")
    st.button("Stall 9",use_container_width=True,key="green_stall-9")
    
    st.image("ooem.png",caption="Order Below:")
    st.button("Stall 10",use_container_width=True,key="green_stall-10")

st.divider()
with st.container():
    st.image(img, caption="SLOT 3 - ₹39,999", use_container_width=True)
st.divider()

col1,col2,col3,col4,col5=st.columns(5)
with col1:
    st.image("ooem.png",caption="Order Below:")
    st.button("Stall 16",use_container_width=True,key="green_stall-16")
    
    st.image("ooem.png",caption="Order Below:")
    st.button("Stall 17",use_container_width=True,key="green_stall-17")
    
    st.image("ooem.png",caption="Order Below:")
    st.button("Stall 18",use_container_width=True,key="green_stall-18")

with col2:
    st.image("ooem.png",caption="Order Below:")
    st.button("Stall 19",use_container_width=True,key="green_stall-19")

    st.image("ooem.png",caption="Order Below:")
    st.button("Stall 20",use_container_width=True,key="green_stall-20")
          
    st.image("ooem.png",caption="Order Below:")
    st.button("Stall 26",use_container_width=True,key="green_stall-26")

with col3:
    st.image("ooem.png",caption="Order Below:")
    st.button("Stall 27",use_container_width=True,key="green_stall-27")
    
    st.image("ooem.png",caption="Order Below:")
    st.button("Stall 28",use_container_width=True,key="green_stall-28")
    
    st.image("ooem.png",caption="Order Below:")
    st.button("Stall 29",use_container_width=True,key="green_stall-29")

with col4:
    st.image("ooem.png",caption="Order Below:")
    st.button("Stall 30",use_container_width=True,key="green_stall-30")

    st.image("ooem.png",caption="Order Below:")
    st.button("Stall 36",use_container_width=True,key="green_stall-36")
    
    st.image("ooem.png",caption="Order Below:")
    st.button("Stall 37",use_container_width=True,key="green_stall-37")

with col5:    
    st.image("ooem.png",caption="Order Below:")
    st.button("Stall 38",use_container_width=True,key="green_stall-38")
    
    st.image("ooem.png",caption="Order Below:")
    st.button("Stall 39",use_container_width=True,key="green_stall-39")
    
    st.image("ooem.png",caption="Order Below:")
    st.button("Stall 40",use_container_width=True,key="green_stall-40")

st.divider()
with st.container():
    st.image(img, caption="SLOT 4 - ₹29,999", use_container_width=True)
st.divider()

col1,col2,col3,col4,col5=st.columns(5)

with col1:
    st.image("ooem.png",caption="Order Below:")
    st.button("Stall 46",use_container_width=True,key="green_stall-46")
with col2:
    st.image("ooem.png",caption="Order Below:")
    st.button("Stall 47",use_container_width=True,key="green_stall-47")
with col3:
    st.image("ooem.png",caption="Order Below:")
    st.button("Stall 48",use_container_width=True,key="green_stall-48")
with col4:
    st.image("ooem.png",caption="Order Below:")
    st.button("Stall 49",use_container_width=True,key="green_stall-49")
with col5:
    st.image("ooem.png",caption="Order Below:")
    st.button("Stall 50",use_container_width=True,key="green_stall-50")
    
