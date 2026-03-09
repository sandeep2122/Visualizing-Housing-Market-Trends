# Patna Housing Market Trends Analysis
### Patna Realty Insights — Visualizing Housing Market Trends: Sale Prices & Features

---

## 📋 Project Overview

This project analyzes comprehensive Patna housing data to uncover key insights about factors influencing house prices and sales trends. Using Python for data preparation and Tableau for visualization, the analysis covers:

- **Total sales by years since renovation**
- **House age distribution by bathrooms, bedrooms (BHK), and floors**
- **Impact of renovations on house age and pricing**

### Key Stakeholders
- Real Estate Analysts
- Marketing Teams
- Company Executives

---

## 📁 Project Structure

```
housing_market_analysis/
├── generate_data.py              # Generates Patna housing dataset (500 records)
├── data_transformation.py        # Cleans & transforms data for Tableau
├── visualizations.py             # Creates all 4 scenario charts (Python/Matplotlib)
├── housing_raw_data.csv          # Raw generated data
├── housing_transformed_data.csv  # Tableau-ready transformed data
├── app.py                        # Flask web application server
├── templates/
│   ├── base.html                 # Dark glassmorphism base template
│   ├── index.html                # Home page
│   ├── dashboard.html            # Dashboard with 4 charts
│   ├── storyboard.html           # Data story page
│   └── performance.html          # Performance testing page
├── static/
│   └── images/                   # Generated visualization PNGs
│       ├── scenario1_overview.png
│       ├── scenario2_sales_by_renovation.png
│       ├── scenario3_age_renovation_pie.png
│       └── scenario4_age_by_features.png
└── README.md
```

---

## 🚀 How to Run

### Prerequisites
```bash
pip install pandas numpy matplotlib flask
```

### Step 1: Generate Data
```bash
python generate_data.py
```
Creates `housing_raw_data.csv` with 500 Patna housing records (INR prices, Patna localities & PIN codes).

### Step 2: Transform Data
```bash
python data_transformation.py
```
Cleans data and produces `housing_transformed_data.csv` with computed columns:
- `house_age` — Age of the house (2024 - year built)
- `years_since_renovation` — Years since last renovation
- `renovation_status` — "Renovated" or "Not Renovated"
- `age_group` — Categorical age bins
- `price_category` — Price range bins (₹ Lakhs/Crore)

### Step 3: Generate Visualizations
```bash
python visualizations.py
```
Creates 4 charts in the `static/images/` folder.

### Step 4: Tableau Import
Import `housing_transformed_data.csv` into Tableau Desktop to build interactive dashboards.

### Step 5: Web Integration (Flask)
```bash
python app.py
```
Open your browser and navigate to `http://127.0.0.1:5001/` to view the integrated dashboard.

---

## 📚 Tableau & Analysis Concepts

### Core Visual Presentation
- **Dashboard**: A graphical user interface (GUI) displaying information and data in an organized, easy-to-read format.
- **Storyboard**: A visual sequence of events guiding the viewer through a data narrative.
- **Web Integration**: Embedding interactive Tableau visualizations into a custom web app (Flask).

### Performance Testing & Data Preparation
- **Data Preparation**: Cleaning, transforming, filtering, and verifying data accuracy.
- **Amount of Data Loaded**: Volume of data imported into Tableau; impacts processing speed.
- **Utilization of Filters**: Selective data extraction based on pre-calculated categories.

---

## 📊 Scenarios

| # | Scenario | Chart Type | Description |
|---|----------|-----------|-------------|
| 1 | Overall Data Overview | KPI Cards | Record count, avg price (₹), total basement area |
| 2 | Sales by Years Since Renovation | Histogram | Sales distribution by renovation recency |
| 3 | House Age by Renovation Status | Pie Chart | Age distribution & renovation proportions |
| 4 | Age by Bathrooms/Bedrooms/Floors | Grouped Bar | Feature distribution across house age groups |

---

## 📦 Dataset Columns

| Column | Description |
|--------|-------------|
| `id` | Unique identifier |
| `date` | Sale date |
| `price` | Sale price (₹ INR) |
| `bedrooms` | Number of bedrooms (BHK) |
| `bathrooms` | Number of bathrooms |
| `sqft_living` | Living area (sq ft) |
| `sqft_lot` | Lot area (sq ft) |
| `floors` | Number of floors |
| `park_facing` | Park-facing property (0/1) |
| `view` | View rating (0-4) |
| `condition` | Condition rating (1-5) |
| `grade` | Grade rating (3-13) |
| `locality` | Patna locality name |
| `pincode` | Patna PIN code |
| `yr_built` | Year built |
| `yr_renovated` | Year renovated (0 = never) |
| `house_age` | *Computed* — House age in years |
| `years_since_renovation` | *Computed* — Years since renovation |
| `renovation_status` | *Computed* — Renovated/Not Renovated |
| `age_group` | *Computed* — Age category |
| `price_category` | *Computed* — Price range bin (₹ Lakhs) |

---

*Built for Patna Realty Insights — Housing Market Analysis, Bihar, India*
