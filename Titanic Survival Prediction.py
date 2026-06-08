#You are a part of the rescue missions survey team, and you have been given a Titanic dataset to explore more about the Passengers who survived and didn't survive. Different features may be a responsible factor for the survival of a Passenger. You have to perform specified operations
#Review the dataframe description and values returned by head() to assess each variable's variable types.
#Compare the values returned from the head() method with each variable's data types by calling dtypes on the Titanic dataframe and print the result.
#Name the quantitative and categorical features of the given dataset.
#Check if any null values are present or not
import pandas as pd
# Load the Titanic dataset
titanic_data = pd.read_csv('Titanic Dataset.csv')
# Review the dataframe description and values returned by head()
print(titanic_data.head())
print(titanic_data.describe())
# Compare the values returned from the head() method with each variable's data types
print(titanic_data.dtypes)
# Name the quantitative and categorical features of the given dataset
quantitative_features = ['Age', 'Fare', 'SibSp', 'Parch']
categorical_features = ['Survived', 'Pclass', 'Name', 'Gender', 'Ticket', 'Cabin', 'Embarked'] 
print("Quantitative Features:", quantitative_features)
print("Categorical Features:", categorical_features)
# Check if any null values are present or not
null_values = titanic_data.isnull().sum()
print("Null values in each column:\n", null_values)
# print mean of age and fare
mean_age = titanic_data['Age'].mean()
mean_fare = titanic_data['Fare'].mean()
print("Mean Age:", mean_age)
print("Mean Fare:", mean_fare)
#print median of age and fare
median_age = titanic_data['Age'].median
median_fare = titanic_data['Fare'].median()
print("Median Age:", median_age)
print("Median Fare:", median_fare)
#print mode of age and fare
mode_age = titanic_data['Age'].mode
mode_fare = titanic_data['Fare'].mode()
print("Mode Age:", mode_age)
print("Mode Fare:", mode_fare)
#generate Quantitative variables summary statistics
quantitative_summary = titanic_data[quantitative_features].describe()
print("Quantitative Variables Summary Statistics:\n", quantitative_summary)
#generate Categorical variables summary statistics
categorical_summary = titanic_data[categorical_features].describe()
print("Categorical Variables Summary Statistics:\n", categorical_summary)
