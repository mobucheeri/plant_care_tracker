# **Plant Care Tracker**

**Author:** Mohamed Bucheeri  
**Bootcamp:** General Assembly Bahrain – Data Science Bootcamp 2025  
**Project:** Python Fundamentals Project – Plant Care Tracker  

A **Streamlit-based application** that helps plant enthusiasts track their houseplants’ growth, care schedule, and maintenance history.  
The app allows users to add plant details, record care activities, receive watering reminders, and monitor plant growth — all stored locally in CSV files for simplicity and persistence.

## **Description**

**Problem Statement:**  
Plant owners often forget when each plant was last watered, fertilised, or pruned.  
The **Plant Care Tracker** provides a clear, interactive digital dashboard to manage all aspects of plant care from one place.

**Goal:**  
Develop an interactive, CSV-based Python app using **Streamlit** and **Pandas**, incorporating **dynamic updates**, **seasonal logic**, and **visual features** that meet all *Python Fundamentals Project* requirements and stretch goals.

## **Features**

### **Core Functionality**
- **Add New Plants**  
  Input plant details (name, species, location, watering frequency, sunlight needs, plant type) and upload a photo.

- **Record Care Activities**  
  Log actions such as watering, fertilising, pruning, and repotting with notes and timestamps.

- **View All Plants**  
  Display a gallery of all plants with photos, attributes, and recorded care history.

- **Plants Due for Care**  
  Automatically calculates which plants need attention based on watering frequency, last activity, and seasonal adjustments.

- **Search Plants**  
  Quickly filter plants by name, location, or any keyword.

### **Stretch Goals Implemented**

- **Growth Tracker Tab**  
  Monitor plant height and width over time with a **Matplotlib line chart**, featuring labelled axes and date markers for each measurement.

- **Seasonal Adjustments**  
  The watering frequency automatically adapts based on both **season** and **plant type**:  
  - **Winter (Dec–Feb):** Slower watering, especially for cacti and succulents.  
  - **Summer (Jun–Aug):** Increased watering for tropical and high-humidity plants.  
  - **Spring & Autumn:** Moderate, balanced schedules.

- **Seasonal Insights Tab**  
  Allows users to:
  - View current seasonal adjustment logic and its effect on each plant.  
  - **Apply Adjustments** to update CSV data with seasonal watering schedules.  
  - **Reset Frequencies** to revert to original base values.  
  - Visualise base vs adjusted frequencies using **comparative bar charts**.

- **Automatic Care Reminders**  
  A banner at the top of the app displays real-time alerts for plants due for watering within the next 2–3 days.

- **Photo Upload System**  
  Upload and preview plant photos directly in the app. Files are stored in the `/images` folder, automatically named to prevent overwriting.

- **Data Persistence**  
  All data is stored in structured CSV files under the `/data` directory:
  - `plants.csv` — Plant information  
  - `care_log.csv` — Activity logs  
  - `growth.csv` — Growth measurements  

## **Technologies Used**
- **Languages & Libraries:** Python, Streamlit, Pandas, NumPy, Matplotlib  
- **Storage:** CSV-based local persistence  
- **IDE & Tools:** VS Code, Jupyter Notebook  
- **Version Control:** Git & GitHub  

## **Reflection**

### **What I Learned**
- Building a modular app with multiple scripts (`create_csv_files.py`, `myutils.py`, `app_project.py`).  
- Implementing CSV-based persistence for long-term data storage.  
- Integrating **Matplotlib** for growth and seasonal visualisations.  
- Applying realistic, season-dependent care adjustments programmatically.  
- Designing an intuitive **Streamlit** interface aligned with user needs.

### **Challenges**
- Handling empty CSVs safely to prevent crashes.  
- Managing consistent file paths between local testing and Streamlit runtime.  
- Integrating both growth and seasonal logic while maintaining code clarity.

## **Conclusion**
- **Repository:** [github.com/mobucheeri/plant_care_tracker](https://github.com/mobucheeri/plant_care_tracker)  
- **Tools Used:** Python, Streamlit, Pandas, NumPy, Matplotlib  
- **Year:** 2025
