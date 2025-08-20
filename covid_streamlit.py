import streamlit as st
import pandas as pd
import plotly.express as px

# -------------------------------
# Load data
# -------------------------------
covid_data = pd.read_csv("WHO-COVID-19-global-daily-data.csv")
covid_data['Date_reported'] = pd.to_datetime(covid_data['Date_reported'])

# -------------------------------
# Function to map month to season
# -------------------------------
def get_season(month):
    if month in [12, 1, 2]:
        return 'Winter'
    elif month in [3, 4, 5]:
        return 'Spring'
    elif month in [6, 7, 8]:
        return 'Summer'
    else:
        return 'Autumn'

# Add season column
covid_data['season'] = covid_data['Date_reported'].dt.month.apply(get_season)

# -------------------------------
# Sidebar filters
# -------------------------------
st.sidebar.header("Filters")

# Region filter
region = st.sidebar.selectbox("🌍 Select WHO Region", ["All"] + sorted(covid_data["WHO_region"].dropna().unique()))

# Country filter depends on region
if region != "All":
    available_countries = covid_data[covid_data["WHO_region"] == region]["Country"].unique()
else:
    available_countries = covid_data["Country"].unique()

country = st.sidebar.selectbox("🏳️ Select Country", ["All"] + sorted(available_countries))

# Season filter
season = st.sidebar.selectbox("🍂 Select Season", ["All", "Winter", "Spring", "Summer", "Autumn"])

# Moving average window
ma_window = st.sidebar.slider("📉 Moving Average Window (days)", min_value=3, max_value=30, value=7, step=1)

# -------------------------------
# Apply filters
# -------------------------------
df = covid_data.copy()
if region != "All":
    df = df[df["WHO_region"] == region]
if country != "All":
    df = df[df["Country"] == country]
if season != "All":
    df = df[df["season"] == season]

# -------------------------------
# Main Dashboard
# -------------------------------
st.title("📊 COVID-19 Summary Dashboard")

if not df.empty:
    # Calculate totals
    total_cases = int(df["New_cases"].sum())
    total_deaths = int(df["New_deaths"].sum())
    cfr = round((total_deaths / total_cases) * 100, 2) if total_cases > 0 else 0

    # Display metrics
    col1, col2, col3 = st.columns(3)
    col1.metric("🌍 Total Cases", f"{total_cases:,}")
    col2.metric("☠️ Total Deaths", f"{total_deaths:,}")
    col3.metric("📉 CFR (%)", f"{cfr}%")

    # --- Trend over time: Daily Cases ---
    daily_cases = df.groupby("Date_reported").agg(
        daily_cases=("New_cases", "sum")
    ).reset_index()
    daily_cases[f"{ma_window}d_MA"] = daily_cases["daily_cases"].rolling(window=ma_window).mean()

    fig_cases = px.line(
        daily_cases, x="Date_reported", y=["daily_cases", f"{ma_window}d_MA"],
        title=f"📈 Daily New COVID-19 Cases (with {ma_window}-day Moving Average)",
        labels={"value": "Number of Cases", "Date_reported": "Date", "variable": "Metric"},
        color_discrete_map={
            "daily_cases": "#1f77b4",   # Blue
            f"{ma_window}d_MA": "#2ca02c"   # Green
        }
    )
    st.plotly_chart(fig_cases)

    # --- Trend over time: Daily Deaths ---
    daily_deaths = df.groupby("Date_reported").agg(
        daily_deaths=("New_deaths", "sum")
    ).reset_index()
    daily_deaths[f"{ma_window}d_MA"] = daily_deaths["daily_deaths"].rolling(window=ma_window).mean()

    fig_deaths = px.line(
        daily_deaths, x="Date_reported", y=["daily_deaths", f"{ma_window}d_MA"],
        title=f"☠️ Daily COVID-19 Deaths (with {ma_window}-day Moving Average)",
        labels={"value": "Number of Deaths", "Date_reported": "Date", "variable": "Metric"},
        color_discrete_map={
            "daily_deaths": "#d62728",   # Red
            f"{ma_window}d_MA": "#ff7f0e"   # Orange
        }
    )
    st.plotly_chart(fig_deaths)

else:
    st.warning("⚠️ No data available for the selected filters.")
