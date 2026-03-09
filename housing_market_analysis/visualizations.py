"""
Patna Housing Market Visualizations
Creates all 4 scenario charts for Patna Realty Insights market analysis.
"""

import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import os


# ──────────────────────────────────────────────
# Color palette & style configuration (Premium)
# ──────────────────────────────────────────────
COLORS = {
    'primary': '#6C63FF',
    'secondary': '#FF6584',
    'accent': '#F0A500',
    'success': '#00C9A7',
    'dark': '#1A1A2E',
    'light': '#E8E8F0',
    'gradient': ['#6C63FF', '#FF6584', '#F0A500', '#00C9A7', '#E74C3C', '#9B59B6'],
    'pie': ['#6C63FF', '#FF6584', '#F0A500', '#00C9A7', '#E74C3C', '#9B59B6'],
}

plt.rcParams.update({
    'figure.facecolor': '#0F0F1A',
    'axes.facecolor': '#16213E',
    'axes.edgecolor': '#333366',
    'axes.grid': True,
    'grid.alpha': 0.2,
    'grid.color': '#555588',
    'font.family': 'sans-serif',
    'font.size': 11,
    'axes.titlesize': 16,
    'axes.titleweight': 'bold',
    'axes.labelsize': 12,
    'text.color': '#E8E8F0',
    'axes.labelcolor': '#CCCCDD',
    'xtick.color': '#AAAACC',
    'ytick.color': '#AAAACC',
})


def format_inr(value):
    """Format a number as INR with Lakhs/Crore notation."""
    if value >= 10000000:
        return f"₹{value/10000000:.1f}Cr"
    elif value >= 100000:
        return f"₹{value/100000:.1f}L"
    else:
        return f"₹{value:,.0f}"


def load_transformed_data(base_dir):
    """Load the transformed housing data."""
    filepath = os.path.join(base_dir, "housing_transformed_data.csv")
    df = pd.read_csv(filepath)
    df['date'] = pd.to_datetime(df['date'])
    return df


# ══════════════════════════════════════════════
# SCENARIO 1: Overall Data Overview (KPI Cards)
# ══════════════════════════════════════════════
def scenario1_overview(df, output_dir):
    """Create a KPI dashboard showing key dataset metrics."""
    fig, axes = plt.subplots(1, 3, figsize=(16, 5))
    fig.suptitle('Scenario 1: Patna Housing — Overall Data Overview',
                 fontsize=18, fontweight='bold', color=COLORS['light'], y=1.02)

    metrics = [
        {
            'title': 'Total Records',
            'value': f"{len(df):,}",
            'subtitle': 'Transformed Housing Data',
            'color': COLORS['primary'],
            'icon': '📊'
        },
        {
            'title': 'Average Sale Price',
            'value': format_inr(df['price'].mean()),
            'subtitle': f"Range: {format_inr(df['price'].min())} - {format_inr(df['price'].max())}",
            'color': COLORS['secondary'],
            'icon': '💰'
        },
        {
            'title': 'Total Basement Area',
            'value': f"{df['sqft_basement'].sum():,} sq ft",
            'subtitle': f"Avg: {df['sqft_basement'].mean():,.0f} sq ft per house",
            'color': COLORS['accent'],
            'icon': '📐'
        },
    ]

    for ax, m in zip(axes, metrics):
        ax.set_xlim(0, 1)
        ax.set_ylim(0, 1)
        ax.axis('off')

        # Background card
        from matplotlib.patches import FancyBboxPatch
        card = FancyBboxPatch((0.05, 0.05), 0.9, 0.9,
                              boxstyle="round,pad=0.05",
                              facecolor=m['color'], alpha=0.15,
                              edgecolor=m['color'], linewidth=2)
        ax.add_patch(card)

        ax.text(0.5, 0.78, m['icon'], fontsize=30,
                ha='center', va='center', transform=ax.transAxes)
        ax.text(0.5, 0.55, m['value'], fontsize=26, fontweight='bold',
                ha='center', va='center', color=m['color'], transform=ax.transAxes)
        ax.text(0.5, 0.38, m['title'], fontsize=14, fontweight='bold',
                ha='center', va='center', color=COLORS['light'], transform=ax.transAxes)
        ax.text(0.5, 0.22, m['subtitle'], fontsize=10,
                ha='center', va='center', color='#888899', transform=ax.transAxes)

    plt.tight_layout()
    filepath = os.path.join(output_dir, 'scenario1_overview.png')
    fig.savefig(filepath, dpi=150, bbox_inches='tight', facecolor=fig.get_facecolor())
    plt.close(fig)
    print(f"   ✅ Scenario 1 saved: {filepath}")


