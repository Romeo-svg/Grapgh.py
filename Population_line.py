import pandas as pd
import matplotlib.pyplot as plt
df=pd.read_excel("country.xlsx")
print(df)
plt.plot(df["Country"],df["Population"],marker='o')
plt.xlabel("Country")
plt.ylabel("Population")
plt.title("East Africa's Population Using a Line Grapgh")
plt.show()