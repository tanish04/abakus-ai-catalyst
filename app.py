import streamlit as st
import pandas as pd
import random
import time

st.set_page_config(page_title="FreshClear AI", layout="wide")

# Custom CSS for better UI
st.markdown("""
    <style>
    .big-font {font-size:20px !important; font-weight: bold;}
    .risk-high {color: #ff4b4b; font-weight: bold;}
    .risk-med {color: #ffa500; font-weight: bold;}
    </style>
""", unsafe_allow_html=True)

st.title("🛒 FreshClear AI: Dark Store Optimization")
st.markdown("Dynamic Perishable Liquidation & GenAI Campaign Engine")
st.markdown("---")

# Mock Inventory Data
@st.cache_data
def load_data():
    return pd.DataFrame({
        "SKU": ["Organic Whole Milk (1L)", "Avocados (Pack of 2)", "Fresh Spinach (250g)", "Sourdough Bread", "Greek Yogurt"],
        "Current Stock": [45, 120, 80, 25, 60],
        "Hours to Expiry": [14, 26, 18, 10, 48],
        "Standard Price (₹)": [85, 250, 45, 60, 120],
        "Local App Traffic": ["High", "Medium", "High", "Low", "Medium"]
    })

df = load_data()

# Logic to calculate risk and discount
df['Risk Level'] = df['Hours to Expiry'].apply(lambda x: "Critical" if x < 15 else ("High" if x < 24 else "Moderate"))
df['AI Recommended Discount'] = df.apply(lambda row: f"{random.randint(25, 45)}%" if row['Risk Level'] == "Critical" else (f"{random.randint(10, 20)}%" if row['Risk Level'] == "High" else "0%"), axis=1)

col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("📊 Live Perishable Inventory Risk")
    # Display styled dataframe
    st.dataframe(df, use_container_width=True, hide_index=True)

with col2:
    st.subheader("⚡ Quick Actions")
    st.metric(label="Total Value at Risk (Next 24h)", value="₹ 14,250", delta="-₹ 2,400 (Recovered Today)")
    st.metric(label="Active Liquidation Campaigns", value="3")

st.markdown("---")
st.subheader("🤖 GenAI Liquidation Campaign Generator")

# Select SKU for Campaign
selected_sku = st.selectbox("Select high-risk SKU to generate campaign:", df[df['Risk Level'].isin(['Critical', 'High'])]['SKU'])

if st.button("Generate Targeted Push Notifications"):
    with st.spinner("Analyzing local customer segments and generating copy..."):
        time.sleep(2) # Simulate API call to LLM
        
    discount = df[df['SKU'] == selected_sku]['AI Recommended Discount'].values[0]
    
    st.success(f"Campaign ready for deployment! Targeting users within 2km radius.")
    
    c1, c2, c3 = st.columns(3)
    
    with c1:
        st.info("**Segment: Health Conscious**")
        st.write(f"🥑 *'Craving fresh? Get {discount} off {selected_sku} right now! Perfect for your evening salad. Delivered in 10 mins.'*")
    
    with c2:
        st.warning("**Segment: Bargain Hunters**")
        st.write(f"🔥 *'Flash Deal! We made too much. Grab {selected_sku} at {discount} off before it sells out!'*")
        
    with c3:
        st.error("**Segment: Past Purchasers**")
        st.write(f"🛒 *'Time to restock? Your favorite {selected_sku} is {discount} off for the next 2 hours only.'*")

    st.button("🚀 Deploy Campaigns to App")
    
