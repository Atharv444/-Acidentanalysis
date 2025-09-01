# Traffic Accident Analysis

This project analyzes traffic accident data from the **US Accidents Dataset** (7M+ records).  
Since the dataset is very large, this script loads only a **sample (first 500,000 rows)** for faster analysis.  
It provides insights into accident severity, time of day, weather conditions, states, and cities.

---

## 🚀 Features
- Cleans and preprocesses traffic accident data
- Converts time columns to datetime format
- Analyzes accident severity distribution
- Compares accidents by **Day vs Night**
- Identifies **top weather conditions** causing accidents
- Finds **top states and cities** with the highest accidents
- Visualizes results with **matplotlib charts**

---

## 📂 Project Structure
traffic-analysis/
│── analysis.py # Main analysis script
│── requirements.txt # Python dependencies
│── README.md # Project documentation
│── US_Accidents_Dec21_updated.csv # Dataset (not included, download separately)



---

## ⚡ Installation

1. Clone this repository or download the files.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
3. Download the dataset: Dataset: US Accidents (2016-2021)
4. Place the dataset (US_Accidents_Dec21_updated.csv) in the project folder.
5. Run the script with: python analysis.py


⚡ Performance Tip

The dataset is very large (7M+ rows).
By default, the script loads only 500,000 rows for faster execution.
If you want full dataset analysis, remove the nrows=500000 option in analysis.py:
df = pd.read_csv("US_Accidents_Dec21_updated.csv", usecols=use_cols, low_memory=False)
