import matplotlib.pyplot as plt
import pandas as pd

#------------------ Load the DataFrame------------------

plt.close("all")  # Close any existing plots
df = pd.read_excel('Behavior_data.xlsx')  # Replace 'Behavior_data.xlsx' with the actual file path
df.columns = df.columns.str.strip()  # Remove any leading/trailing whitespace from column names

#--------------- Create one screen with 3 charts---------------
fig, axs = plt.subplots(1, 3, figsize=(15, 5))

#--------------------- Chart 1: Behavior over time-----------------
behavior_over_time = df.groupby("DATE")["BEHAVIOR"].sum()
axs[0].plot(behavior_over_time.index, behavior_over_time.values, marker='o')
axs[0].set_title("Behavior Trend Over Time")
axs[0].set_xlabel("Date")
axs[0].set_ylabel("BEHAVIOR")
axs[0].tick_params(axis="x", rotation=45)


#--------------------- Chart 2: Behavior distribution---------------------
df["BEHAVIOR"].value_counts().plot(kind="barh", ax=axs[1])
axs[1].set_title("Behavior Distribution")
axs[1].set_xlabel("Behavior")
axs[1].set_ylabel("Count")
axs[1].tick_params(axis="x", rotation=45)

#--------------------- Chart 3: Behavior by student/client---------------------
df.groupby("CLIENT").size().plot(kind="barh", ax=axs[2])
axs[2].set_title("Behavior by Client")
axs[2].set_xlabel("CLIENT")
axs[2].set_ylabel("Total Behaviors")
axs[2].tick_params(axis="x", rotation=45)

fig.suptitle("Combined Behavior Data Analysis", fontsize=16)
plt.subplots_adjust(wspace=0.5)


plt.tight_layout()
plt.show()

print(df.head())