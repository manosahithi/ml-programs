import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
df = pd.DataFrame({
    "Name":["asha","ravi","meena","kiran","sunil","priya"],
    "Dept":["cse","ece","cse","ece","cse","ece"],
    "Marks":[82,67,91,np.nan,74,88],
    "Hours":[6,4,8,5,5,7]
 })
print(df.head())
print(df.info())
print(df.describe())
print("Missing:\n",df.isnull().sum())
df["Marks"] = (df["Marks"].mean())
print(df[df["Marks"] > 80])
print(df.froupby("Dept")["Marks"].mean())
fig,ax = plt,subplots(2,2,figsize=(10,8))
ax[0,0].plot(df["Name"],df["Marks"],marker="0")
ax[0,0].set_title("Lineplot")
ax[0,1].bar(df["Name"],df["Hours"],marker="orange")
ax[0,1].set_title("Bar chart:study hours")
ax[1,0].hist(df["Marks"],bins=4,edgecolor="black")
ax[1,0].set_title("Histigram of marks")
ax[1,1].scatter(df["Hours"],df["Marks"],color="green")
ax[1,1].set_xlabel("Hours")
ax[1,1].set_ylabel("Marks")
ax[1,1].set_title("Scatter:hours vs marks")
plt.tight_layout()
plt.show()
