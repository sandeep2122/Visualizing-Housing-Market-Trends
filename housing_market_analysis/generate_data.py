"""
Patna Housing Market Data Generator
Generates a realistic sample housing dataset for Patna city's market analysis.
"""

import pandas as pd
import numpy as np
import os
from datetime import datetime, timedelta

PATNA_LOCALITIES = [
    'Boring Road', 'Kankarbagh', 'Rajendra Nagar', 'Bailey Road',
    'Patliputra Colony', 'Fraser Road', 'Anisabad', 'Danapur',
    'Phulwari Sharif', 'Saguna More', 'Jakkanpur', 'Kidwaipuri',
    'Shastri Nagar', 'Ashiana Nagar', 'New Bypass Road', 'Khagaul',
    'Naubatpur', 'Sampatchak', 'Kumhrar', 'Exhibition Road',
    'Gandhi Maidan', 'Maurya Lok', 'Budh Marg', 'S.K. Puri',
    'Kadalighat', 'Mahendru', 'Gardanibagh', 'Sipara',
    'Rukanpura', 'Mangles Road'
]

PATNA_PINCODES = [
    800001, 800002, 800003, 800004, 800005, 800006, 800007, 800008,
    800009, 800010, 800011, 800012, 800013, 800014, 800015, 800016,
    800017, 800018, 800019, 800020, 800021, 800022, 800023, 800024,
    800025, 800026, 800027
]


def generate_housing_data(num_records=500, seed=42):
    """Generate realistic Patna housing market data."""
    np.random.seed(seed)

    # --- Date generation (2023-2024 range) ---
    start_date = datetime(2023, 1, 1)
    dates = [start_date + timedelta(days=int(d)) for d in np.random.randint(0, 548, num_records)]

    # --- BHK / Bedrooms (1-5, weighted towards 2-3) ---
    bedrooms = np.random.choice(
        [1, 2, 3, 4, 5],
        size=num_records,
        p=[0.10, 0.30, 0.35, 0.18, 0.07]
    )

    # --- Bathrooms (1-3 with .5 increments) ---
    bathrooms = np.random.choice(
        [1.0, 1.5, 2.0, 2.5, 3.0],
        size=num_records,
        p=[0.20, 0.15, 0.35, 0.15, 0.15]
    )

    # --- Floors (1-3) ---
    floors = np.random.choice(
        [1.0, 1.5, 2.0, 2.5, 3.0],
        size=num_records,
        p=[0.30, 0.10, 0.35, 0.10, 0.15]
    )

    # --- Square footage (correlated with bedrooms, Patna-appropriate) ---
    sqft_living = (bedrooms * 350 + np.random.normal(250, 120, num_records)).astype(int)
    sqft_living = np.clip(sqft_living, 400, 4000)

    sqft_lot = (sqft_living * np.random.uniform(1.2, 5.0, num_records)).astype(int)

    # --- Basement ---
    has_basement = np.random.choice([True, False], size=num_records, p=[0.30, 0.70])
    sqft_basement = np.where(
        has_basement,
        (sqft_living * np.random.uniform(0.10, 0.35, num_records)).astype(int),
        0
    )
    sqft_above = sqft_living - sqft_basement

    # --- Year built (1960-2024) ---
    yr_built = np.random.choice(
        range(1960, 2025),
        size=num_records,
        p=_year_weights()
    )

    # --- Year renovated (0 means not renovated, ~20% renovated) ---
    yr_renovated = np.zeros(num_records, dtype=int)
    renovated_mask = np.random.random(num_records) < 0.20
    for i in range(num_records):
        if renovated_mask[i]:
            min_yr = max(yr_built[i] + 5, 1990)
            if min_yr < 2025:
                yr_renovated[i] = np.random.randint(min_yr, 2025)
            else:
                yr_renovated[i] = 0

    # --- Condition and Grade ---
    condition = np.random.choice([1, 2, 3, 4, 5], size=num_records, p=[0.03, 0.10, 0.45, 0.30, 0.12])
    grade = np.random.choice(range(3, 14), size=num_records, p=[0.01, 0.02, 0.05, 0.12, 0.28, 0.25, 0.15, 0.07, 0.03, 0.01, 0.01])

    # --- Park Facing and View ---
    park_facing = np.random.choice([0, 1], size=num_records, p=[0.85, 0.15])
    view = np.random.choice([0, 1, 2, 3, 4], size=num_records, p=[0.50, 0.15, 0.15, 0.10, 0.10])

    # --- Location (Patna region) ---
    lat = np.random.uniform(25.55, 25.68, num_records).round(4)
    long = np.random.uniform(85.05, 85.25, num_records).round(4)
    locality = np.random.choice(PATNA_LOCALITIES, size=num_records)
    pincode = np.random.choice(PATNA_PINCODES, size=num_records)

    # --- Price in INR (correlated with features, Patna-realistic) ---
    # Base price in lakhs, then convert to actual INR
    base_price_lakhs = (
        sqft_living * 0.035
        + bedrooms * 4.5
        + bathrooms * 3.0
        + grade * 2.5
        + condition * 1.5
        + park_facing * 8.0
        + view * 2.0
        - (2024 - yr_built) * 0.15
        + np.where(yr_renovated > 0, 5.0, 0)
    )
    noise = np.random.normal(1.0, 0.18, num_records)
    price_lakhs = base_price_lakhs * noise
    price = (price_lakhs * 100000).astype(int)
    price = np.clip(price, 500000, 25000000)  # ₹5L to ₹2.5Cr

    # --- Build DataFrame ---
    df = pd.DataFrame({
        'id': range(1, num_records + 1),
        'date': [d.strftime('%Y-%m-%d') for d in dates],
        'price': price,
        'bedrooms': bedrooms,
        'bathrooms': bathrooms,
        'sqft_living': sqft_living,
        'sqft_lot': sqft_lot,
        'floors': floors,
        'park_facing': park_facing,
        'view': view,
        'condition': condition,
        'grade': grade,
        'sqft_above': sqft_above,
        'sqft_basement': sqft_basement,
        'yr_built': yr_built,
        'yr_renovated': yr_renovated,
        'locality': locality,
        'pincode': pincode,
        'lat': lat,
        'long': long
    })

    return df