# ══════════════════════════════════════════════
# SCENARIO 2: Total Sales by Years Since Renovation
# ══════════════════════════════════════════════
def scenario2_sales_by_renovation(df, output_dir):
    """Histogram of total sales by years since renovation, colored by price bins."""
    renovated = df[df['yr_renovated'] > 0].copy()

    fig, ax = plt.subplots(figsize=(14, 7))
    fig.suptitle('Scenario 2: Total Sales by Years Since Renovation — Patna',
                 fontsize=18, fontweight='bold', color=COLORS['light'])

    # Create price bins
    price_order = ['Under ₹20L', '₹20L-₹40L', '₹40L-₹60L',
                   '₹60L-₹80L', '₹80L-₹1Cr', 'Over ₹1Cr']

    # Stacked histogram by price category
    years_data = {}
    for cat in price_order:
        mask = renovated['price_category'] == cat
        if mask.any():
            years_data[cat] = renovated.loc[mask, 'years_since_renovation'].values

    bins = np.linspace(0, renovated['years_since_renovation'].max() + 1, 20)

    for i, (cat, data) in enumerate(years_data.items()):
        color = COLORS['gradient'][i % len(COLORS['gradient'])]
        ax.hist(data, bins=bins, alpha=0.85, label=cat, color=color,
                edgecolor='#16213E', linewidth=0.5)

    ax.set_xlabel('Years Since Renovation', fontsize=13, fontweight='bold')
    ax.set_ylabel('Number of Houses Sold', fontsize=13, fontweight='bold')
    ax.legend(title='Sale Price Range', title_fontsize=11, fontsize=10,
              loc='upper right', framealpha=0.9, edgecolor='#333366',
              facecolor='#1A1A2E', labelcolor=COLORS['light'])
    ax.legend_.get_title().set_color(COLORS['light'])

    ax.yaxis.set_major_locator(mticker.MaxNLocator(integer=True))
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)

    # Add annotation
    avg_years = renovated['years_since_renovation'].mean()
    ax.axvline(avg_years, color=COLORS['accent'], linestyle='--', alpha=0.7, linewidth=1.5)
    ax.text(avg_years + 0.5, ax.get_ylim()[1] * 0.9,
            f'Avg: {avg_years:.1f} yrs', fontsize=10, color=COLORS['accent'],
            fontweight='bold', style='italic')

    plt.tight_layout()
    filepath = os.path.join(output_dir, 'scenario2_sales_by_renovation.png')
    fig.savefig(filepath, dpi=150, bbox_inches='tight', facecolor=fig.get_facecolor())
    plt.close(fig)
    print(f"   ✅ Scenario 2 saved: {filepath}")


# ══════════════════════════════════════════════
# SCENARIO 3: House Age Distribution by Renovation Status
# ══════════════════════════════════════════════
def scenario3_age_renovation_pie(df, output_dir):
    """Pie chart showing house age distribution by renovation status."""
    fig, axes = plt.subplots(1, 2, figsize=(16, 7))
    fig.suptitle('Scenario 3: Patna — House Age Distribution by Renovation Status',
                 fontsize=18, fontweight='bold', color=COLORS['light'])

    # Left pie: Age group distribution
    age_counts = df['age_group'].value_counts().sort_index()
    colors_age = COLORS['pie'][:len(age_counts)]

    wedges1, texts1, autotexts1 = axes[0].pie(
        age_counts.values,
        labels=age_counts.index,
        autopct='%1.1f%%',
        colors=colors_age,
        startangle=90,
        pctdistance=0.75,
        explode=[0.03] * len(age_counts),
        shadow=True,
        textprops={'fontsize': 10, 'color': COLORS['light']}
    )
    for autotext in autotexts1:
        autotext.set_fontweight('bold')
        autotext.set_fontsize(9)
        autotext.set_color('#FFFFFF')
    axes[0].set_title('House Age Distribution', fontsize=14, fontweight='bold',
                       pad=15, color=COLORS['light'])

    # Right pie: Renovation Status
    reno_counts = df['renovation_status'].value_counts()
    colors_reno = [COLORS['primary'], COLORS['accent']]

    wedges2, texts2, autotexts2 = axes[1].pie(
        reno_counts.values,
        labels=reno_counts.index,
        autopct='%1.1f%%',
        colors=colors_reno,
        startangle=90,
        pctdistance=0.75,
        explode=[0.05, 0],
        shadow=True,
        textprops={'fontsize': 11, 'color': COLORS['light']}
    )
    for autotext in autotexts2:
        autotext.set_fontweight('bold')
        autotext.set_fontsize(10)
        autotext.set_color('#FFFFFF')
    axes[1].set_title('Renovation Status', fontsize=14, fontweight='bold',
                       pad=15, color=COLORS['light'])

    plt.tight_layout()
    filepath = os.path.join(output_dir, 'scenario3_age_renovation_pie.png')
    fig.savefig(filepath, dpi=150, bbox_inches='tight', facecolor=fig.get_facecolor())
    plt.close(fig)
    print(f"   ✅ Scenario 3 saved: {filepath}")


