"""
Filename: app_project.py
Description: Streamlit app for tracking plant care schedules, growth, and seasonal activity.
Author: Mohamed Bucheeri
"""

import streamlit as st
import pandas as pd
import os
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from datetime import date, datetime, timedelta
from myutils import load_data

# File setup and initialisation
base_path = "/Users/mo/Desktop/GA Data Science/plant_care_tracker"
data_path = os.path.join(base_path, "data")
images_path = os.path.join(base_path, "images")

plants_csv = os.path.join(data_path, "plants.csv")
care_log_csv = os.path.join(data_path, "care_log.csv")
growth_csv = os.path.join(data_path, "growth.csv")

os.makedirs(data_path, exist_ok=True)
os.makedirs(images_path, exist_ok=True)

if not os.path.exists(plants_csv):
    pd.DataFrame(columns=[
        "plant_id", "plant_name", "species", "location",
        "date_acquired", "watering_frequency_days",
        "sunlight_needs", "plant_type", "photo_path"
    ]).to_csv(plants_csv, index=False)

if not os.path.exists(care_log_csv):
    pd.DataFrame(columns=["log_id", "plant_id", "date", "activity_type", "notes"]).to_csv(care_log_csv, index=False)

if not os.path.exists(growth_csv):
    pd.DataFrame(columns=["plant_id", "date", "height_cm", "width_cm", "notes"]).to_csv(growth_csv, index=False)

# Load data
plants_df, care_df = load_data(plants_csv, care_log_csv)
plants_df = plants_df.dropna(subset=["plant_name"])
growth_df = pd.read_csv(growth_csv)

# Streamlit setup
st.set_page_config(page_title="Plant Care Tracker", page_icon="🌿", layout="wide")
st.title("🌿 Plant Care Tracker")
st.caption("Track your houseplants’ growth, care schedule, and seasonal adjustments.")

# Seasonal reminders
today = datetime.today()
reminder_window = today + timedelta(days=3)
due_soon = []

def get_adjusted_frequency(plant):
    """Adjust watering frequency seasonally based on plant type and current month."""
    base_freq = int(plant.get("watering_frequency_days", 0) or 0)
    plant_type = str(plant.get("plant_type", "")).lower().strip()
    month = datetime.now().month
    if month in [12, 1, 2]:
        if "cactus" in plant_type or "succulent" in plant_type:
            factor = 2.0
        else:
            factor = 1.4
    elif month in [6, 7, 8]:
        if "tropical" in plant_type or "fern" in plant_type:
            factor = 0.7
        else:
            factor = 0.85
    elif month in [3, 4, 5]:
        factor = 1.0
    else:
        factor = 1.2
    return int(base_freq * factor) if base_freq > 0 else 0
for _, plant in plants_df.iterrows():
    freq = get_adjusted_frequency(plant)
    if freq == 0:
        continue
    logs = care_df[(care_df["plant_id"] == plant["plant_id"]) & (care_df["activity_type"] == "Watering")]
    try:
        if not logs.empty:
            last_watered = datetime.strptime(logs["date"].max(), "%d-%m-%Y")
        else:
            last_watered = datetime.strptime(plant["date_acquired"], "%d-%m-%Y")
    except Exception:
        continue
    next_due = last_watered + timedelta(days=freq)
    if today <= next_due <= reminder_window:
        due_soon.append((plant["plant_name"], next_due.strftime("%d-%m-%Y"), freq))
if due_soon:
    st.warning(f"💧 {len(due_soon)} plant(s) need watering soon:")
    for name, due, freq in due_soon:
        st.write(f"- **{name}**: next care due **{due}** (every {freq} days)")
else:
    st.success("🌿 All plants are currently on schedule!")

# Active seasonal caption
month = datetime.now().month
if month in [12, 1, 2]:
    st.caption("❄️ Winter Mode: Watering reduced for most plants -> cacti & succulents minimal.")
elif month in [6, 7, 8]:
    st.caption("☀️ Summer Mode: Tropical and ferns water more often due to high evaporation.")
elif month in [3, 4, 5]:
    st.caption("🌸 Spring Mode: Balanced watering -> new growth phase.")
else:
    st.caption("🍂 Autumn Mode: Gradual slowdown, moderate watering for temperate species.")

