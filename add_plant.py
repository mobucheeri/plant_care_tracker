"""
Filename: add_plant.py
Description: CLI script for adding new plants to the collection.
Author: Mohamed Bucheeri
"""

import pandas as pd
import os
from datetime import date

def add_new_plant(csv_path):
    """
    Adds a new plant to the plants.csv file using command-line input.
    Args:
        csv_path (str): File path to plants.csv
    Returns:
        None
    """
    # First, we load existing data or raise error if file not found
    if os.path.exists(csv_path):
        plants_df = pd.read_csv(csv_path)
    else:
        raise FileNotFoundError("plants.csv not found. Please create it first using create_csv_files.py.")

    # Second, we collect the user input
    plant_name = input("Enter plant name: ")
    species = input("Enter species: ")
    location = input("Enter location in home: ")
    date_acquired = input("Enter date acquired (YYYY-MM-DD): ")
    watering_frequency_days = int(input("Enter watering frequency (in days): "))
    sunlight_needs = input("Enter sunlight needs (Low / Medium / High): ")
    plant_type = input("Enter plant type: ")
    photo_path = input("Enter photo path (e.g., images/photo.jpg or leave blank): ")

    # Third, we determind the next plant_id
    plant_id = 1 if plants_df.empty else plants_df["plant_id"].max() + 1

    # Fourth, we create a new row as a dataframe
    new_plant = pd.DataFrame([{
        "plant_id": plant_id,
        "plant_name": plant_name,
        "species": species,
        "location": location,
        "date_acquired": date_acquired,
        "watering_frequency_days": watering_frequency_days,
        "sunlight_needs": sunlight_needs,
        "plant_type": plant_type,
        "photo_path": photo_path
    }])

    # Fifth, we append and save the updated data
    plants_df = pd.concat([plants_df, new_plant], ignore_index=True)
    plants_df.to_csv(csv_path, index=False)

    print(f"{plant_name} added successfully!")

# Sixth, we script the entry point
if __name__ == "__main__":
    csv_path = "/Users/mo/Desktop/GA Data Science/plant_care_tracker/data/plants.csv"
    add_new_plant(csv_path)