# ══════════════════════════════════════════════
# SCENARIO 4: House Age by Bathrooms, Bedrooms, Floors
# ══════════════════════════════════════════════
def scenario4_age_by_features(df, output_dir):
    """Grouped bar chart of house age distribution by bathrooms, bedrooms, and floors."""
    fig, axes = plt.subplots(1, 3, figsize=(20, 7))
    fig.suptitle('Scenario 4: Patna — House Age by Bedrooms, Bathrooms & Floors',
                 fontsize=18, fontweight='bold', color=COLORS['light'])

    age_groups = sorted(df['age_group'].dropna().unique(), key=str)
    colors = COLORS['gradient'][:len(age_groups)]

    # ---- Chart 1: By Bedrooms ----
    _grouped_bar(axes[0], df, 'bedrooms', age_groups, colors, 'Number of Bedrooms (BHK)')

    # ---- Chart 2: By Bathrooms ----
    df_temp = df.copy()
    df_temp['bath_group'] = df_temp['bathrooms'].apply(lambda x: int(x))
    _grouped_bar(axes[1], df_temp, 'bath_group', age_groups, colors, 'Number of Bathrooms')

    # ---- Chart 3: By Floors ----
    df_temp2 = df.copy()
    df_temp2['floor_group'] = df_temp2['floors'].apply(lambda x: str(x))
    _grouped_bar(axes[2], df_temp2, 'floor_group', age_groups, colors, 'Number of Floors')

    # Shared legend
    handles = [plt.Rectangle((0, 0), 1, 1, color=c, alpha=0.85) for c in colors]
    fig.legend(handles, age_groups, title='House Age Group', title_fontsize=11,
               fontsize=9, loc='lower center', ncol=len(age_groups),
               bbox_to_anchor=(0.5, -0.02), framealpha=0.9, edgecolor='#333366',
               facecolor='#1A1A2E', labelcolor=COLORS['light'])
    fig.legends[0].get_title().set_color(COLORS['light'])

    plt.tight_layout(rect=[0, 0.06, 1, 0.95])
    filepath = os.path.join(output_dir, 'scenario4_age_by_features.png')
    fig.savefig(filepath, dpi=150, bbox_inches='tight', facecolor=fig.get_facecolor())
    plt.close(fig)
    print(f"   ✅ Scenario 4 saved: {filepath}")


def _grouped_bar(ax, df, feature_col, age_groups, colors, xlabel):
    """Helper to create a grouped bar chart."""
    feature_vals = sorted(df[feature_col].unique())
    x = np.arange(len(feature_vals))
    width = 0.8 / len(age_groups)

    for i, age in enumerate(age_groups):
        counts = []
        for fv in feature_vals:
            count = len(df[(df[feature_col] == fv) & (df['age_group'] == age)])
            counts.append(count)
        offset = (i - len(age_groups) / 2 + 0.5) * width
        ax.bar(x + offset, counts, width, color=colors[i], alpha=0.85,
               edgecolor='#16213E', linewidth=0.5)

    ax.set_xlabel(xlabel, fontsize=12, fontweight='bold')
    ax.set_ylabel('Number of Houses', fontsize=12, fontweight='bold')
    ax.set_xticks(x)
    ax.set_xticklabels([str(v) for v in feature_vals], fontsize=10)
    ax.yaxis.set_major_locator(mticker.MaxNLocator(integer=True))
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)


# ══════════════════════════════════════════════
# MAIN
# ══════════════════════════════════════════════
def main():
    print("=" * 60)
    print("  Patna Housing Market Visualizations")
    print("  Patna Realty Insights — Market Analysis Project")
    print("=" * 60)

    base_dir = os.path.dirname(os.path.abspath(__file__))
    output_dir = os.path.join(base_dir, "static", "images")
    os.makedirs(output_dir, exist_ok=True)

    print("\nLoading transformed data...")
    df = load_transformed_data(base_dir)
    print(f"   Records: {len(df)}")

    print("\nGenerating visualizations...\n")

    print("[Scenario 1] Patna Housing — Overall Data Overview")
    scenario1_overview(df, output_dir)

    print("[Scenario 2] Total Sales by Years Since Renovation")
    scenario2_sales_by_renovation(df, output_dir)

    print("[Scenario 3] House Age Distribution by Renovation Status")
    scenario3_age_renovation_pie(df, output_dir)

    print("[Scenario 4] House Age by Bedrooms, Bathrooms, Floors")
    scenario4_age_by_features(df, output_dir)

    print(f"\n✅ All charts saved to: {output_dir}")
    print("📊 Charts are ready for the Patna Housing Market dashboard!")
    print()


if __name__ == "__main__":
    main()