def _year_weights():
    """Generate probability weights favoring more recent construction years."""
    years = list(range(1960, 2025))
    weights = []
    for y in years:
        if y < 1980:
            weights.append(0.5)
        elif y < 1995:
            weights.append(1.2)
        elif y < 2005:
            weights.append(2.0)
        elif y < 2015:
            weights.append(3.0)
        else:
            weights.append(4.0)
    total = sum(weights)
    return [w / total for w in weights]


def main():
    print("=" * 60)
    print("  Patna Housing Market Data Generator")
    print("  Patna Realty Insights — Market Analysis Project")
    print("=" * 60)

    output_dir = os.path.dirname(os.path.abspath(__file__))
    output_file = os.path.join(output_dir, "housing_raw_data.csv")

    print("\n[1/2] Generating Patna housing data (500 records)...")
    df = generate_housing_data(num_records=500)

    print("[2/2] Saving to CSV...")
    df.to_csv(output_file, index=False)

    print(f"\n✅ Data saved to: {output_file}")
    print(f"   Records: {len(df)}")
    print(f"   Columns: {len(df.columns)}")
    print(f"   Price range: ₹{df['price'].min():,} - ₹{df['price'].max():,}")
    print(f"   Avg price: ₹{df['price'].mean():,.0f}")
    print(f"   Year built range: {df['yr_built'].min()} - {df['yr_built'].max()}")
    print(f"   Renovated houses: {(df['yr_renovated'] > 0).sum()}")
    print(f"   Localities: {df['locality'].nunique()}")
    print()


if __name__ == "__main__":
    main()