# Tabs
tab1, tab2, tab3, tab4, tab5, tab6, tab7, tab8 = st.tabs([
    "➕ Add New Plant",
    "🪴 Record Care Activity",
    "📋 View All Plants",
    "💧 Plants Due for Care",
    "🔍 Search Plants",
    "📈 Growth Tracker",
    "🩺 Diagnose Plant Problems",
    "🌦️ Seasonal Insights"
])

# Tab 1: Add a New Plant
with tab1:
    st.subheader("Add a New Plant")
    st.markdown("Fill in the details below to add a plant to your collection.")
    with st.form("add_plant_form", clear_on_submit=True):
        c1, c2 = st.columns(2)
        with c1:
            plant_name = st.text_input("Plant Name")
            species = st.text_input("Species")
            location = st.text_input("Location in Home")
            date_str = st.text_input("Date Acquired (DD-MM-YYYY)", value=date.today().strftime("%d-%m-%Y"))
            try:
                date_acquired = datetime.strptime(date_str, "%d-%m-%Y").date()
                date_valid = True
            except ValueError:
                st.error("Please enter a valid date in DD-MM-YYYY format (e.g., 10-11-2025).")
                date_valid = False
        with c2:
            watering_frequency_days = st.number_input("Watering Frequency (days)", min_value=1, step=1)
            sunlight_needs = st.selectbox("Sunlight Needs", ["Low", "Medium", "High"])
            plant_type = st.text_input("Plant Type (e.g., Tropical, Cactus)")
            uploaded_photo = st.file_uploader("Upload Plant Photo (optional)", type=["jpg", "jpeg", "png"])
            photo_path = None
            if uploaded_photo:
                photo_save_path = os.path.join(images_path, uploaded_photo.name)
                with open(photo_save_path, "wb") as f:
                    f.write(uploaded_photo.getbuffer())
                photo_path = f"images/{uploaded_photo.name}"
                st.image(photo_save_path, width=150, caption="Preview")
        submitted = st.form_submit_button("Add Plant 🌱")
    if submitted:
        if not plant_name.strip():
            st.error("Please enter a plant name.")
        elif not date_valid:
            st.error("Please correct the date format before submitting.")
        else:
            plant_id = 1 if plants_df.empty else plants_df["plant_id"].max() + 1
            formatted_date = date_acquired.strftime("%d-%m-%Y")
            new_row = pd.DataFrame([{
                "plant_id": plant_id,
                "plant_name": plant_name,
                "species": species,
                "location": location,
                "date_acquired": formatted_date,
                "watering_frequency_days": watering_frequency_days,
                "sunlight_needs": sunlight_needs,
                "plant_type": plant_type,
                "photo_path": photo_path if photo_path else ""
            }])
            plants_df = pd.concat([plants_df, new_row], ignore_index=True)
            plants_df.to_csv(plants_csv, index=False)
            st.success(f"Added **{plant_name}** (acquired on {formatted_date}) to your collection!")

# Tab 2: Record Care Activity
with tab2:
    st.subheader("Record a Care Activity")
    if plants_df.empty:
        st.info("No plants available. Please add a plant first.")
    else:
        with st.form("record_care_form", clear_on_submit=True):
            plant_selected = st.selectbox("Select Plant", plants_df["plant_name"])
            activity_type = st.radio("Activity Type", ["Watering", "Fertilizing", "Repotting", "Pruning"], horizontal=True)
            notes = st.text_area("Notes (optional)")
            submitted_care = st.form_submit_button("Save Activity 💧")
        if submitted_care:
            plant_id = int(plants_df.loc[plants_df["plant_name"] == plant_selected, "plant_id"].values[0])
            log_id = 1 if care_df.empty else care_df["log_id"].max() + 1
            today_str = datetime.today().strftime("%d-%m-%Y")
            new_log = pd.DataFrame([{
                "log_id": log_id,
                "plant_id": plant_id,
                "date": today_str,
                "activity_type": activity_type,
                "notes": notes
            }])
            care_df = pd.concat([care_df, new_log], ignore_index=True)
            care_df.to_csv(care_log_csv, index=False)
            st.success(f"Recorded {activity_type} for **{plant_selected}** on {today_str}.")

