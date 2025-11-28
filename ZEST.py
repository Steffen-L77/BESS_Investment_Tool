############################################################
#   STREAMLIT APP — REGULATION DATABASE + EDITOR (STEP 1)
#   This version includes:
#   - Editable regulation database
#   - JSON persistent storage
#   - Regulation viewer + admin editor
############################################################

import streamlit as st
import json
import os

st.set_page_config(page_title="B2B Battery — Regulation DB", layout="wide")

############################################################
# --------- Storage Location for Regulation DB -------------
############################################################

REG_DB_FILE = "regulations.json"

# If no file exists → create it
DEFAULT_DATA = {
    "Germany": {
        "storage_definition": "Storage is non-consuming asset",
        "grid_fees": "Medium",
        "market_access": "Full",
        "connection_time": 24,
        "curtailment_compensation": "Yes",
        "value_stacking_allowed": True
    },
    "Italy": {
        "storage_definition": "Storage classified as dispatchable",
        "grid_fees": "Low",
        "market_access": "High",
        "connection_time": 18,
        "curtailment_compensation": "Yes",
        "value_stacking_allowed": True
    },
    "United Kingdom": {
        "storage_definition": "Storage exempt from double-charging",
        "grid_fees": "Medium",
        "market_access": "High",
        "connection_time": 20,
        "curtailment_compensation": "No",
        "value_stacking_allowed": True
    },
    "Spain": {
        "storage_definition": "Storage recognized in grid code",
        "grid_fees": "High",
        "market_access": "Medium",
        "connection_time": 20,
        "curtailment_compensation": "Partial",
        "value_stacking_allowed": True
    }
}

############################################################
# --------- Helper Functions ------------------------------
############################################################

def load_database():
    """Load regulation DB from JSON file."""
    if not os.path.exists(REG_DB_FILE):
        with open(REG_DB_FILE, "w") as f:
            json.dump(DEFAULT_DATA, f, indent=4)
        return DEFAULT_DATA

    with open(REG_DB_FILE, "r") as f:
        return json.load(f)


def save_database(data):
    """Save regulation DB to JSON file."""
    with open(REG_DB_FILE, "w") as f:
        json.dump(data, f, indent=4)


############################################################
# --------- APP LAYOUT ------------------------------------
############################################################

st.title("🔋 Regulation Database — B2B Battery Investment Tool")

# Load DB
db = load_database()

tabs = st.tabs(["📘 Browse Regulation Data", "🛠 Admin Editor"])

############################################################
# --------- TAB 1: Browse Regulations ----------------------
############################################################

with tabs[0]:
    st.header("📘 Country Regulation Overview")

    selected_country = st.selectbox("Select a country", list(db.keys()))

    st.subheader(f"⚖ Regulation Details — {selected_country}")
    st.json(db[selected_country])

############################################################
# --------- TAB 2: Admin Editor ---------------------------
############################################################

with tabs[1]:
    st.header("🛠 Regulation Editor (Admin)")

    password = st.text_input("Enter admin password", type="password")

    if password != "admin123":
        st.warning("Enter password: **admin123** to make changes.")
        st.stop()

    st.success("Admin mode activated!")

    country = st.selectbox("Select country to edit", list(db.keys()))

    st.subheader(f"Editing regulations for {country}")

    # Editable fields
    with st.form(f"edit_{country}"):

        storage_definition = st.text_area(
            "Storage Definition",
            value=db[country].get("storage_definition", "")
        )

        grid_fees = st.selectbox(
            "Grid Fees",
            ["Low", "Medium", "High"],
            index=["Low", "Medium", "High"].index(db[country]["grid_fees"])
        )

        market_access = st.selectbox(
            "Market Access",
            ["Low", "Medium", "High", "Full"],
            index=["Low", "Medium", "High", "Full"].index(db[country]["market_access"])
        )

        connection_time = st.number_input(
            "Connection Time (months)",
            1, 60,
            db[country]["connection_time"]
        )

        curtailment = st.selectbox(
            "Curtailment Compensation",
            ["Yes", "No", "Partial"],
            index=["Yes", "No", "Partial"].index(db[country]["curtailment_compensation"])
        )

        stacking = st.checkbox(
            "Value Stacking Allowed",
            value=db[country]["value_stacking_allowed"]
        )

        submitted = st.form_submit_button("💾 Save Changes")

        if submitted:
            db[country] = {
                "storage_definition": storage_definition,
                "grid_fees": grid_fees,
                "market_access": market_access,
                "connection_time": connection_time,
                "curtailment_compensation": curtailment,
                "value_stacking_allowed": stacking
            }

            save_database(db)
            st.success(f"Regulation data for {country} saved!")



