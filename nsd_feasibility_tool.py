
import streamlit as st

st.set_page_config(page_title="Subdivision Feasibility Tool", layout="wide")

st.title("NSD Subdivision Feasibility Tool")

st.header("1. Site Details")
address = st.text_input("Property Address")
council = st.selectbox("Council Area", ["Logan", "Ipswich", "Moreton Bay", "Scenic Rim", "Brisbane", "Other"])
land_size = st.number_input("Total Land Size (m²)", min_value=0)
zoning = st.text_input("Zoning")
asking_price = st.number_input("Asking Price ($)", min_value=0)

st.header("2. Subdivision Assumptions")
lot_size = st.number_input("Average Lot Size (m²)", min_value=100, value=400)
num_lots = land_size // lot_size if lot_size else 0
st.write(f"Estimated number of lots: **{int(num_lots)}**")

sale_price_per_lot = st.number_input("Expected Sale Price per Lot ($)", min_value=0)
total_revenue = num_lots * sale_price_per_lot
st.write(f"Estimated Gross Revenue: **${total_revenue:,.0f}**")

st.header("3. Development Costs")
civil_cost_per_lot = st.number_input("Civil Works Cost per Lot ($)", min_value=0)
headworks_cost = st.number_input("Infrastructure Charges / Headworks ($ total)", min_value=0)
consultant_fees = st.number_input("Consultants & Planning Fees ($ total)", min_value=0)
legal_marketing = st.number_input("Legal & Marketing Costs ($ total)", min_value=0)
other_costs = st.number_input("Other/Contingency ($ total)", min_value=0)

total_costs = (
    asking_price +
    civil_cost_per_lot * num_lots +
    headworks_cost +
    consultant_fees +
    legal_marketing +
    other_costs
)
st.write(f"Estimated Total Costs: **${total_costs:,.0f}**")

st.header("4. Feasibility Outcome")
profit = total_revenue - total_costs
margin = (profit / total_revenue * 100) if total_revenue else 0

st.success(f"Estimated Profit: **${profit:,.0f}**")
st.info(f"Estimated Margin: **{margin:.1f}%**")

st.header("5. Notes & Risk Flags")
constraints = st.text_area("Constraints or Overlays (Flood, Bushfire, etc.)")
site_comments = st.text_area("Other Comments or Observations")

st.button("Save Project")