# Tab 3: View All Plants
with tab3:
    st.subheader("All Plants in Your Collection")
    if plants_df.empty:
        st.warning("No plants have been added yet.")
    else:
        for _, plant in plants_df.iterrows():
            with st.expander(f"🌱 {plant['plant_name']} — {plant['species']}"):
                cols = st.columns([1, 2])
                with cols[0]:
                    image_path = ""
                    if pd.notna(plant["photo_path"]) and plant["photo_path"]:
                        stored_path = str(plant["photo_path"]).strip()
                        if os.path.exists(stored_path):
                            image_path = stored_path
                        else:
                            abs_path = os.path.abspath(os.path.join(base_path, stored_path))
                            if os.path.exists(abs_path):
                                image_path = abs_path
                            else:
                                img_candidate = os.path.join(images_path, os.path.basename(stored_path))
                                if os.path.exists(img_candidate):
                                    image_path = img_candidate
                    if image_path:
                        st.image(image_path, width=200, caption=f"{plant['plant_name']}")
                    else:
                        st.image(
                            "https://cdn-icons-png.flaticon.com/512/616/616408.png",
                            width=150,
                            caption="No photo available"
                        )
                with cols[1]:
                    st.markdown(f"**Location:** {plant['location']}")
                    st.markdown(f"**Date Acquired:** {plant['date_acquired']}")
                    st.markdown(f"**Watering Frequency:** Every {plant['watering_frequency_days']} days")
                    st.markdown(f"**Sunlight Needs:** {plant['sunlight_needs']}")
                    st.markdown(f"**Plant Type:** {plant['plant_type']}")

                    logs = care_df[care_df["plant_id"] == plant["plant_id"]]
                    if not logs.empty:
                        st.markdown("**Recent Care History:**")
                        st.dataframe(
                            logs[["date", "activity_type", "notes"]]
                            .sort_values(by="date", ascending=False)
                        )
                    else:
                        st.info("No care history yet.")

# Tab 4: Plants Due for Care
with tab4:
    st.subheader("💧 Plants Due for Care (Seasonally Adjusted)")
    if plants_df.empty:
        st.info("No plants added yet.")
    else:
        due = []
        for _, plant in plants_df.iterrows():
            logs = care_df[(care_df["plant_id"] == plant["plant_id"]) &
                           (care_df["activity_type"] == "Watering")]
            freq = get_adjusted_frequency(plant)
            if not logs.empty:
                last = datetime.strptime(logs["date"].max(), "%d-%m-%Y")
                next_due = last + timedelta(days=freq)
                if today >= next_due:
                    due.append((
                        plant["plant_name"],
                        plant["species"],
                        plant["plant_type"],
                        freq,
                        next_due.strftime("%d-%m-%Y")
                    ))
            else:
                due.append((
                    plant["plant_name"],
                    plant["species"],
                    plant["plant_type"],
                    freq,
                    "Never watered"
                ))
        if due:
            df = pd.DataFrame(due, columns=[
                "Plant Name", "Species", "Plant Type", "Adjusted Frequency (days)", "Next Water Due"
            ])
            st.dataframe(df)
            st.caption("Seasonal and plant-type factors automatically applied.")
        else:
            st.success("All plants are up to date! 🌱")

# Tab 5: Search Plants
with tab5:
    st.subheader("🔍 Search Plants")
    query = st.text_input("Enter a plant name or location")
    if query:
        result = plants_df[plants_df.apply(lambda r: query.lower() in r.to_string().lower(), axis=1)]
        if not result.empty:
            st.dataframe(result)
        else:
            st.warning("No matching plants found.")

