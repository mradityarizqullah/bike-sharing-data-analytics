
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st


# --------------------------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------------------------
st.set_page_config(
    page_title="Bike Sharing Dashboard",
    page_icon="🚲",
    layout="wide"
)

st.title("🚲 Bike Sharing Data Analytics Dashboard")
st.markdown(
    "Dashboard interaktif untuk menganalisis pola penyewaan sepeda "
    "berdasarkan waktu, musim, kondisi cuaca, dan jenis pengguna."
)


# --------------------------------------------------
# 2. LOAD DATA
# --------------------------------------------------
BASE_DIR = Path(__file__).resolve().parent

MAIN_DATA_PATH = BASE_DIR / "main_data.csv"
HOUR_DATA_PATH = BASE_DIR / "hour_data.csv"


@st.cache_data
def load_data():
    main_df = pd.read_csv(MAIN_DATA_PATH)
    hour_df = pd.read_csv(HOUR_DATA_PATH)

    main_df["dteday"] = pd.to_datetime(main_df["dteday"])
    hour_df["dteday"] = pd.to_datetime(hour_df["dteday"])

    return main_df, hour_df


try:
    main_data, hour_data = load_data()

except FileNotFoundError as error:
    st.error(
        "Dataset tidak ditemukan. Pastikan main_data.csv dan "
        "hour_data.csv berada satu folder dengan dashboard.py."
    )
    st.exception(error)
    st.stop()


# --------------------------------------------------
# 3. VALIDATE DATA
# --------------------------------------------------
required_main = {
    "dteday", "cnt", "registered", "casual",
    "season_label", "weather_label"
}

required_hour = {
    "dteday", "hr", "cnt", "day_type"
}

missing_main = required_main.difference(main_data.columns)
missing_hour = required_hour.difference(hour_data.columns)

if missing_main or missing_hour:
    st.error(
        f"Kolom main_data.csv yang kurang: {sorted(missing_main)}\n\n"
        f"Kolom hour_data.csv yang kurang: {sorted(missing_hour)}"
    )
    st.stop()


# --------------------------------------------------
# 4. INTERACTIVE DATE FILTER
# --------------------------------------------------
st.sidebar.header("Filter Data")

min_date = main_data["dteday"].min().date()
max_date = main_data["dteday"].max().date()

selected_dates = st.sidebar.date_input(
    "Pilih Rentang Tanggal",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

if isinstance(selected_dates, tuple) and len(selected_dates) == 2:
    start_date, end_date = selected_dates
else:
    start_date = selected_dates
    end_date = selected_dates

if start_date > end_date:
    st.error("Tanggal awal tidak boleh melebihi tanggal akhir.")
    st.stop()

start_timestamp = pd.Timestamp(start_date)
end_timestamp = pd.Timestamp(end_date)

# Filter daily data
filtered_main = main_data[
    (main_data["dteday"] >= start_timestamp) &
    (main_data["dteday"] <= end_timestamp)
].copy()

# Filter hourly data
filtered_hour = hour_data[
    (hour_data["dteday"] >= start_timestamp) &
    (hour_data["dteday"] <= end_timestamp)
].copy()

if filtered_main.empty or filtered_hour.empty:
    st.warning("Tidak terdapat data pada rentang tanggal tersebut.")
    st.stop()

st.sidebar.caption(
    f"Periode: {start_date.strftime('%d %b %Y')} - "
    f"{end_date.strftime('%d %b %Y')}"
)


# --------------------------------------------------
# 5. KPI METRICS
# --------------------------------------------------
total_rentals = int(filtered_main["cnt"].sum())
registered_rentals = int(filtered_main["registered"].sum())
casual_rentals = int(filtered_main["casual"].sum())
average_daily_rentals = float(filtered_main["cnt"].mean())

st.subheader("Ringkasan Penyewaan")

kpi1, kpi2, kpi3, kpi4 = st.columns(4)

kpi1.metric("Total Rentals", f"{total_rentals:,}")
kpi2.metric("Registered Rentals", f"{registered_rentals:,}")
kpi3.metric("Casual Rentals", f"{casual_rentals:,}")
kpi4.metric("Average Daily Rentals", f"{average_daily_rentals:,.0f}")


# --------------------------------------------------
# 6. CHART 1: RENTALS BY HOUR
# --------------------------------------------------
st.subheader("1. Pola Penyewaan Berdasarkan Jam")

hourly_summary = (
    filtered_hour.groupby(["day_type", "hr"], as_index=False)["cnt"]
    .mean()
)

fig1, ax1 = plt.subplots(figsize=(11, 5))

for day_type in hourly_summary["day_type"].dropna().unique():

    subset = hourly_summary[
        hourly_summary["day_type"] == day_type
    ].sort_values("hr")

    ax1.plot(
        subset["hr"],
        subset["cnt"],
        marker="o",
        linewidth=2,
        label=str(day_type)
    )

ax1.set_title("Average Bike Rentals by Hour and Day Type")
ax1.set_xlabel("Hour of the Day")
ax1.set_ylabel("Average Rentals")
ax1.set_xticks(range(24))
ax1.legend(title="Day Type")
ax1.grid(True, alpha=0.3)

fig1.tight_layout()
st.pyplot(fig1)
plt.close(fig1)


# --------------------------------------------------
# 7. CHART 2: RENTALS BY SEASON
# --------------------------------------------------
st.subheader("2. Rata-rata Penyewaan Berdasarkan Musim")

season_order = ["Spring", "Summer", "Fall", "Winter"]

season_summary = (
    filtered_main.groupby("season_label", as_index=False)["cnt"]
    .mean()
)

season_summary["season_label"] = pd.Categorical(
    season_summary["season_label"],
    categories=season_order,
    ordered=True
)

season_summary = season_summary.sort_values("season_label")

fig2, ax2 = plt.subplots(figsize=(9, 4.5))

bars2 = ax2.bar(
    season_summary["season_label"].astype(str),
    season_summary["cnt"]
)

ax2.bar_label(bars2, fmt="%.0f", padding=3)
ax2.set_title("Average Bike Rentals by Season")
ax2.set_xlabel("Season")
ax2.set_ylabel("Average Rentals")
ax2.grid(axis="y", alpha=0.3)

fig2.tight_layout()
st.pyplot(fig2)
plt.close(fig2)


# --------------------------------------------------
# 8. CHART 3: RENTALS BY WEATHER
# --------------------------------------------------
st.subheader("3. Rata-rata Penyewaan Berdasarkan Kondisi Cuaca")

weather_summary = (
    filtered_main.groupby("weather_label", as_index=False)["cnt"]
    .mean()
    .sort_values("cnt", ascending=False)
)

fig3, ax3 = plt.subplots(figsize=(9, 4.5))

bars3 = ax3.bar(
    weather_summary["weather_label"].astype(str),
    weather_summary["cnt"]
)

ax3.bar_label(bars3, fmt="%.0f", padding=3)
ax3.set_title("Average Bike Rentals by Weather Condition")
ax3.set_xlabel("Weather Condition")
ax3.set_ylabel("Average Rentals")
ax3.tick_params(axis="x", rotation=15)
ax3.grid(axis="y", alpha=0.3)

fig3.tight_layout()
st.pyplot(fig3)
plt.close(fig3)


# --------------------------------------------------
# 9. FOOTER
# --------------------------------------------------
st.markdown("---")
st.caption(
    "Bike Sharing Data Analytics | Data periode 2011–2012"
)
