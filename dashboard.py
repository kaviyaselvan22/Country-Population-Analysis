
import pandas as pd
import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import os

# Create charts folder
os.makedirs("charts", exist_ok=True)

# Load dataset
df = pd.read_csv("output/country_population_cleaned.csv")

# Data preparation
df["Population"] = pd.to_numeric(df["Population"], errors="coerce")
df["World_Percentage"] = pd.to_numeric(
    df["World_Percentage"], errors="coerce"
)

df = df.dropna(subset=["Country", "Population"])

# Calculate KPIs
total_records = len(df)
total_population = df["Population"].sum()
average_population = df["Population"].mean()

top_country = df.loc[df["Population"].idxmax()]

# Top 10 countries
top_10 = df.nlargest(10, "Population").sort_values("Population")

# Bottom 10 countries
bottom_10 = df.nsmallest(10, "Population")

# Population categories
df["Population_Category"] = np.select(
    [
        df["Population"] >= 100_000_000,
        df["Population"] >= 10_000_000
    ],
    [
        "Above 100 Million",
        "10M to 100M"
    ],
    default="Below 10 Million"
)

category_data = (
    df["Population_Category"]
    .value_counts()
    .reset_index()
)

category_data.columns = ["Category", "Count"]

# Create dashboard with 4 KPI cards and 6 charts
fig = make_subplots(
    rows=4,
    cols=4,
    specs=[
        [
            {"type": "indicator"},
            {"type": "indicator"},
            {"type": "indicator"},
            {"type": "indicator"}
        ],
        [
            {"type": "bar", "colspan": 2}, None,
            {"type": "pie", "colspan": 2}, None
        ],
        [
            {"type": "bar", "colspan": 2}, None,
            {"type": "histogram", "colspan": 2}, None
        ],
        [
            {"type": "treemap", "colspan": 2}, None,
            {"type": "scatter", "colspan": 2}, None
        ]
    ],
    subplot_titles=(
        "", "", "", "",
        "Top 10 Most Populated Countries",
        "Population Category Distribution",
        "Bottom 10 Least Populated Countries",
        "Population Distribution",
        "Top 10 Population Contribution",
        "Population vs World Percentage"
    ),
    vertical_spacing=0.13,
    horizontal_spacing=0.08
)

# KPI 1 - Total Entries
fig.add_trace(
    go.Indicator(
        mode="number",
        value=total_records,
        title={"text": "TOTAL ENTRIES"},
        number={"valueformat": ",.0f"}
    ),
    row=1, col=1
)

# KPI 2 - Total Population
fig.add_trace(
    go.Indicator(
        mode="number",
        value=total_population,
        title={"text": "TOTAL POPULATION"},
        number={"valueformat": ".3s"}
    ),
    row=1, col=2
)

# KPI 3 - Most Populated Country
fig.add_trace(
    go.Indicator(
        mode="number",
        value=top_country["Population"],
        title={"text": "TOP COUNTRY<br>" + top_country["Country"]},
        number={"valueformat": ".3s"}
    ),
    row=1, col=3
)

# KPI 4 - Average Population
fig.add_trace(
    go.Indicator(
        mode="number",
        value=average_population,
        title={"text": "AVERAGE POPULATION"},
        number={"valueformat": ".3s"}
    ),
    row=1, col=4
)

# Chart 1 - Top 10 Countries
fig.add_trace(
    go.Bar(
        x=top_10["Population"],
        y=top_10["Country"],
        orientation="h",
        marker_color="#2563EB",
        name="Population"
    ),
    row=2, col=1
)

# Chart 2 - Population Category
fig.add_trace(
    go.Pie(
        labels=category_data["Category"],
        values=category_data["Count"],
        hole=0.4
    ),
    row=2, col=3
)

# Chart 3 - Bottom 10 Countries
fig.add_trace(
    go.Bar(
        x=bottom_10["Country"],
        y=bottom_10["Population"],
        marker_color="#16A34A",
        name="Least populated"
    ),
    row=3, col=1
)

# Chart 4 - Population Distribution
fig.add_trace(
    go.Histogram(
        x=df["Population"],
        nbinsx=30,
        marker_color="#8B5CF6",
        name="Distribution"
    ),
    row=3, col=3
)

# Chart 5 - Population Contribution
fig.add_trace(
    go.Treemap(
        labels=top_10["Country"],
        parents=[""] * len(top_10),
        values=top_10["Population"],
        name="Contribution"
    ),
    row=4, col=1
)

# Chart 6 - Population vs World Percentage
fig.add_trace(
    go.Scatter(
        x=df["Population"],
        y=df["World_Percentage"],
        mode="markers",
        text=df["Country"],
        marker=dict(
            size=9,
            color="#EA580C"
        ),
        name="Countries"
    ),
    row=4, col=3
)

# Add interactive population range slider
fig.update_xaxes(
    rangeslider_visible=True,
    row=4,
    col=3
)

# Dashboard layout
fig.update_layout(
    title={
        "text": "WORLD POPULATION ANALYTICS DASHBOARD",
        "x": 0.5,
        "xanchor": "center"
    },
    height=1750,
    template="plotly_white",
    showlegend=False,
    margin=dict(t=110, b=50, l=60, r=60)
)

# Save dashboard
fig.write_html("charts/world_population_dashboard.html")

print("Dashboard created successfully!")
print("4 KPI cards added successfully!")
print("6 charts included successfully!")
print("Open charts/world_population_dashboard.html")