# Tab 6: Growth Tracker
with tab6:
    st.subheader("📈 Growth Tracker")
    with st.form("growth_form", clear_on_submit=True):
        if plants_df.empty:
            st.info("No plants available.")
        else:
            selected = st.selectbox("Select Plant", plants_df["plant_name"])
            g_date = st.text_input("Measurement Date (DD-MM-YYYY)", value=date.today().strftime("%d-%m-%Y"))
            try:
                g_date_parsed = datetime.strptime(g_date, "%d-%m-%Y").date()
                g_date_valid = True
            except ValueError:
                st.error("Please enter a valid date in DD-MM-YYYY format.")
                g_date_valid = False
            h = st.number_input("Height (cm)", min_value=0.0, step=0.1)
            w = st.number_input("Width (cm)", min_value=0.0, step=0.1)
            notes = st.text_area("Notes (optional)")
            submit = st.form_submit_button("Save Measurement 🌿")
        if submit and g_date_valid:
            pid = int(plants_df.loc[plants_df["plant_name"] == selected, "plant_id"].values[0])
            entry = pd.DataFrame([{
                "plant_id": pid,
                "date": g_date_parsed.strftime("%d-%m-%Y"),
                "height_cm": h,
                "width_cm": w,
                "notes": notes
            }])
            growth_df = pd.concat([growth_df, entry], ignore_index=True)
            growth_df.to_csv(growth_csv, index=False)
            st.success(f"Growth entry saved for **{selected}** on {g_date_parsed.strftime('%d-%m-%Y')}.")
    if not growth_df.empty:
        names = plants_df.set_index("plant_id")["plant_name"].to_dict()
        growth_df["plant_name"] = growth_df["plant_id"].map(names)
        selected_chart = st.selectbox("Select Plant to View Growth", growth_df["plant_name"].unique())
        data = growth_df[growth_df["plant_name"] == selected_chart].sort_values("date")
        data["date"] = pd.to_datetime(data["date"], format="%d-%m-%Y", errors="coerce")

        # Matplotlib line chart
        import matplotlib.dates as mdates
        fig, ax = plt.subplots(figsize=(8, 4))
        ax.plot(data["date"], data["height_cm"], color="#2E8B57", marker="o", linewidth=2.2, label="Height (cm)")
        ax.plot(data["date"], data["width_cm"], color="#D2691E", marker="s", linewidth=2.2, label="Width (cm)")
        ax.set_title(f"Growth Over Time – {selected_chart}", fontsize=13, fontweight="bold", pad=12)
        ax.set_xlabel("Date", fontsize=11)
        ax.set_ylabel("Measurement (cm)", fontsize=11)
        ax.xaxis.set_major_formatter(mdates.DateFormatter("%d-%b"))
        ax.tick_params(axis="x", rotation=30)
        ax.grid(True, linestyle="--", linewidth=0.6, alpha=0.5)
        ax.set_facecolor("#f9f9f9")
        ax.legend(frameon=True, shadow=True, loc="upper left")
        plt.tight_layout()
        st.pyplot(fig)
    else:
        st.info("No growth data recorded yet.")

# Tab 7: Diagnose Plant Problems
with tab7:
    st.subheader("🩺 Diagnose Plant Problems")
    if plants_df.empty:
        st.info("No plants available.")
    else:
        c1, c2 = st.columns(2)
        with c1:
            selected = st.selectbox("Select Plant", plants_df["plant_name"])
        with c2:
            symptom = st.selectbox("Observed Symptom", [
                "Yellow leaves", "Dry or crispy leaves", "Drooping or wilting",
                "Brown spots", "Mouldy soil", "Slow or stunted growth",
                "Pale leaves", "Falling leaves"
            ])
        st.markdown("---")
        if symptom:
            if symptom == "Yellow leaves":
                st.warning("Possible: Overwatering or poor drainage.")
            elif symptom == "Dry or crispy leaves":
                st.warning("Possible: Underwatering or low humidity.")
            elif symptom == "Drooping or wilting":
                st.warning("Possible: Too much or too little water.")
            elif symptom == "Brown spots":
                st.warning("Possible: Sunburn or inconsistent watering.")
            elif symptom == "Mouldy soil":
                st.warning("Possible: Overwatering or poor air circulation.")
            elif symptom == "Slow or stunted growth":
                st.warning("Possible: Nutrient deficiency or low light.")
            elif symptom == "Pale leaves":
                st.warning("Possible: Lack of nutrients or light.")
            elif symptom == "Falling leaves":
                st.warning("Possible: Stress from temperature change.")
        st.caption("General guidance only: always check species-specific care.")

