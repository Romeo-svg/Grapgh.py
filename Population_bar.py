import pandas as pd
import matplotlib.pyplot as plt
df=pd.read_excel("country.xlsx")
print(df)
#outputs the bar graph
#bar grapgh is used to compare values
plt.bar(df["Country"],df["Population"])
plt.xlabel("Country")
plt.ylabel("Population")
plt.title("East Africa's Population")
plt.show()
#outputs and save the Grapgh Image as pngg
plt.bar(df["Country"],df["Population"])
plt.savefig("East_Africa's_Population")
plt.show()
