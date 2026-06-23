import streamlit as st
import random
import time

st.set_page_config(page_title="RevFi Engine", layout="wide")

# Header
st.title("🏍️ RevFi: Dealership F&I Predictive Engine")
st.markdown("Empowering dealers to maximize profitability through AI-driven financial product bundling.")
st.markdown("---")

# Sidebar for Input
st.sidebar.header("Customer & Deal Profile")
age = st.sidebar.slider("Customer Age", 18, 75, 35)
income = st.sidebar.selectbox("Income Bracket", ["Under $50k", "$50k - $80k", "$80k - $120k", "Over $120k"])
bike_type = st.sidebar.selectbox("Motorcycle Segment", ["Urban/Street (Sub-600cc)", "Cruiser", "Touring (>1000cc)", "Adventure"])
loan_term = st.sidebar.slider("Requested Loan Term (Months)", 12, 84, 60)

# Simulate AI Prediction Logic based on inputs
def get_predictions(age, bike_type, loan_term):
    # Base probabilities
    prob_finance = 0.50
    prob_warranty = 0.40
    prob_rsa = 0.30
    prob_insurance = 0.60
    
    # Adjust based on inputs (Simulating Model Weights)
    if loan_term > 48:
        prob_finance += 0.30
        prob_warranty += 0.20 # Longer loan = higher chance of wanting warranty
    if bike_type == "Touring (>1000cc)":
        prob_rsa += 0.40      # Touring riders need RSA
        prob_warranty += 0.15
    if age < 30:
        prob_insurance += 0.25 # Younger riders often bundle dealer insurance
        
    return {
        "Retail Finance": min(0.98, prob_finance + random.uniform(-0.05, 0.05)),
        "Extended Warranty": min(0.95, prob_warranty + random.uniform(-0.05, 0.05)),
        "Roadside Assistance": min(0.99, prob_rsa + random.uniform(-0.05, 0.05)),
        "Premium Insurance": min(0.95, prob_insurance + random.uniform(-0.05, 0.05))
    }

if st.sidebar.button("Generate AI Recommendation"):
    with st.spinner('Analyzing deal profitability and customer profile...'):
        time.sleep(1.5) # Simulate processing time
        
    preds = get_predictions(age, bike_type, loan_term)
    
    st.header("Dealership F&I Conversion Probabilities")
    
    col1, col2, col3, col4 = st.columns(4)
    
    # Display Metrics
    col1.metric("Retail Finance", f"{preds['Retail Finance']:.0%}")
    col2.metric("Extended Warranty", f"{preds['Extended Warranty']:.0%}")
    col3.metric("Roadside Assistance", f"{preds['Roadside Assistance']:.0%}")
    col4.metric("Premium Insurance", f"{preds['Premium Insurance']:.0%}")
    
    st.markdown("---")
    st.subheader("💡 AI Recommended Action Plan")
    
    # Logic to build the bundle
    bundle = [prod for prod, score in preds.items() if score > 0.60]
    
    if len(bundle) > 0:
        st.success(f"**Optimal Pitch Bundle:** {', '.join(bundle)}")
        
        st.markdown("**Targeted Talking Points for Sales Manager:**")
        if "Roadside Assistance" in bundle and bike_type == "Touring (>1000cc)":
            st.write("📍 *RSA Pitch:* Emphasize the distance they will be riding with the Touring model. Peace of mind on cross-country trips is a high-conversion trigger.")
        if "Extended Warranty" in bundle and loan_term > 48:
            st.write("🛡️ *Warranty Pitch:* The customer is financing for 5+ years. Pitch the warranty to ensure they aren't paying for major mechanical repairs while still making loan payments.")
        if "Retail Finance" in bundle:
            st.write("🏦 *Finance Pitch:* Lock in dealership financing by offering a slight discount on the Extended Warranty if they finance directly through us.")
    else:
        st.warning("Customer shows low propensity for add-ons. Focus purely on closing the base motorcycle sale to save time.")
else:
    st.info("👈 Enter the deal parameters in the sidebar and click 'Generate AI Recommendation' to see the F&I optimization strategy.")
