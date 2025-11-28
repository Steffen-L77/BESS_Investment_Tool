###########################################
#   B2B BATTERY INVESTMENT MVP – STREAMLIT
#   Author: ChatGPT
###########################################

import streamlit as st
import pandas as pd
import numpy as np
import json

st.set_page_config(page_title="B2B Battery Investment Tool",
                   layout="wide")

##############################################
# --------- INITIAL DATA STRUCTURES ----------
##############################################

COUNTRIES = [
    "Germany", "Italy", "United Kingdom",
    "Spain", "France", "Belgium",
    "Netherlands", "Poland"
]

# ----------------------------------------------
# Regulation Database (placeholder, editable)
# ----------------------------------------------

REGULATIONS = {
    "Germany": {
        "grid_fees": "Medium",
        "market_access": "Full",
        "connection_time": 24,
        "reg_score": 0.78
    },
    "Italy": {
        "grid_fees": "Low",
        "market_access": "High",
        "connection_time": 18,
        "reg_score": 0.85
    },
    "United Kingdom": {
        "grid_fees": "Medium",
        "market_access": "High",
        "connection_time": 20,
        "reg_score": 0.80
    },
    "Spain": {
        "grid_fees": "High",
        "market_access": "Medium",
        "connection_time": 20,
        "reg_score": 0.70
    },
    "France": {
        "grid_fees": "Medium",
        "market_access": "Medium",
        "connection_time": 22,
        "reg_score": 0.68
    },
    "Belgium": {
        "grid_fees": "High",
        "market_access": "Medium",
        "connection_time": 26,
        "reg_score": 0.65
    },
    "Netherlands": {
        "grid_fees": "High",
        "market_access": "Medium",
        "connection_time": 28,
        "reg_score": 0.62
    },
    "Poland": {
        "grid_fees": "Low",
        "market_access": "Low",
        "connection_time": 30,
        "reg_score": 0.55
    },
}

# --------------------------------------------------
# Market Value / Revenue Inputs (simple MVP values)
# --------------------------------------------------

MARKET_VALUES = {
    "Germany": {"fcr": 75_000, "arbitrage": 45_000},
    "Italy": {"fcr": 90_000, "arbitrage": 55_000},
    "United Kingdom": {"fcr": 70_000, "arbitrage": 50_000},
    "Spain": {"fcr": 60_000, "arbitrage": 40_000},
    "France": {"fcr": 55_000, "arbitrage": 35_000},
    "Belgium": {"fcr": 58_000, "arbitrage": 30_000},
    "Netherlands": {"fcr": 50_000, "arbitrage": 28_000},
    "Poland": {"fcr": 45_000, "arbitrage": 27_000},
}

# --------------------------------------------------
# Project Pipeline (placeholder)
# --------------------------------------------------

PROJECTS = pd.DataFrame([
    ["Germany", "RWE BESS #1", 100, 200, "2027", "RWE"],
    ["Italy", "Enel Storage Hub", 80, 160, "2026", "Enel"],
    ["Spain", "Iberdrola FlexBattery", 50, 100, "2027", "Iberdrola"],
    ["United Kingdom", "Harmony Grid Battery", 150, 300, "2025", "Harmony Energy"],
], columns=["Country", "Project", "MW", "MWh", "COD", "Developer"])


##############################################
# --------- SCORING ENGINE -------------------
##############################################

def calculate_country_score(country):
    reg = REGULATIONS[country]["reg_score"]
    fcr_value = MARKET_VALUES[country]["fcr"] / 100_000  # normalize
    arbitrage_value = MARKET_VALUES[country]["arbitrage"] / 60_000

    # simple saturation proxy:
    pipeline_size = PROJECTS[PROJECTS["Country"] == country]["MW"].sum()
    saturation = 1 - min(pipeline_size / 500, 1)  # 500 MW saturation threshold

    score = (
        0.2 * reg +
        0.3 * fcr_value +
        0.3 * arbitrage_value +
        0.2 * saturation
    )

    return round(score * 100, 1)


##############################################
# --------- VALUE STACK SIMULATOR ------------
##############################################

def simulate_value_stack(country, mw, hours):
    fcr = MARKET_VALUES[country]["fcr"] * mw
    arbitrage = MARKET_VALUES[country]["arbitrage"] * mw * (hours / 2)

    total = fcr + arbitrage

    return {
        "FCR revenue": f"{fcr:,.0f} € / year",
        "Arbitrage revenue": f"{arbitrage:,.0f} € / year",
        "Total revenue": f"{total:,.0f} € / year"
    }


##############################################
# --------- STREAMLIT UI ---------------------
##############################################

st.title("🔋 B2B Battery Investment Decision Tool (MVP)")

tabs = st.tabs(["🏁 Country Ranking", "📘 Country Details",
                "📈 Revenue Simulator", "📂 Project Pipeline"])

##########################################################
# TAB 1 — COUNTRY RANKING
##########################################################

with tabs[0]:
    st.header("📊 Country Attractiveness Ranking")

    scores = {c: calculate_country_score(c) for c in COUNTRIES}
    df_scores = pd.DataFrame(scores.items(), columns=["Country", "Score"])
    df_scores = df_scores.sort_values(by="Score", ascending=False)

    st.dataframe(df_scores, use_container_width=True)

    st.subheader("Map View (Simple Heatmap)")
    st.map(pd.DataFrame({
        "lat": [52.5, 41.9, 54.8, 40.4, 48.8, 50.8, 52.3, 52.2],
        "lon": [13.4, 12.5, -1.5, -3.7, 2.3, 4.3, 5.2, 21.0],
        "Country": COUNTRIES
    }))

##########################################################
# TAB 2 — COUNTRY DETAIL PAGE
##########################################################

with tabs[1]:
    st.header("📘 Country Details")

    country = st.selectbox("Select a country", COUNTRIES)

    st.subheader("📝 Regulation Overview")
    st.json(REGULATIONS[country])

    st.subheader("💰 Market Values")
    st.json(MARKET_VALUES[country])

    st.subheader("📦 Existing Project Pipeline")
    st.dataframe(PROJECTS[PROJECTS["Country"] == country])

    st.subheader("⭐ Country Score")
    st.metric(label="Investment Score", value=calculate_country_score(country))

##########################################################
# TAB 3 — REVENUE SIMULATOR
##########################################################

with tabs[2]:
    st.header("📈 Battery Value-Stack Simulator")

    sim_country = st.selectbox("Country", COUNTRIES)
    mw = st.slider("Battery Size (MW)", 10, 200, 50)
    hours = st.slider("Storage Duration (hours)", 1, 4, 2)

    results = simulate_value_stack(sim_country, mw, hours)

    st.subheader("Revenue Output")
    st.json(results)

##########################################################
# TAB 4 — PROJECT PIPELINE
##########################################################

with tabs[3]:
    st.header("📂 Complete Project Pipeline")

    st.dataframe(PROJECTS, use_container_width=True)
