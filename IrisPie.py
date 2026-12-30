import matplotlib.pyplot as plt
import pandas as pd

df=pd.read_csv(r"Iris.csv")

species_cnt=df['Species'].value_counts()
plt.pie(species_cnt.values, labels=species_cnt.index, autopct='%1.1f%%')
plt.title('Iris Species Distribution')
plt.show()