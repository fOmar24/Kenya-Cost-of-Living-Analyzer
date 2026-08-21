#  Kenya Cost of Living Analyzer ke 

##  Project Overview
This project is a comprehensive Kenya Cost of Living Analyzer that combines multiple data sources to provide real-time insights into household expenditure, inflation, food prices, fuel costs, and exchange rate impacts. It's designed as a data-science product with EDA capabilities, interactive visualizations, and a deployable dashboard.

## 🎯 Objectives

- Clean and explore Kenyan price data.
- Analyze long-term Nairobi staple-food price trends.
- Compare current fuel prices across Mombasa, Nairobi, Nakuru, Eldoret and Kisumu.
- Identify the products with the largest price movements.
- Build clear, reproducible visualizations.
- Establish a foundation for a future interactive cost-of-living dashboard.

## 📊 Data

### 1. FEWS NET Kenya staple-food prices

The project includes historical retail price observations for Nairobi covering:

- Bread
- Cow's Milk (Fresh, Pasteurized)
- Diesel
- Gasoline
- Refined Vegetable Oil
- Maize Meal

The supplied source data spans **January 2005 to May 2026**.

Source file supplied for this project:
`FEWS_NET_Staple_Food_Price_Data-csv.md`

### 2. Fuel-price snapshot

A separate 2026 fuel-price table supplied for this project covers:

- Mombasa
- Nairobi
- Nakuru
- Eldoret
- Kisumu

Products:

- PMS (Super Petrol)
- AGO (Diesel)
- IK (Kerosene)

> **Important:** This first version is an analytical prototype, not an official national Cost of Living Index. The FEWS dataset currently provides historical Nairobi observations, while the fuel table is a separate town-level snapshot. We keep the datasets separate rather than pretending they are directly comparable.

## 🔬 Questions

1. How have staple-food prices changed in Nairobi over time?
2. Which products are most expensive in the latest observation?
3. Which fuel type has the largest price difference between towns?
4. Which town has the highest/lowest observed fuel price?
5. What patterns can we identify before building a composite index?

## 🧰 Tech Stack

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Plotly
- Jupyter
- Streamlit

## 📁 Structure

```text
kenya-cost-of-living-analyzer/
├── data/
│   ├── raw/
│   │   ├── fews_kenya_staple_food_prices.csv
│   │   └── fuel_prices_major_towns.csv
│   └── processed/
│       ├── food_prices_clean.csv
│       ├── latest_nairobi_food_prices.csv
│       └── fuel_price_summary.csv
├── notebooks/
├── src/
│   └── analysis.py
├── visualizations/
├── requirements.txt
└── README.md
```
## for jupyter nootbook

## 🔧 Installation
'''Prerequisites
Python 3.8+
Anaconda or Miniconda (recommended)
Git                        
## Step 1: Clone the Repository
```bash
git clone https://github.com/yourusername/kenya-cost-of-living-analyzer.git
cd kenya-cost-of-living-analyzer
Step 2: Create Virtual Environment
```bash  
## Using conda
conda create -n cost_of_living python=3.9
conda activate cost_of_living  
# OR using venv
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
Step 3: Install Dependencies
'''bash
pip install -r requirements.txt



## ▶️ Run locally

```bash
git clone https://github.com/YOUR_USERNAME/kenya-cost-of-living-analyzer.git
cd kenya-cost-of-living-analyzer

python -m venv .venv

# Windows
.venv\Scripts\activate

# Linux / macOS
source .venv/bin/activate

pip install -r requirements.txt

python src/analysis.py
```

Generated charts will appear in:

```text
visualizations/
```
## 📊 Key Features
1. Weighted Inflation Calculation
Uses KIHBS 2021/22 expenditure weights (12 divisions)

Calculates MoM, YoY, and Annualized inflation

More accurate than using "All Items" CPI alone

2. Inflation Heatmap
Visualizes month-on-month inflation across all 12 divisions

Color-coded to identify patterns (Red = High inflation, Blue = Deflation)

Configurable date range (default: last 24 months)

3. Shock Detector
Identifies months where inflation spiked >2 standard deviations

Flags extreme price movements in specific divisions

Timeline view showing number of shocks per month

4. Food Price Monitor
Tracks 7 staple foods in Nairobi

Historical trends since 2005

Highlights food inflation vs overall inflation

5. Fuel Price Dashboard
Comparison of Petrol, Diesel, Kerosene across 5 cities

City-wise price variations

Real-time (latest EPRA cycle)

6. Exchange Rate Impact
Tracks USD/KES and other major currencies

Shows import cost pressure

Correlates with inflation trends

7. Custom Basket Builder
Users input their own expenditure weights

Calculates personal inflation rate

Compares to official national inflation

Reveals if user is affected more or less than average

8. Data Export
Exports cleaned datasets as CSV

Saves charts as HTML for embedding

Ready for further analysis or reporting

📈 Visualizations Included
Weighted CPI Trend - Line chart of overall inflation

All Divisions Overlay - Compare all 12 divisions on one chart

Inflation Heatmap - Monthly inflation matrix by division

Volatility Ranking - Most unstable divisions (6-month rolling std dev)

Food Price Trends - Individual charts for each staple food

Fuel Price Bar Chart - City comparison by product

Shock Timeline - Bar chart of shock frequency

Exchange Rate Dashboard - Latest rates and trends


## 📈 Planned upgrades

- Add KNBS CPI data by division/category.
- Add household expenditure data where an appropriate public source is available.
- Add more Kenyan towns/counties.
- Build a weighted Cost of Living Index.
- Add inflation-adjusted comparisons.
- Add income-to-cost affordability metrics.
- Build a Streamlit dashboard.
- Add interactive maps.
- Add automated data ingestion.

## ⚠️ Data limitations

The initial dataset does not represent every Kenyan household, town or expenditure category. Results should therefore be interpreted as exploratory analysis rather than an official national cost-of-living measure.

## 👩🏽‍💻 Author

**Farhiya Omar**

Building practical systems across:

`Data Science` • `AI` • `Web3` • `Backend` • `Analytics`

---

### Day 01 / 20

**Status:** 🟢 Building

> Build. Analyze. Learn. Ship.
