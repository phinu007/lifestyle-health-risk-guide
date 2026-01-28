import streamlit as st

# ---------------- PAGE SETUP ----------------
st.set_page_config(
    page_title="Lifestyle Health Risk Guide",
    page_icon="🩺",
    layout="centered"
)

st.title("Lifestyle Health Risk Guide")
st.caption("Understand long-term health risks based on everyday habits")

st.markdown("""
This tool helps you understand **common lifestyle-related health risks**
based on daily habits, sleep patterns, and family background.

⚠️ **This is not a medical diagnosis and does not replace a doctor.**  
Risk levels reflect **long-term trends**, not certainty.
""")

st.divider()

# ---------------- USER INPUT ----------------
st.subheader("Your Lifestyle Snapshot")

age = st.selectbox("Age group", ["Below 30", "30–45", "Above 45"])
activity = st.selectbox("Physical activity level", ["Low", "Moderate", "High"])
diet = st.selectbox("Diet quality", ["Mostly junk / fast food", "Mixed", "Mostly healthy"])
sleep = st.selectbox("Average sleep per night", ["Less than 5 hours", "5–7 hours", "7+ hours"])
smoking = st.selectbox("Smoking status", ["Non-smoker", "Smoker"])
family = st.selectbox("Family history of diabetes or heart disease?", ["No", "Yes"])

st.divider()

# ---------------- RISK SCORING ----------------
diabetes = 0
heart = 0
lung = 0

reasons = {
    "diabetes": [],
    "heart": [],
    "lung": []
}

if activity == "Low":
    diabetes += 2; heart += 2
    reasons["diabetes"].append("low physical activity")
    reasons["heart"].append("low physical activity")

if diet == "Mostly junk / fast food":
    diabetes += 2; heart += 2
    reasons["diabetes"].append("poor diet quality")
    reasons["heart"].append("poor diet quality")

if sleep == "Less than 5 hours":
    diabetes += 2; heart += 2
    reasons["diabetes"].append("insufficient sleep")
    reasons["heart"].append("chronic sleep deprivation")

if smoking == "Smoker":
    lung += 3
    reasons["lung"].append("smoking")

if family == "Yes":
    diabetes += 1; heart += 1
    reasons["diabetes"].append("family history")
    reasons["heart"].append("family history")

# ---------------- RISK LEVEL FUNCTION ----------------
def risk_level(score):
    if score >= 5:
        return "HIGH", "🔴"
    elif score >= 3:
        return "MODERATE", "🟡"
    else:
        return "LOW", "🟢"

d_level, d_dot = risk_level(diabetes)
h_level, h_dot = risk_level(heart)
l_level, l_dot = risk_level(lung)

# ---------------- RESULTS ----------------
st.subheader("Health Risks to Watch Out For")

def show_risk(title, level, dot, why):
    st.markdown(f"### {title}")
    st.markdown(f"**Risk level:** {dot} **{level}**")
    st.caption("Compared to a baseline lifestyle for your age group.")
    if why:
        st.markdown("**Why this risk is shown:**")
        for w in why:
            st.markdown(f"- {w}")
    st.divider()

show_risk("Type 2 Diabetes", d_level, d_dot, reasons["diabetes"])
show_risk("Heart Disease", h_level, h_dot, reasons["heart"])
show_risk("Smoking-related Lung Risk", l_level, l_dot, reasons["lung"])

# ---------------- PRIORITY LOGIC ----------------
priority = []
if d_level == "HIGH":
    priority.append("Diabetes risk")
if h_level == "HIGH":
    priority.append("Heart disease risk")

if priority:
    st.warning("**Top risks to prioritize (start with these):**")
    for p in priority:
        st.markdown(f"- {p}")

# ---------------- NEXT STEP ----------------
st.subheader("Your Best Next Step")

if "Diabetes risk" in priority or "Heart disease risk" in priority:
    st.info(
        "Improve daily physical activity, reduce junk food intake, "
        "and prioritize regular sleep. These changes can significantly "
        "lower both diabetes and heart disease risk over time."
    )
elif l_level == "HIGH":
    st.info("Stopping smoking is the single most effective step to reduce lung risk.")
else:
    st.info("Maintaining your current habits and improving consistency can help keep risks low.")

st.divider()

st.info(
    "**Confidence: Medium** — based on lifestyle habits, sleep patterns, "
    "and family background.\n\n"
    "This reflects long-term risk over years, not immediate illness."
)

st.caption("⚠️ For awareness and prevention only. Not a medical diagnosis.")
