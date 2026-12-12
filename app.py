
import streamlit as st
import pandas as pd

from rule_detection import detect_suspicious_accounts
from decision_tree import train_model
from comparison import compare_models

st.set_page_config(
    page_title="MuleGuard",
    page_icon="🛡️",
    layout="wide"
)
# WELCOME SAFETY POPUP

if "welcome_shown" not in st.session_state:
    st.session_state.welcome_shown = False


@st.dialog("⚠️ Important Safety Warning")
def safety_popup():

    st.error(
        "STOP! NEVER RENT, SELL OR SHARE YOUR BANK ACCOUNT."
    )

    st.write(
        "Allowing others to use your bank account "
        "for money transfers can expose you to fraud "
        "investigations and serious consequences."
    )

    st.warning(
        "Your bank account is your responsibility. "
        "Never share your OTP, PIN or banking credentials."
    )

    if st.button("I Understand — Continue", width="stretch"):
        st.session_state.welcome_shown = True
        st.rerun()


if not st.session_state.welcome_shown:
    safety_popup()

# THEME
st.markdown("""
<style>/* DASHBOARD HOVER EFFECT */

div[data-testid="stMetric"] {
    transition: all 0.3s ease-in-out;
    box-shadow: 0 3px 8px rgba(78, 52, 46, 0.12);
}

div[data-testid="stMetric"]:hover {
    transform: translateY(-7px);
    box-shadow: 0 10px 22px rgba(178, 58, 50, 0.25);
    border: 1px solid #B23A32;
}
.stApp {
    background: linear-gradient(135deg, #FFF8E7, #F5E6CC);
    color: #3E2723;
}

h1, h2, h3 {
    color: #5D4037 !important;
}

p, label {
    color: #4E342E;
}

section[data-testid="stSidebar"] {
    background-color: #4E342E;
}
/* SIDEBAR HOVER EFFECT */

section[data-testid="stSidebar"] [role="radiogroup"] label {
    padding: 10px;
    border-radius: 10px;
    transition: all 0.3s ease;
}

section[data-testid="stSidebar"] [role="radiogroup"] label:hover {
    background: linear-gradient(90deg, #A93232, #C66B52);
    transform: translateX(5px);
}

section[data-testid="stSidebar"] * {
    color: #FFF8E7;
}

div[data-testid="stMetric"] {
    background: linear-gradient(135deg, #6D2525, #A93232) !important;
    border: 1px solid #C66B52;
    padding: 22px;
    border-radius: 16px;
    box-shadow: 0 5px 15px rgba(109, 37, 37, 0.25);
    transition: all 0.3s ease-in-out;
}

div[data-testid="stMetricValue"] {
    color: #FFFFFF !important;
    font-weight: bold;
}

div[data-testid="stMetricLabel"] {
    color: #FFE5D0 !important;
}

}

.stButton button {
    background-color: #8D6E4F;
    color: white;
    border-radius: 10px;
}

hr {
    border-color: #C8A97E;
}
/* POPPY DASHBOARD BANNER */

.welcome-banner {
    background: linear-gradient(110deg, #6D2525, #A93232, #C66B52);
    padding: 25px;
    border-radius: 16px;
    color: white;
    text-align: center;
    margin: 15px 0 25px 0;
    box-shadow: 0 6px 18px rgba(109, 37, 37, 0.25);
    animation: fadeIn 1s ease-in-out;
}

.welcome-banner h2 {
    color: white !important;
}

.welcome-banner p {
    color: white !important;
    font-size: 17px;
}

@keyframes fadeIn {
    from {
        opacity: 0;
        transform: translateY(15px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

/* CLEAR METRIC TEXT */

div[data-testid="stMetricLabel"],
div[data-testid="stMetricLabel"] p {
    color: #FFF8E7 !important;
    font-weight: 700 !important;
}

div[data-testid="stMetricValue"],
div[data-testid="stMetricValue"] div {
    color: #FFFFFF !important;
    font-weight: 700 !important;
}


/* FORCE WHITE TEXT INSIDE METRIC CARDS */

div[data-testid="stMetric"] * {
    color: #FFF8E7 !important;
    -webkit-text-fill-color: #FFF8E7 !important;
}

div[data-testid="stMetricValue"] * {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    font-weight: 800 !important;
}

div[data-testid="stMetricLabel"] * {
    color: #FFF8E7 !important;
    -webkit-text-fill-color: #FFF8E7 !important;
    font-weight: 700 !important;
}

</style>
""", unsafe_allow_html=True)


