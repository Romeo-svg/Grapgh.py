import pandas as pd 
import matplotlib.pyplot as plt
df=pd.read_excel("country.xlsx")
print(df)
plt.hist(df["Population"], bins='auto', edgecolor='black')
plt.xlabel("Country")
plt.ylabel("Population")
plt.title("East Africa's Population Using a Line Grapgh")
plt.show()