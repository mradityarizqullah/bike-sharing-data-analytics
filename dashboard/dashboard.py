from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st


# --------------------------------------------------
# Page configuration
# --------------------------------------------------
st.set_page_config(
    page_title="Bike Sharing Dashboard",
    page_icon="🚲",
    layout="wide",
)

st.title("🚲 Bike Sharing Data Analytics Dashboard")
st.markdown(
    "Dashboard ini menyajikan pola penyewaan sepeda berdasarkan waktu, "
    "musim, kondisi cuaca, dan jenis pengguna."
)


# --------------------------------------------------
# Load data
# CSV files must be in the same folder as this script.
# --------------------------------------------------
BASE_DIR = Path(__file__).resolve().parent
MAIN_DATA_PATH = BASE_DIR / "main_data.csv"
HOUR_DATA_PATH = BASE_DIR / "hour_data.csv"


@st.cache_data
def load_data():
    main_df = pd.read_csv(MAIN_DATA_PATH)
    hour_df = pd.read_csv(HOUR_DATA_PATH)
    return main_df, hour_df


try:
    main_data, hour_data = load_data()
except FileNotFoundError as error:
    st.error(
        "File dataset tidak ditemukan. Pastikan main_data.csv dan "
        "hour_data.csv berada satu folder dengan dashboard.py."
    )
    st.exception(error)
    st.stop()


# --------------------------------------------------
# Validate required columns
# --------------------------------------------------
required_main = {
    "cnt",
    "registered",
    "casual",
    "season_label",
    "weather_label",
}
required_hour = {"hr", "cnt", "day_type"}

missing_main = required_main.difference(main_data.columns)
missing_hour = required_hour.difference(hour_data.columns)

if missing_main or missing_hour:
    st.error(
        "Kolom dataset belum sesuai. "
        f"Kolom yang kurang pada main_data.csv: {sorted(missing_main)}. "
        f"Kolom yang kurang pada hour_data.csv: {sorted(missing_hour)}."
    )
    st.stop()


# --------------------------------------------------
# Prepare numeric columns
# --------------------------------------------------
for column in ["cnt", "registered", "casual"]:
    main_data[column] = pd.to_numeric(main_data[column], errors="coerce")

for column in ["hr", "cnt"]:
    hour_data[column] = pd.to_numeric(hour_data[column], errors="coerce")

main_data = main_data.dropna(
    subset=["cnt", "registered", "casual", "season_label", "weather_label"]
)
hour_data = hour_data.dropna(subset=["hr", "cnt", "day_type"])


if main_data.empty or hour_data.empty:
    st.error("Dataset tidak memiliki baris valid untuk ditampilkan.")
    st.stop()


# --------------------------------------------------
# Interactive filter
