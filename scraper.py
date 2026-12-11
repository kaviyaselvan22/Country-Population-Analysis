
import requests
from bs4 import BeautifulSoup

url = "https://en.wikipedia.org/wiki/List_of_countries_and_dependencies_by_population"

headers = {
    "User-Agent": "PopulationDataLearningProject/1.0 (educational use)"
}

response = requests.get(
    url,
    headers=headers,
    timeout=20
)

print("Status Code:", response.status_code)

if response.status_code == 200:
    print("Website connected successfully!")
else:
    print("Website connection failed.")


html_content = response.text

soup = BeautifulSoup(
    html_content,
    "html.parser"
)

print("HTML downloaded successfully!")

print(soup.title.text)

print("Number of tables:",
      len(soup.find_all("table")))


# Find all tables on the webpage
tables = soup.find_all("table")

target_table = None

for table in tables:

    table_text = table.get_text(" ", strip=True)

    if "Location" in table_text and "Population" in table_text:
        target_table = table
        break

if target_table is None:
    raise Exception("Population table not found!")

print("Population table found!")

header_row = next(
    (
        row for row in target_table.find_all("tr")
        if row.find_all("th", recursive=False)
    ),
    None
)

if header_row is None:
    raise Exception("Table headers not found!")

columns = [
    th.get_text(" ", strip=True)
    for th in header_row.find_all("th", recursive=False)
]

print("Column names:", columns)

import pandas as pd

records = []

for row in target_table.find_all("tr"):

    cells = row.find_all("td", recursive=False)

    if len(cells) != len(columns):
        continue

    values = [
        cell.get_text(" ", strip=True)
        for cell in cells
    ]

    records.append(values)

df = pd.DataFrame(records, columns=columns)

print("\nTotal records:", len(df))

print("\nFirst 10 records:")
print(df.head(10).to_string(index=False))

import os

os.makedirs("output", exist_ok=True)

df.to_csv(
    "output/country_population_raw.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nScraping completed!")
print("CSV file saved successfully!")
