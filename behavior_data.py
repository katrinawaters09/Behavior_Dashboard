import pandas as pd
import matplotlib.pyplot as plt

#------------- Load your data--------------
df = pd.read_excel("Behavior_data.xlsx")

#------------ See the first few rows-----------------
print(df.head())

#--------------Total frequency by behavior---------------
behavior_totals = df.groupby("BEHAVIOR")["FREQUENCY"].sum()

print(behavior_totals)

#-------------------- Bar chart----------------------
behavior_totals.plot(kind="bar")
plt.title("Behavior Frequency")
plt.xlabel("Behavior")
plt.ylabel("Total Frequency")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("bar_chart.png")
plt.show()

#------------------ Convert DATE to datetime------------
df["DATE"] = pd.to_datetime(df["DATE"])

#-------------- Group by date----------------
date_totals = df.groupby("DATE")["FREQUENCY"].sum()

#-------------------- Line chart----------------------
plt.figure()
date_totals.plot(kind="line", marker="o")
plt.title("Behavior Trend Over Time")
plt.xlabel("Date")
plt.ylabel("Total Frequency")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("line_chart.png")
plt.show()

#----------------pie chart for behavior distribution----------------

plt.figure()
behavior_totals.plot(kind="pie", autopct="%1.1f%%")
plt.title("Behavior Distribution")
plt.ylabel("") # removes extra label
plt.tight_layout()
plt.savefig("pie_chart.png")
plt.show()