import pandas as pd 
import numpy as np
import matplotlib.pyplot as plt

df=pd.read_csv('employee_attrition_messy.csv')

#Understanding the data
# print(type(df))
# print(df.head())
# print(df.columns)
# print(df.info())
# print(df.isnull().sum())

#Cleaning the data set
df=df.drop_duplicates()

df['Employee_ID']=df['Employee_ID'].astype(str)
Invalid_Ids=df[~df['Employee_ID'].str.match(r'^E\d{3}$')]
# print(Invalid_Ids)

df['Age']=pd.to_numeric(df['Age'],errors='coerce')
Mean_age=df['Age'].mean()
df['Age']=df['Age'].fillna(Mean_age)
df['Age']=df['Age'].astype(int)

# print(df['Gender'].value_counts().sum())
df['Gender']=df['Gender'].astype(str).str.capitalize()

# print(df['Department'].value_counts().sum())
df['Department']=df['Department'].astype(str).str.capitalize()

df=df.dropna(subset='Job_Role')
df['Job_Role']=df['Job_Role'].astype(str)

df['Monthly_Salary']=pd.to_numeric(df['Monthly_Salary'],errors='coerce')
Mean_salary=df['Monthly_Salary'].mean()
df['Monthly_Salary']=df['Monthly_Salary'].fillna(Mean_salary)
df['Monthly_Salary']=df['Monthly_Salary'].astype(int)

df['Work_Hours_Per_Week']=pd.to_numeric(df['Work_Hours_Per_Week'],errors='coerce')
Mean_salary=df['Work_Hours_Per_Week'].mean()
df['Work_Hours_Per_Week']=df['Work_Hours_Per_Week'].fillna(Mean_salary)
df['Work_Hours_Per_Week']=df['Work_Hours_Per_Week'].astype(int)

df['Performance_Score']=pd.to_numeric(df['Performance_Score'],errors='coerce')
Mean_salary=df['Performance_Score'].mean()
df['Performance_Score']=df['Performance_Score'].fillna(Mean_salary)
df['Performance_Score']=df['Performance_Score'].astype(int)


df['Years_At_Company']=pd.to_numeric(df['Years_At_Company'],errors='coerce')
Mean_salary=df['Years_At_Company'].mean()
df['Years_At_Company']=df['Years_At_Company'].fillna(Mean_salary)
df['Years_At_Company']=df['Years_At_Company'].astype(int)

# print(df['Attrition'].value_counts().head(10))

df['Attrition']=df['Attrition'].str.strip().str.lower()

mapping={
    'yes':'Yes',
    'y':'Yes',
    'no':'No',
    'n':'No'
}
df['Attrition']=df['Attrition'].map(mapping).fillna('Unspecified')

#Data cleaning done 

#Outliers 

df=df[df['Age'].between(18,100)]

mean_salary=df['Monthly_Salary'].mean()
std_Salary=df['Monthly_Salary'].std()
upper=mean_salary+3*std_Salary
lower=mean_salary-3*std_Salary
df=df[df['Monthly_Salary'].between(lower,upper)]

df=df[df['Performance_Score'].between(1,5)]

                   #EDA

#attrition analysis
Attrition_rate=df['Attrition'].value_counts().head()
Att_dept=df.groupby('Department')['Attrition'].value_counts().unstack()
Att_role=df.groupby('Job_Role')['Attrition'].value_counts().unstack()
Att_gender=df.groupby('Gender')['Attrition'].value_counts().unstack()

#salary and workoverload
Avg_Sal_Dept=df.groupby('Department')['Monthly_Salary'].mean()
Work_Att=df.groupby('Attrition')['Work_Hours_Per_Week'].mean()
Sal_Att=df.groupby('Attrition')['Monthly_Salary'].mean().reset_index()
print(Avg_Sal_Dept)

#performance insights
Perf_Att=df.groupby('Attrition')['Performance_Score'].mean().reset_index()

fig,axes =plt.subplots(4,2,figsize=(20,10))

plot=axes.flatten()
plot[0].pie(Attrition_rate.values,labels=Attrition_rate.index,startangle=90,colors=['lightBlue','red'],autopct='%1.1f%%')
plot[0].set_title('Attrition rate')

print(Att_dept)
department=Att_dept.index
no_att=Att_dept['No'].values
yes_att=Att_dept['Yes'].values

plot[1].bar(department,no_att,label='No Attrition',color='orange')
plot[1].bar(department,yes_att,bottom=no_att,label='Attrition',color='yellow')
plot[1].legend()

plot[2].bar(Avg_Sal_Dept.index,Avg_Sal_Dept.values,color='purple')
plot[2].set_title('Salary per department average')


# Example: assuming Att_gender is a DataFrame with columns ['Male', 'Female']
# and index = departments

genders = Att_gender.index
no_attrition = Att_gender['No'].values
yes_attrition = Att_gender['Yes'].values

plot[3].bar(genders, no_attrition, label='No Attrition', color='green')
plot[3].bar(genders, yes_attrition, bottom=no_attrition, label='Attrition', color='red')

plot[3].set_title('Attrition by Gender (Stacked)')
plot[3].set_xlabel('Gender')
plot[3].set_ylabel('Count')
plot[3].legend()


role=Att_role.index
no_role=Att_role['No'].values
yes_role=Att_role['Yes'].values

plot[4].bar(role,no_role,label='No Attrition',color='green')
plot[4].bar(role,yes_role,bottom=no_role,label='Attrition',color='red')
plot[4].legend()

plot[5].bar(Work_Att.index,Work_Att.values,color='black')
plot[5].set_title('Work Attrition')

plot[6].bar(Sal_Att['Attrition'],Sal_Att['Monthly_Salary'])
plot[6].set_title('salary attrition')

plot[7].bar(Perf_Att['Attrition'],Perf_Att['Performance_Score'],color='pink')
plot[7].set_title('performance score attrition')

df.to_csv('Cleaned and Insights attrition rate')
# plt.savefig('employee_attrition_eda.png', bbox_inches='tight')
plt.show()
print('Data saved succesfully! "Cleaned and Insights attrition rate"')