# SIDEBAR NAVIGATION
st.sidebar.title("🛡️ MuleGuard")
st.sidebar.caption("Mule Account Detection System")
st.sidebar.divider()

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "🏠 Dashboard",
        "🔍 Detection",
        "⚖️ Model Comparison",
        "⚠️ Safety Awareness",
        "ℹ️ About MuleGuard"
    ]
)

st.sidebar.divider()
st.sidebar.caption("Educational Demonstration Project")


# LOAD DATA
from pathlib import Path

try:
    data_path = Path("Data/transactions.csv")

    if not data_path.exists():
        data_path = Path("transactions.csv")

    df = pd.read_csv(data_path)
    results = detect_suspicious_accounts(df)

except FileNotFoundError:
    st.error("Dataset not found. Please check the uploaded CSV file.")
    st.stop()


# DASHBOARD
if page == "🏠 Dashboard":

    st.title("🛡️ MuleGuard")
    st.subheader("Mule Account Detection System")
    st.markdown("""
<div class="welcome-banner">
    <h2>🛡️ Welcome to MuleGuard</h2>
    <p>Smart Insights. Safer Banking. Better Awareness.</p>
</div>
""", unsafe_allow_html=True)
    st.markdown("""
<div class="welcome-banner">
    <h2>🛡️ Welcome to MuleGuard</h2>
    <p>Smart insights. Safer banking. Better awareness.</p>
</div>
""", unsafe_allow_html=True)

    st.write(
        "A demonstration system for identifying potential "
        "mule account activity using synthetic data."
    )

    st.info(
        "DEMO NOTICE: This application uses synthetic "
        "transaction data only. It does not analyse real bank accounts."
    )

    total = len(df)
    suspicious = len(df[df["Label"] == "Suspicious"])
    normal = len(df[df["Label"] == "Normal"])

    col1, col2, col3 = st.columns(3)

    col1.metric("📁 Total Accounts", total)
    col2.metric("🚨 Suspicious Accounts", suspicious)
    col3.metric("✅ Normal Accounts", normal)

    st.divider()

    st.header("📊 Account Classification")

    st.bar_chart(
        df["Label"].value_counts(),
        color="#6D2525"
    )

    st.divider()
    st.header("📋 Transaction Records")
    st.dataframe(df, width="stretch")


# DETECTION

