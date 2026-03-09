"""
Patna Housing Data Transformation Script
Cleans raw Patna housing data and adds computed columns for Tableau analysis.
"""

import pandas as pd
import numpy as np
import os
from datetime import datetime


def load_data(filepath):
    """Load raw housing data from CSV."""
    print(f"   Loading data from: {filepath}")
    df = pd.read_csv(filepath)
    print(f"   Loaded {len(df)} records with {len(df.columns)} columns")
    return df


def clean_data(df):
    """Clean and validate the dataset."""
    print("   Removing duplicates...")
    initial_count = len(df)
    df = df.drop_duplicates()
    removed = initial_count - len(df)
    print(f"   Removed {removed} duplicate rows")

    print("   Handling missing values...")
    df = df.dropna(subset=['price', 'bedrooms', 'bathrooms', 'sqft_living', 'yr_built'])

    print("   Validating data types...")
    df['date'] = pd.to_datetime(df['date'])
    df['price'] = df['price'].astype(float)
    df['bedrooms'] = df['bedrooms'].astype(int)
    df['sqft_basement'] = df['sqft_basement'].fillna(0).astype(int)
    df['yr_renovated'] = df['yr_renovated'].fillna(0).astype(int)

    return df


def add_computed_columns(df, reference_year=2024):
    """Add derived columns for analysis scenarios."""

    # House Age
    df['house_age'] = reference_year - df['yr_built']

    # Years Since Renovation (0 if never renovated)
    df['years_since_renovation'] = df['yr_renovated'].apply(
        lambda yr: reference_year - yr if yr > 0 else 0
    )

    # Renovation Status
    df['renovation_status'] = df['yr_renovated'].apply(
        lambda yr: 'Renovated' if yr > 0 else 'Not Renovated'
    )

    # Age Group (categorical binning)
    bins = [0, 5, 10, 20, 30, 45, 100]
    labels = ['0-5 years', '6-10 years', '11-20 years', '21-30 years', '31-45 years', '45+ years']
    df['age_group'] = pd.cut(df['house_age'], bins=bins, labels=labels, right=True)

    # Price category for binned analysis (INR Lakhs)
    price_bins = [0, 2000000, 4000000, 6000000, 8000000, 10000000, float('inf')]
    price_labels = ['Under ₹20L', '₹20L-₹40L', '₹40L-₹60L', '₹60L-₹80L', '₹80L-₹1Cr', 'Over ₹1Cr']
    df['price_category'] = pd.cut(df['price'], bins=price_bins, labels=price_labels, right=True)

    # Total rooms
    df['total_rooms'] = df['bedrooms'] + df['bathrooms'].astype(int)

    return df


def print_summary(df):
    """Print data overview matching Scenario 1."""
    print("\n" + "=" * 60)
    print("  SCENARIO 1: Patna Housing — Overall Data Overview")
    print("=" * 60)
    print(f"  📊 Total Records:            {len(df):,}")
    print(f"  💰 Average Sale Price:       ₹{df['price'].mean():,.0f}")
    print(f"  📐 Total Basement Area (sqft): {df['sqft_basement'].sum():,}")
    print(f"  🏠 Avg Living Area (sqft):     {df['sqft_living'].mean():,.0f}")
    print(f"  🔨 Renovated Houses:          {(df['yr_renovated'] > 0).sum()} ({(df['yr_renovated'] > 0).mean()*100:.1f}%)")
    print(f"  📅 Year Built Range:          {df['yr_built'].min()} - {df['yr_built'].max()}")
    print(f"  📍 Top Localities:            {', '.join(df['locality'].value_counts().head(5).index.tolist())}")
    print("=" * 60)


def main():
    print("=" * 60)
    print("  Patna Housing Data Transformation")
    print("  Patna Realty Insights — Market Analysis Project")
    print("=" * 60)

    base_dir = os.path.dirname(os.path.abspath(__file__))
    input_file = os.path.join(base_dir, "housing_raw_data.csv")
    output_file = os.path.join(base_dir, "housing_transformed_data.csv")

    # Step 1: Load
    print("\n[1/4] Loading raw data...")
    df = load_data(input_file)

    # Step 2: Clean
    print("\n[2/4] Cleaning data...")
    df = clean_data(df)

    # Step 3: Transform
    print("\n[3/4] Adding computed columns...")
    df = add_computed_columns(df)
    print(f"   Added columns: house_age, years_since_renovation, renovation_status, age_group, price_category, total_rooms")

    # Step 4: Export
    print("\n[4/4] Exporting transformed data...")
    df.to_csv(output_file, index=False)
    print(f"   ✅ Saved to: {output_file}")

    # Summary
    print_summary(df)

    print(f"\n📁 Transformed CSV columns: {list(df.columns)}")
    print(f"📊 Ready for Tableau import: {output_file}")
    print()


if __name__ == "__main__":
    main()
