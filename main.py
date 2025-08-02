
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

dataset = pd.read_csv("restaurant_dataset.csv")
print(dataset.head())
mn = dataset["Total Bill ($)"].mean()
print("The Mean Of Total Bill is", mn)
ave = dataset["Total Bill ($)"].sum()/len(dataset["Total Bill ($)"])
print("The Average Of Total Bill is", ave)
print(dataset["Total Bill ($)"].describe())

print(sns.histplot(x="Size",data = dataset))

print(plt.show())

# print(list(range(1,1000000000)))













