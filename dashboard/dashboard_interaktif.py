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
# --------------------------------------------------
st.sidebar.header("Filter Dashboard")

available_seasons = sorted(
    main_data["season_label"].dropna().astype(str).unique().tolist()
)
selected_seasons = st.sidebar.multiselect(
    "Pilih musim",
    options=available_seasons,
    default=available_seasons,
    help="Pilih satu atau beberapa musim untuk memfilter seluruh ringkasan dan grafik.",
)

if not selected_seasons:
    st.warning("Pilih minimal satu musim agar dashboard dapat menampilkan data.")
    st.stop()

# Apply the same season selection to daily and hourly datasets.
main_data = main_data[
    main_data["season_label"].astype(str).isin(selected_seasons)
].copy()
hour_data = hour_data[
    hour_data["season_label"].astype(str).isin(selected_seasons)
].copy()

if main_data.empty or hour_data.empty:
    st.warning("Tidak ada data untuk kombinasi filter yang dipilih.")
    st.stop()


# --------------------------------------------------
# KPI metrics
# --------------------------------------------------
total_rentals = int(main_data["cnt"].sum())
registered_rentals = int(main_data["registered"].sum())
casual_rentals = int(main_data["casual"].sum())
average_daily_rentals = float(main_data["cnt"].mean())

st.subheader("Ringkasan Penyewaan")

kpi1, kpi2, kpi3, kpi4 = st.columns(4)
kpi1.metric("Total Rentals", f"{total_rentals:,}")
kpi2.metric("Registered Rentals", f"{registered_rentals:,}")
kpi3.metric("Casual Rentals", f"{casual_rentals:,}")
kpi4.metric("Average Daily Rentals", f"{average_daily_rentals:,.0f}")


# --------------------------------------------------
# Chart 1: Average rentals by hour and day type
# --------------------------------------------------
st.subheader("1. Rata-rata Penyewaan Berdasarkan Jam")

hourly_summary = (
    hour_data.groupby(["day_type", "hr"], as_index=False)["cnt"]
    .mean()
)

fig1, ax1 = plt.subplots(figsize=(11, 5))

for day_type in hourly_summary["day_type"].dropna().unique():
    subset = (
        hourly_summary[hourly_summary["day_type"] == day_type]
        .sort_values("hr")
    )
    ax1.plot(
        subset["hr"],
        subset["cnt"],
        marker="o",
        linewidth=2,
        label=str(day_type),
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
# Chart 2: Average rentals by season
# --------------------------------------------------
st.subheader("2. Rata-rata Penyewaan Berdasarkan Musim")

season_summary = (
    main_data.groupby("season_label", as_index=False)["cnt"]
    .mean()
    .sort_values("cnt", ascending=False)
)

fig2, ax2 = plt.subplots(figsize=(9, 4.5))
ax2.bar(season_summary["season_label"].astype(str), season_summary["cnt"])
ax2.set_title("Average Bike Rentals by Season")
ax2.set_xlabel("Season")
ax2.set_ylabel("Average Rentals")
ax2.grid(axis="y", alpha=0.3)
fig2.tight_layout()
st.pyplot(fig2)
plt.close(fig2)


# --------------------------------------------------
# Chart 3: Average rentals by weather
# --------------------------------------------------
st.subheader("3. Rata-rata Penyewaan Berdasarkan Kondisi Cuaca")

weather_summary = (
    main_data.groupby("weather_label", as_index=False)["cnt"]
    .mean()
    .sort_values("cnt", ascending=False)
)

fig3, ax3 = plt.subplots(figsize=(9, 4.5))
ax3.bar(weather_summary["weather_label"].astype(str), weather_summary["cnt"])
ax3.set_title("Average Bike Rentals by Weather Condition")
ax3.set_xlabel("Weather Condition")
ax3.set_ylabel("Average Rentals")
ax3.tick_params(axis="x", rotation=15)
ax3.grid(axis="y", alpha=0.3)
fig3.tight_layout()
st.pyplot(fig3)
plt.close(fig3)


# --------------------------------------------------
# Business insights
# --------------------------------------------------
st.subheader("Business Insights")

# Identify workday and non-workday groups from the category labels.
day_type_values = hourly_summary["day_type"].astype(str).str.lower()
workday_mask = day_type_values.str.contains(
    r"working|workday|hari kerja", regex=True, na=False
)

workday_rows = hourly_summary[workday_mask]
non_workday_rows = hourly_summary[~workday_mask]

if not workday_rows.empty:
    peak_workday = workday_rows.loc[workday_rows["cnt"].idxmax()]
    st.write(
        f"- Puncak rata-rata penyewaan pada hari kerja terjadi pukul "
        f"**{int(peak_workday['hr']):02d}.00** dengan sekitar "
        f"**{peak_workday['cnt']:.2f} penyewaan**."
    )
else:
    st.info(
        "Insight hari kerja tidak ditampilkan karena label day_type pada "
        "hour_data.csv tidak teridentifikasi sebagai kategori hari kerja."
    )

if not non_workday_rows.empty:
    peak_non_workday = non_workday_rows.loc[non_workday_rows["cnt"].idxmax()]
    st.write(
        f"- Puncak rata-rata penyewaan pada hari libur/akhir pekan terjadi "
        f"pukul **{int(peak_non_workday['hr']):02d}.00** dengan sekitar "
        f"**{peak_non_workday['cnt']:.2f} penyewaan**."
    )

if not season_summary.empty:
    best_season = season_summary.iloc[0]
    st.write(
        f"- Musim dengan rata-rata penyewaan tertinggi adalah "
        f"**{best_season['season_label']}** "
        f"({best_season['cnt']:.2f} penyewaan)."
    )

if not weather_summary.empty:
    best_weather = weather_summary.iloc[0]
    st.write(
        f"- Kondisi cuaca dengan rata-rata penyewaan tertinggi adalah "
        f"**{best_weather['weather_label']}** "
        f"({best_weather['cnt']:.2f} penyewaan)."
    )


# --------------------------------------------------
# Footer
# --------------------------------------------------
st.markdown("---")
st.caption("Bike Sharing Data Analytics | Data periode 2011–2012")
