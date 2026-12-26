
import streamlit as st

st.set_page_config(
    page_title="Business AI",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom styling
st.markdown("""
<style>
.stApp {
    background: #F5F7FB;
}

[data-testid="stSidebar"] {
    background: #111827;
}

[data-testid="stSidebar"] * {
    color: #F9FAFB;
}

.main-title {
    font-size: 32px;
    font-weight: 750;
    color: #111827;
}

.subtitle {
    color: #64748B;
    font-size: 14px;
}

.metric-card {
    background: white;
    padding: 22px;
    border-radius: 16px;
    border: 1px solid #E8ECF3;
    box-shadow: 0 3px 12px rgba(15, 23, 42, 0.04);
}

.metric-label {
    color: #64748B;
    font-size: 14px;
}

.metric-value {
    color: #111827;
    font-size: 27px;
    font-weight: 750;
    margin-top: 8px;
}

div[data-testid="stMetric"] {
    background: white;
    padding: 18px;
    border-radius: 14px;
    border: 1px solid #E8ECF3;
}
</style>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.title("🧠 Business AI")
    st.caption("Intelligent Business Platform")
    st.divider()

    page = st.radio(
        "MAIN MENU",
        [
            "Dashboard",
            "Orders",
            "Inventory",
            "Customers",
            "Invoices",
            "Sales Analytics",
            "AI Intelligence"
        ]
    )

    st.divider()
    st.caption("Version 0.1.0")

# Dashboard
if page == "Dashboard":

    st.markdown(
        '<div class="main-title">Business Overview</div>',
        unsafe_allow_html=True
    )
    st.markdown(
        '<div class="subtitle">Welcome to your business command center.</div>',
        unsafe_allow_html=True
    )

    st.write("")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Total Revenue", "Rs. 0", "0%")

    with col2:
        st.metric("Total Orders", "0", "0")

    with col3:
        st.metric("Customers", "0", "0")

    with col4:
        st.metric("Products", "0", "0")

    st.write("")

    left, right = st.columns([2, 1])

    with left:
        st.subheader("Sales Performance")
        st.info("Your sales chart will appear here when we connect business data.")

    with right:
        st.subheader("AI Business Insights")
        st.info("Your AI assistant will analyze your business data here.")

    st.write("")
    st.subheader("Recent Activity")
    st.info("No business activity yet. Your orders and transactions will appear here.")

else:
    st.title(page)
    st.info(f"The {page} module will be developed in the next stages.")
