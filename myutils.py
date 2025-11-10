"""
Filename: myutils.py
Description: Utility functions for loading and managing data files.
Author: Mohamed Bucheeri
"""

import pandas as pd
import os
from datetime import datetime

def load_data(plants_csv, care_log_csv):
    """
    Loads plant and care log data from CSV files, returning two pandas DataFrames.
    This function makes sure that even if a file does exist yet, the program
    continues running with no issues by returning an empty dataframe for that file.
    Args:
        plants_csv (str): File path to plants.csv
        care_log_csv (str): File path to care_log.csv
    Returns:
        tuple: A pair of pandas DataFrames:
            - plants_df: Contains plant records
            - care_df: Contains plant care logs
    """
    # Loding the plants data
    if os.path.exists(plants_csv):
        plants_df = pd.read_csv(plants_csv)
    else:
        plants_df = pd.DataFrame()
    # Loading the care log data
    if os.path.exists(care_log_csv):
        care_df = pd.read_csv(care_log_csv)
    else:
        care_df = pd.DataFrame()
    # Returning both of the dataframes
    return plants_df, care_df