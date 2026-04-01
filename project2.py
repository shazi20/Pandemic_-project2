import pandas as pd
import matplotlib.pyplot as plt

df=pd.read_csv("Historical_Pandemic_Epidemic_Dataset.csv")

print(df.head())
print(df.columns)

# Remove missing values
df = df.dropna()

# Convert numeric columns if needed
df['Estimated_Deaths'] = pd.to_numeric(df['Estimated_Deaths'], errors='coerce')
 
top_deaths = df.sort_values(by='Estimated_Deaths', ascending=False).head(10)
print(top_deaths[['Event_Name', 'Estimated_Deaths']])

pathogen_count = df['Pathogen_Type'].value_counts()
print(pathogen_count)

century_avg = df.groupby('Century')['Estimated_Deaths'].mean()
print(century_avg)

# bar graph 

top10 = df.sort_values(by='Estimated_Deaths', ascending=False).head(10)

plt.figure()
plt.bar(top10['Event_Name'], top10['Estimated_Deaths'])
plt.xticks(rotation=90)
plt.title("Top 10 Deadliest Pandemics")
plt.xlabel("Pandemic")
plt.ylabel("Deaths")
plt.tight_layout()
plt.show()


#pie chart
pathogen_count = df['Pathogen_Type'].value_counts()

plt.figure()
plt.pie(pathogen_count, labels=pathogen_count.index, autopct='%1.1f%%')
plt.title("Distribution of Pathogen Types")
plt.show()

# average deaths by century bar graph
century_avg = df.groupby('Century')['Estimated_Deaths'].mean()

plt.figure()
century_avg.plot(kind='bar')
plt.title("Average Deaths per Century")
plt.xlabel("Century")
plt.ylabel("Average Deaths")
plt.show()

plt.savefig("graph.png")

