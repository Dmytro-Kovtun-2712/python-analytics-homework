import pandas as pd
data = {"city": ["Kyiv", "Lviv", "Odesa"], "sales": [1200, 950, 500]}
df = pd.DataFrame(data)
print(df)
print("Середнє значення:", df["sales"].mean())

added analysis file

update Lviv sales to 950