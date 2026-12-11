import pandas as pd

data = {
    "Country": ["India", "China", "USA"],
    "Population": [1400000000, 1410000000, 340000000]
}

df = pd.DataFrame(data)

print("Country Population Comparison")
print(df)