# Tab 8: Seasonal Insights
with tab8:
    st.subheader("🌦️ Seasonal Insights Dashboard")
    month = datetime.now().month
    if month in [12, 1, 2]:
        season = "Winter"
        st.markdown("### ❄️ Winter Mode")
        st.caption("Reduced watering: cacti and succulents thrive with minimal moisture.")
    elif month in [6, 7, 8]:
        season = "Summer"
        st.markdown("### ☀️ Summer Mode")
        st.caption("High evaporation: tropical and fern plants need more frequent watering.")
    elif month in [3, 4, 5]:
        season = "Spring"
        st.markdown("### 🌸 Spring Mode")
        st.caption("Active growth phase: maintain moderate, consistent watering.")
    else:
        season = "Autumn"
        st.markdown("### 🍂 Autumn Mode")
        st.caption("Gradual slowdown: reduce watering for temperate species.")
    st.markdown("---")
    if plants_df.empty:
        st.info("No plants available yet.")
    else:
        if "base_watering_frequency_days" not in plants_df.columns:
            plants_df["base_watering_frequency_days"] = plants_df["watering_frequency_days"]
            plants_df.to_csv(plants_csv, index=False)
        seasonal_data = []
        for _, plant in plants_df.iterrows():
            adjusted = get_adjusted_frequency(plant)
            seasonal_data.append({
                "Plant Name": plant["plant_name"],
                "Plant Type": plant["plant_type"],
                "Base Frequency (days)": int(plant["base_watering_frequency_days"]),
                "Adjusted Frequency (days)": adjusted
            })
        seasonal_df = pd.DataFrame(seasonal_data)
        st.markdown(f"### Seasonal Adjustment Overview – **{season}**")
        st.dataframe(seasonal_df, use_container_width=True)
        st.caption("Adjustments are based on each plant’s type and seasonal climate factors.")
        st.markdown("### Apply Seasonal Adjustment")
        st.markdown(
            "This replaces your current watering frequencies with their **adjusted seasonal values** "
            "for the active season."
        )
        if st.button("Apply Seasonal Adjustment"):
            adjusted_df = plants_df.copy()
            for idx, plant in adjusted_df.iterrows():
                adjusted_df.loc[idx, "watering_frequency_days"] = get_adjusted_frequency(plant)
            adjusted_df.to_csv(plants_csv, index=False)
            st.success(f"Seasonal adjustments for **{season}** applied successfully!")
            st.caption("Your updated frequencies have been saved to `plants.csv`.")
        st.markdown("---")
        st.markdown("### Reset to Default Frequencies")
        st.caption("Revert all plants’ watering schedules to their original base frequencies.")
        if st.button("Reset to Original Frequencies"):
            if "base_watering_frequency_days" in plants_df.columns:
                reset_df = plants_df.copy()
                reset_df["watering_frequency_days"] = reset_df["base_watering_frequency_days"]
                reset_df.to_csv(plants_csv, index=False)
                st.success("All watering frequencies reset to their original base values.")
            else:
                st.warning("No base frequency data available to reset.")
        st.markdown("---")

        # Matplotlib Bar Chart
        st.markdown("### Frequency Comparison (Base vs Adjusted)")

        comparison_data = seasonal_df.melt(
            id_vars=["Plant Name"],
            value_vars=["Base Frequency (days)", "Adjusted Frequency (days)"],
            var_name="Frequency Type",
            value_name="Days"
        )
        fig, ax = plt.subplots(figsize=(8, 4))
        x = np.arange(len(seasonal_df["Plant Name"]))
        width = 0.35
        base_vals = seasonal_df["Base Frequency (days)"]
        adj_vals = seasonal_df["Adjusted Frequency (days)"]
        ax.bar(x - width/2, base_vals, width, color="#6B8E23", label="Base Frequency")
        ax.bar(x + width/2, adj_vals, width, color="#D2691E", label="Adjusted Frequency")
        ax.set_title(f"Base vs Adjusted Watering Frequency ({season})", fontsize=13, fontweight="bold", pad=10)
        ax.set_xlabel("Plant Name", fontsize=11)
        ax.set_ylabel("Frequency (days)", fontsize=11)
        ax.set_xticks(x)
        ax.set_xticklabels(seasonal_df["Plant Name"], rotation=30, ha="right")
        ax.grid(True, axis="y", linestyle="--", alpha=0.5)
        ax.set_facecolor("#f9f9f9")
        ax.legend(frameon=True, shadow=True, loc="upper right")
        plt.tight_layout()
        st.pyplot(fig)