elif page == "🔍 Detection":

    st.title("🔍 Account Detection")

    # ACCOUNT SEARCH
    st.subheader("🔎 Search for an Account")

    account_id = st.text_input(
        "Enter Account ID (Example: ACC025)"
    )

    if account_id:

        account = results[
            results["Account_ID"].str.upper() == account_id.strip().upper()
        ]

        if not account.empty:

            st.success("Account found!")

            st.subheader("Account Details")
            st.dataframe(account, width="stretch")

            st.subheader("Detection Result")
            st.write("Rule-Based Result:", account.iloc[0]["Rule_Result"])
            st.write("Risk Level:", account.iloc[0]["Risk_Level"])

        else:
            st.error("Account ID not found. Please try again.")

    st.divider()

    st.write(
        "Explore the results of rule-based detection "
        "and AI/ML classification."
    )

    # RULE-BASED DETECTION
    st.header("Rule-Based Detection")

    flagged = results[
        results["Rule_Result"] == "Suspicious"
    ]

    st.metric(
        "🚨 Accounts Flagged by Rules",
        len(flagged)
    )

    st.subheader("Detection Results")

    st.dataframe(
        results[["Account_ID", "Rule_Result"]].style.map(
            lambda value: (
                "background-color: #F5C6C6; color: #8B0000; font-weight: bold;"
                if value == "Suspicious"
                else "background-color: #D9EAD3; color: #274E13; font-weight: bold;"
            ),
            subset=["Rule_Result"]
        ),
        width="stretch"
    )
    
    st.subheader("🚨 Suspicious Accounts")

    st.dataframe(
        flagged.style.set_properties(**{
            "background-color": "#F5C6C6",
            "color": "#8B0000",
            "font-weight": "bold"
        }),
        width="stretch"
    )

    # DOWNLOAD REPORT
    st.subheader("📥 Download Detection Report")

    csv_data = results.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="⬇️ Download CSV Report",
        data=csv_data,
        file_name="MuleGuard_Detection_Report.csv",
        mime="text/csv"
    )

    st.divider()

     # AI/ML DETECTION
    st.header("🤖 AI/ML Detection - Decision Tree")

    model, accuracy, features = train_model(df)

    st.markdown(
        f"""
        <div style="
            background: linear-gradient(135deg, #5D4037, #8D6E63);
            padding: 18px;
            border-radius: 12px;
        ">
            <div style="color:#FFF8E7; font-size:18px; font-weight:bold;">
                Decision Tree Test Accuracy
            </div>
            <div style="color:#FFFFFF; font-size:32px; font-weight:bold;">
                {accuracy * 100:.2f}%
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    predictions = model.predict(df[features])

    ml_results = df.copy()
    ml_results["ML_Result"] = predictions

    st.subheader("AI/ML Classification Results")

    st.dataframe(
        ml_results[["Account_ID", "ML_Result"]],
        width="stretch"
    )

    st.subheader("🚨 AI/ML Suspicious Accounts")

    ml_flagged = ml_results[
        ml_results["ML_Result"] == "Suspicious"
    ]

    st.dataframe(
        ml_flagged.style.set_properties(**{
            "background-color": "#F5C6C6",
            "color": "#8B0000",
            "font-weight": "bold"
        }),
        width="stretch"
    )


# MODEL COMPARISON
elif page == "⚖️ Model Comparison":

    st.title("⚖️ Model Comparison")

    st.write(
        "Compare the performance of Rule-Based Detection "
        "and the Decision Tree model."
    )

    comparison_results = compare_models(df)

    st.subheader("Performance Metrics")

    st.dataframe(
        comparison_results.style.format("{:.2%}"),
        width="stretch"
    )

    st.subheader("Performance Chart")

    st.bar_chart(comparison_results)

    st.info(
        "These results are based on a synthetic dataset "
        "and do not represent real-world banking performance."
    )


# SAFETY AWARENESS
elif page == "⚠️ Safety Awareness":

    st.title("⚠️ Stay Safe From Mule Account Scams")

    st.markdown("""
    <div style="
        background: linear-gradient(110deg, #F5E6CC, #E8D5B5);
        padding: 25px;
        border-radius: 15px;
        border: 2px solid #C8A97E;
        text-align: center;
    ">
        <h1 style="color:#6D4C41 !important;">
            STOP! THINK BEFORE YOU SHARE YOUR BANK ACCOUNT.
        </h1>
        <h3 style="color:#8D6E4F !important;">
            Your bank account is your responsibility.
        </h3>
        <p style="color:#4E342E;">
            Allowing someone else to use your account for
            money transfers can expose you to serious risks.
        </p>
        <p style="color:#5D4037;">
            ⚠️ Possible account restrictions or freezing<br>
            ⚠️ Financial fraud investigations<br>
            ⚠️ Potential legal consequences
        </p>
        <h3 style="color:#6D4C41 !important;">
            NEVER RENT, SELL OR SHARE YOUR BANK ACCOUNT.
        </h3>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.header("How to Protect Yourself")

    st.markdown("""
    - Never accept money to let someone use your bank account.
    - Never share your banking credentials or OTP.
    - Be careful of easy-money offers.
    - Report suspicious requests to your bank.
    - Contact your bank if you suspect misuse.
    """)


# ABOUT
elif page == "ℹ️ About MuleGuard":

    st.title("ℹ️ About MuleGuard")

    st.subheader("Our Project")

    st.write("""
    MuleGuard is an educational demonstration project
    designed to explore potential mule account activity.

    It compares two detection approaches:
    """)

    st.markdown("""
    **1. Rule-Based Detection**

    Uses predefined conditions to identify suspicious
    transaction patterns.

    **2. AI/ML Decision Tree**

    Uses a machine learning model to classify accounts
    based on transaction features.
    """)

    st.divider()

    st.header("Project Limitations")

    

    st.markdown("""
    <div style="
        background: linear-gradient(110deg, #FFF0E0, #F5D6C5);
        border: 2px solid #B85C4A;
        border-left: 7px solid #B23A32;
        padding: 22px;
        border-radius: 12px;
        color: #4E342E;
    ">
        <h3 style="color:#A93226;">
            ⚠️ Project Limitations
        </h3>
        <p>MuleGuard currently uses synthetic data only.</p>
        <p>
            It is not connected to banks and cannot verify
            real accounts or confirm financial fraud.
        </p>
        <p>
            Its results are for educational demonstration,
            not real-world financial decisions.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.caption(
        "MuleGuard | Educational Demonstration Project"
    )
