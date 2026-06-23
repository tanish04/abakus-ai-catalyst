import streamlit as st
import pandas as pd
import random
import time

st.set_page_config(page_title="FreshClear AI", layout="wide")

# Custom CSS for enhanced UI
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

# Initialize Session State for Inventory if it doesn't exist
if 'inventory' not in st.session_state:
    st.session_state.inventory = pd.DataFrame({
        "SKU": ["Organic Whole Milk (1L)", "Avocados (Pack of 2)", "Fresh Spinach (250g)", "Sourdough Bread", "Greek Yogurt"],
        "Current Stock": [45, 120, 80, 25, 60],
        "Hours to Expiry": [14, 26, 18, 10, 48],
        "Standard Price (₹)": [85, 250, 45, 60, 120],
        "Local App Traffic": ["High", "Medium", "High", "Low", "Medium"]
    })

# Main Layout split into Management and View sections
col1, col2 = st.columns([2, 1])

with col2:
    st.subheader("📥 Push New Perishable Stock")
    with st.form("add_item_form", clear_on_submit=True):
        new_sku = st.text_input("SKU Name", placeholder="e.g., Fresh Strawberries (200g)")
        new_stock = st.number_input("Current Stock Units", min_value=1, value=50)
        new_expiry = st.number_input("Hours to Expiry", min_value=1, value=24)
        new_price = st.number_input("Standard Price (₹)", min_value=1, value=100)
        new_traffic = st.selectbox("Local Area App Traffic", ["High", "Medium", "Low"])
        
        submit_button = st.form_submit_button("🚀 Push to Inventory")
        
        if submit_button:
            if new_sku.strip() == "":
                st.error("SKU Name cannot be empty!")
            elif new_sku in st.session_state.inventory["SKU"].values:
                st.error("This SKU already exists in inventory!")
            else:
                # Append new row to session state dataframe
                new_row = pd.DataFrame({
                    "SKU": [new_sku],
                    "Current Stock": [new_stock],
                    "Hours to Expiry": [new_expiry],
                    "Standard Price (₹)": [new_price],
                    "Local App Traffic": [new_traffic]
                })
                st.session_state.inventory = pd.concat([st.session_state.inventory, new_row], ignore_index=True)
                st.success(f"Successfully added {new_sku}!")

# Process Risk Levels and Dynamic Discounts on the active session data
df = st.session_state.inventory.copy()
df['Risk Level'] = df['Hours to Expiry'].apply(lambda x: "Critical" if x < 15 else ("High" if x < 24 else "Moderate"))

# Deterministic discount logic to prevent random rerendering issues
def calculate_discount(row):
    if row['Risk Level'] == "Critical":
        return "40%"
    elif row['Risk Level'] == "High":
        return "20%"
    return "0%"

df['AI Recommended Discount'] = df.apply(calculate_discount, axis=1)

with col1:
    st.subheader("📊 Live Perishable Inventory Risk Dashboard")
    # Display updated live data
    st.dataframe(df, use_container_width=True, hide_index=True)
    
    # Live aggregated metrics
    critical_items = df[df['Risk Level'] == 'Critical'].shape[0]
    total_items = df.shape[0]
    
    st.markdown("---")
    metrics_col1, metrics_col2 = st.columns(2)
    metrics_col1.metric(label="Total SKUs Tracked", value=total_items)
    metrics_col2.metric(label="Critical Risk SKUs (Expiry < 15h)", value=critical_items, delta=f"{critical_items} Action Required", delta_color="inverse")

st.markdown("---")
st.subheader("🤖 GenAI Liquidation Campaign Generator")

# Only populate the dropdown with items that qualify for markdowns
campaign_eligible_skus = df[df['Risk Level'].isin(['Critical', 'High'])]['SKU'].tolist()

if campaign_eligible_skus:
    selected_sku = st.selectbox("Select high-risk SKU to generate campaign:", campaign_eligible_skus)
    
    if st.button("Generate Targeted Push Notifications"):
        with st.spinner("Analyzing local customer segments and generating copy..."):
            time.sleep(1.5)
            
        discount = df[df['SKU'] == selected_sku]['AI Recommended Discount'].values[0]
        
        st.success(f"Campaign generated successfully for {selected_sku} at a {discount} markdown!")
        
        c1, c2, c3 = st.columns(3)
        with c1:
            st.info("**Segment: Health Conscious**")
            st.write(f"🥑 *'Craving fresh? Get {discount} off {selected_sku} right now! Perfect for your evening meals. Delivered in 10 mins.'*")
        with c2:
            st.warning("**Segment: Bargain Hunters**")
            st.write(f"🔥 *'Flash Deal! We have extra stock. Grab your {selected_sku} at {discount} off before it sells out!'*")
        with c3:
            st.error("**Segment: Past Purchasers**")
            st.write(f"🛒 *'Time to restock? Your go-to {selected_sku} is {discount} off for the next 2 hours only.'*")

        st.button("🚀 Deploy Active Campaigns to App")
else:
    st.info("✨ Splendid! No items are currently at critical or high risk. No liquidation campaigns needed.")
    
