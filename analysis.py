import pandas as pd
import numpy as np

df = pd.read_csv(
    "output/country_population_cleaned.csv"
)

print(df.head())

total_population = np.sum(df["Population"])

print("Total population:", total_population)

average_population = np.mean(
    df["Population"]
)

print("Average population:", average_population)

maximum = np.max(df["Population"])

minimum = np.min(df["Population"])

print("Maximum population:", maximum)

print("Minimum population:", minimum)

top_10 = df.nlargest(
    10,
    "Population"
)

print("\nTop 10 populated countries:")

print(
    top_10[
        ["Rank", "Country", "Population"]
    ].to_string(index=False)
)

df["Population_Category"] = np.where(
    df["Population"] >= 100000000,
    "Above 100 Million",
    np.where(
        df["Population"] >= 10000000,
        "10M to 100M",
        "Below 10 Million"
    )
)

print(
    df[
        ["Country", "Population", "Population_Category"]
    ].head(20)
)

category_count = df[
    "Population_Category"
].value_counts()

print("\nPopulation category analysis:")

print(category_count)


import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

print("All libraries imported successfully!")


df = pd.read_csv(
    "output/country_population_cleaned.csv"
)

print("\nDataset loaded successfully!")

print("\nFirst 10 rows:")
print(df.head(10))

print("\nDataset shape:")
print(df.shape)

print("\nColumn names:")
print(df.columns.tolist())


print("\n========== DATASET INFORMATION ==========")

print("\nDataset information:")
df.info()

print("\nStatistical summary:")
print(df.describe())

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate records:")
print(df.duplicated(subset=["Country"]).sum())


# Remove extra spaces from country names
df["Country"] = df["Country"].astype(str).str.strip()

# Convert population into numeric values
df["Population"] = pd.to_numeric(
    df["Population"],
    errors="coerce"
)

# Convert percentage into numeric values
df["World_Percentage"] = pd.to_numeric(
    df["World_Percentage"],
    errors="coerce"
)

# Remove missing population records
df = df.dropna(
    subset=["Country", "Population"]
)

# Remove duplicate countries
df = df.drop_duplicates(
    subset=["Country"]
)

# Reset index
df = df.reset_index(drop=True)

print("\nData preparation completed!")

print(df.head())


population = df["Population"].to_numpy()

total_population = np.sum(population)

average_population = np.mean(population)

median_population = np.median(population)

maximum_population = np.max(population)

minimum_population = np.min(population)

standard_deviation = np.std(population)

q1 = np.percentile(population, 25)

q3 = np.percentile(population, 75)

print("\n========== POPULATION STATISTICS ==========")

print("Total Population:", f"{total_population:,.0f}")

print("Average Population:", f"{average_population:,.0f}")

print("Median Population:", f"{median_population:,.0f}")

print("Maximum Population:", f"{maximum_population:,.0f}")

print("Minimum Population:", f"{minimum_population:,.0f}")

print("Standard Deviation:", f"{standard_deviation:,.2f}")

print("25th Percentile:", f"{q1:,.0f}")

print("75th Percentile:", f"{q3:,.0f}")


top_10 = df.nlargest(
    10,
    "Population"
)

print("\n========== TOP 10 COUNTRIES ==========")

print(
    top_10[
        ["Country", "Population"]
    ].to_string(index=False)
)

top_10.to_csv(
    "output/top_10_countries.csv",
    index=False
)


bottom_10 = df.nsmallest(
    10,
    "Population"
)

print("\n========== BOTTOM 10 COUNTRIES ==========")

print(
    bottom_10[
        ["Country", "Population"]
    ].to_string(index=False)
)

bottom_10.to_csv(
    "output/bottom_10_countries.csv",
    index=False
)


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

category_analysis = (
    df.groupby("Population_Category")
    .agg(
        Number_of_Countries=("Country", "count"),
        Total_Population=("Population", "sum"),
        Average_Population=("Population", "mean")
    )
    .reset_index()
)

print("\n========== POPULATION CATEGORY ANALYSIS ==========")

print(category_analysis.to_string(index=False))

category_analysis.to_csv(
    "output/population_category_analysis.csv",
    index=False
)


df["Population_Contribution_Percentage"] = (
    df["Population"] / df["Population"].sum()
) * 100

contribution = df.nlargest(
    10,
    "Population_Contribution_Percentage"
)

print("\n========== TOP 10 POPULATION CONTRIBUTORS ==========")

print(
    contribution[
        ["Country", "Population",
         "Population_Contribution_Percentage"]
    ].to_string(index=False)
)

df.to_csv(
    "output/final_population_analysis.csv",
    index=False
)

import os

os.makedirs("charts", exist_ok=True)

fig1 = px.bar(
    top_10.sort_values("Population"),
    x="Population",
    y="Country",
    orientation="h",
    title="Top 10 Most Populated Countries",
    labels={
        "Population": "Population",
        "Country": "Country"
    },
    text="Population"
)

fig1.update_traces(
    texttemplate="%{text:,.0f}",
    textposition="outside"
)

fig1.update_layout(
    xaxis_title="Population",
    yaxis_title="Country"
)

fig1.write_html("charts/top_10_countries.html")

fig1.show()


fig2 = px.bar(
    bottom_10.sort_values("Population"),
    x="Population",
    y="Country",
    orientation="h",
    title="10 Least Populated Countries",
    labels={
        "Population": "Population",
        "Country": "Country"
    }
)

fig2.update_layout(
    xaxis_title="Population",
    yaxis_title="Country"
)

fig2.write_html("charts/bottom_10_countries.html")

fig2.show()


fig3 = px.histogram(
    df,
    x="Population",
    nbins=30,
    title="Population Distribution Across Countries",
    labels={
        "Population": "Country Population"
    }
)

fig3.update_layout(
    xaxis_title="Population",
    yaxis_title="Number of Countries"
)

fig3.write_html("charts/population_distribution.html")

fig3.show()


fig4 = px.pie(
    category_analysis,
    names="Population_Category",
    values="Number_of_Countries",
    title="Countries by Population Category",
    hole=0.4
)

fig4.write_html("charts/population_categories.html")

fig4.show()


fig5 = px.treemap(
    df,
    path=["Population_Category", "Country"],
    values="Population",
    title="Country Population Contribution"
)

fig5.write_html("charts/population_treemap.html")

fig5.show()


fig6 = px.scatter(
    df.dropna(subset=["World_Percentage"]),
    x="Population",
    y="World_Percentage",
    hover_name="Country",
    title="Population vs World Population Percentage",
    labels={
        "Population": "Country Population",
        "World_Percentage": "World Population Percentage"
    }
)

fig6.update_layout(
    xaxis_title="Population",
    yaxis_title="World Population Percentage"
)

fig6.write_html("charts/population_vs_percentage.html")

fig6.show()


with open(
    "output/population_analysis_report.txt",
    "w",
    encoding="utf-8"
) as file:

    file.write("COUNTRY POPULATION ANALYSIS REPORT\n")
    file.write("=" * 45 + "\n\n")

    file.write(f"Total records: {len(df)}\n")

    file.write(
        f"Total population: {total_population:,.0f}\n"
    )

    file.write(
        f"Average population: {average_population:,.0f}\n"
    )

    file.write(
        f"Median population: {median_population:,.0f}\n"
    )

    file.write("\nTOP 10 POPULATED COUNTRIES\n")

    file.write(
        top_10[["Country", "Population"]]
        .to_string(index=False)
    )

    file.write("\n\nPOPULATION CATEGORY ANALYSIS\n")

    file.write(
        category_analysis.to_string(index=False)
    )

print("\nAnalysis report generated successfully!")

