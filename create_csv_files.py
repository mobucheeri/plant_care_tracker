"""
Filename: create_csv_files.py
Description: Initialises empty CSV files for plants, care logs, and growth tracking.
Author: Mohamed Bucheeri
"""

import os
import pandas as pd

def create_base_csv_files(base_dir):
    """
    Creates the initial CSV structure for plant data, care logs, and growth tracking.
    Ensures data directory exists and writes empty CSVs with predefined columns.
    Args:
        base_dir (str): Base directory for the project (for example, project root path).
    Returns:
        None
    """
    # Define the data directory path
    data_dir = os.path.join(base_dir, "data")
    os.makedirs(data_dir, exist_ok=True)

    # Plants CSV setup
    plants_columns = [
        "plant_id",
        "plant_name",
        "species",
        "location",
        "date_acquired",
        "watering_frequency_days",
        "sunlight_needs",
        "plant_type",
        "photo_path"
    ]
    plants_df = pd.DataFrame(columns=plants_columns)
    plants_df.to_csv(os.path.join(data_dir, "plants.csv"), index=False)
    print("plants.csv created successfully")

    # Care Log CSV setup
    care_log_columns = [
        "log_id",
        "plant_id",
        "date",
        "activity_type",
        "notes"
    ]
    care_log_df = pd.DataFrame(columns=care_log_columns)
    care_log_df.to_csv(os.path.join(data_dir, "care_log.csv"), index=False)
    print("care_log.csv created successfully")

    # Growth CSV setup
    growth_columns = [
        "plant_id",
        "date",
        "height_cm",
        "width_cm",
        "notes"
    ]
    growth_df = pd.DataFrame(columns=growth_columns)
    growth_df.to_csv(os.path.join(data_dir, "growth.csv"), index=False)
    print("growth.csv created successfully")
    print("All CSV files created and initialised under:", data_dir)

# Script entry point
if __name__ == "__main__":
    base_dir = "/Users/mo/Desktop/GA Data Science/plant_care_tracker"
    create_base_csv_files(base_dir)