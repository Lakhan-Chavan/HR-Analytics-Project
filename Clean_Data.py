import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("HR-Employee-Attrition.csv")
print(df.head())          

print(df.tail())

print(df.shape)

print(df.columns)   

print(df.dtypes)

df.info()

df.describe()

print(df.isnull().sum())

print(df.isnull().sum().sum())

missing_percent = (df.isnull().sum() / len(df)) * 100

print(missing_percent[missing_percent > 0])

df['Age'] = df['Age'].fillna(df['Age'].median())

df['Department'] = df['Department'].fillna(
    df['Department'].mode()[0]
)

print(df.duplicated().sum())

df = df.drop_duplicates()
print(df.duplicated().sum())

print(df['EmployeeNumber'].duplicated().sum())

for col in df.columns:
    print(col, df[col].nunique())

df = df.drop(
    columns=['EmployeeCount', 'Over18', 'StandardHours']
)

print(df.dtypes)

categorical_columns = [
    'Department',
    'Gender',
    'JobRole',
    'EducationField',
    'MaritalStatus',
    'Attrition'
]

for col in categorical_columns:
    df[col] = df[col].astype('category')


df.columns = (
    df.columns
    .str.strip()
    .str.replace(' ', '_')
)

print(df['Gender'].unique())

print(df['Attrition'].unique())

print(df['Department'].unique())

for col in df.select_dtypes(include='object').columns:
    df[col] = df[col].str.strip()

sns.boxplot(x=df['MonthlyIncome'])

plt.title("Monthly Income Outliers")
plt.show()

sns.boxplot(x=df['Age'])

plt.title("Employee Age Outliers")
plt.show()

df['AgeGroup'] = pd.cut(
    df['Age'],
    bins=[17, 25, 35, 45, 55, 65],
    labels=['18-25', '26-35', '36-45',
            '46-55', '56-65']
)

df['SalarySlab'] = pd.cut(
    df['MonthlyIncome'],
    bins=[0, 3000, 6000, 10000, float('inf')],
    labels=['Low', 'Medium', 'High', 'Very High']
)

df['ExperienceGroup'] = pd.cut(
    df['YearsAtCompany'],
    bins=[-1, 2, 5, 10, float('inf')],
    labels=['0-2 Years', '3-5 Years',
            '6-10 Years', '10+ Years']
)

print("Rows and Columns:", df.shape)

print("Missing Values:")
print(df.isnull().sum().sum())

print("Duplicate Records:")
print(df.duplicated().sum())

print("Data Types:")
print(df.dtypes)

print("First 5 Records:")
print(df.head())

df.to_csv(
    "HR_Cleaned_Data.csv",
    index=False
)

print("Data cleaning completed successfully!")





# import pandas as pd
# import numpy as np
# import matplotlib.pyplot as plt
# import seaborn as sns

df = pd.read_csv("HR_Cleaned_Data.csv")

print(df.head())

total_employees = df['EmployeeNumber'].nunique()

print("Total Employees:", total_employees)

print("Total Departments:",
      df['Department'].nunique())

print("Average Age:", df['Age'].mean())

print("Average Monthly Income:", df['MonthlyIncome'].mean())

print("Average Salary:",
      df['MonthlyIncome'].mean())

department_count = df['Department'].value_counts()

print(department_count)

department_count.plot(
    kind='bar',
    figsize=(8,5),
    title='Employees by Department'
)

plt.xlabel("Department")
plt.ylabel("Number of Employees")
plt.xticks(rotation=0)
plt.show()

attrition_count = df[
    df['Attrition'] == 'Yes'
].shape[0]

print("Employees Left:", attrition_count)

active_employees = df[
    df['Attrition'] == 'No'
].shape[0]

print("Active Employees:", active_employees)

attrition_rate = (
    attrition_count / len(df)
) * 100

print("Attrition Rate:", round(attrition_rate, 2), "%")

df['Attrition'].value_counts().plot(
    kind='pie',
    autopct='%1.1f%%',
    figsize=(6,6)
)

plt.title("Employee Attrition Analysis")
plt.ylabel("")
plt.show()

gender_count = df['Gender'].value_counts()

print(gender_count)

sns.countplot(
    data=df,
    x='Gender'
)

plt.title("Gender-wise Employee Distribution")
plt.show()

salary_analysis = df.groupby(
    'Department'
)['MonthlyIncome'].mean()

print(salary_analysis)

salary_analysis.plot(
    kind='bar',
    figsize=(8,5)
)

plt.title("Average Salary by Department")
plt.xlabel("Department")
plt.ylabel("Average Monthly Salary")
plt.show()

age_analysis = df['AgeGroup'].value_counts().sort_index()

print(age_analysis)

age_analysis.plot(
    kind='bar',
    figsize=(8,5)
)

plt.title("Employee Age Group Analysis")
plt.xlabel("Age Group")
plt.ylabel("Employee Count")
plt.show()

job_analysis = df['JobRole'].value_counts()

print(job_analysis)

job_attrition = df.groupby(
    'JobRole'
)['Attrition'].apply(
    lambda x: (x == 'Yes').sum()
)

print(job_attrition)

job_attrition.plot(
    kind='bar',
    figsize=(10,5)
)

plt.title("Attrition by Job Role")
plt.xlabel("Job Role")
plt.ylabel("Employees Left")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

overtime_analysis = pd.crosstab(
    df['OverTime'],
    df['Attrition']
)

print(overtime_analysis)

overtime_rate = pd.crosstab(
    df['OverTime'],
    df['Attrition'],
    normalize='index'
) * 100

print(overtime_rate)

overtime_rate.plot(
    kind='bar',
    stacked=True,
    figsize=(8,5)
)

plt.title("Attrition Percentage by Overtime")
plt.ylabel("Percentage")
plt.show()

satisfaction = df.groupby(
    'Department'
)['JobSatisfaction'].mean()

print(satisfaction)

report = pd.DataFrame({
    'Metric': [
        'Total Employees',
        'Employees Left',
        'Active Employees',
        'Attrition Rate',
        'Average Age',
        'Average Monthly Salary'
    ],
    'Value': [
        df['EmployeeNumber'].nunique(),
        (df['Attrition'] == 'Yes').sum(),
        (df['Attrition'] == 'No').sum(),
        round((df['Attrition'] == 'Yes').mean() * 100, 2),
        round(df['Age'].mean(), 2),
        round(df['MonthlyIncome'].mean(), 2)
    ]
})

print(report)

report.to_csv(
    "HR_Analysis_Report.csv",
    index=False
)
