## 1. Project Overview

The Titanic dataset is a well-known dataset used for exploring passenger information and analyzing survival patterns.
In this project, I use Python to clean, analyze, and visualize the data.

The main goal is to understand how passenger information is related to survival. I also look for interesting patterns and useful results in the dataset.

The project explores different factors, such as age, gender, passenger class, and family size. It also looks at how these factors may affect survival. Passenger class (Pclass) is used to understand the passengers' social and economic background.

## 2. Project Objectives

* Understand the dataset and its columns.
* Find and handle missing values and duplicate data.
* Identify unusual values in the dataset.
* Explore the relationship between passenger features and survival.
* Find interesting patterns in the data.
* Present the results using clear charts and simple explanations.
## 3. Dataset Description

**Dataset Name:** Titanic - Machine Learning from Disaster

**Source:** [Kaggle Titanic Competition](https://www.kaggle.com/competitions/titanic/data)

**Number of Records:** 891 passengers

**Number of Columns:** 12

**Target Variable:** Survived

### Dataset Columns

| Column | Description |
|---|---|
| PassengerId | Unique passenger identifier |
| Survived | Survival status (0 = No, 1 = Yes) |
| Pclass | Passenger ticket class (1, 2, 3) |
| Name | Passenger name |
| Sex | Passenger gender |
| Age | Passenger age |
| SibSp | Number of siblings/spouses aboard |
| Parch | Number of parents/children aboard |
| Ticket | Ticket number |
| Fare | Passenger fare |
| Cabin | Cabin number |
| Embarked | Port of embarkation |

## Tools & Technologies

* Python
* Jupyter Notebook
* Pandas
* NumPy
* Matplotlib
* Seaborn

## Project Structure

```text
NVProjectlab_TASK1_Data_Exploration_Visualization/
│
├── data/
│   └── titanic.csv
│
├── notebooks/
│   └── Titanic_Data_Analysis.ipynb
│
├── reports/
│   └── figures/
│
├── README.md
├── requirements.txt
└── .gitignore
```
## 4. Data Understanding

In this section, I explore the dataset to understand its structure and main characteristics.
The following steps are included:

* Check the first rows of the dataset.
* Find the number of rows and columns.
* Examine column names and data types.
* Check for missing values.
* Review basic statistical information.

### Initial Dataset Overview

* The dataset contains 891 rows and 12 columns.
* It includes numerical and categorical data.
* Missing values were found in the Age, Cabin, and Embarked columns.

The results of this step will help guide the data cleaning process.

## Data Cleaning

The dataset will be investigated for the following data quality issues:

- Missing values
- Duplicate records
- Outliers
- Incorrect data types
- Inconsistent data formats

Cleaning strategies will be selected based on the characteristics of each variable.

## Missing Values

The first check showed missing values in three columns: `Age`, `Cabin`, and `Embarked`.

### Investigation and Decisions

* **Embarked:** Two passengers (`PassengerId` 62 and 830) have no `Embarked` value. They have the same ticket number (113572), cabin number (B28), and fare (80.00). This suggests that they traveled together.
  Historical passenger records show that Martha Stone boarded at Southampton. Amelie Icard was her personal maid and traveled with her. Therefore, both missing values were filled with `S` (Southampton).
* **Age and Cabin:** Some of this information may exist in historical sources, but it is missing in this dataset. These missing values were kept, and no external data was added for these two columns.

## Duplicate Records

The dataset was checked for repeated values in each column and for fully identical rows.

### Observations

* `Survived`, `Pclass`, `Sex`, and `Embarked` are categorical columns, so repeated values are normal. Some passengers also share a cabin.
* Repeated values in `Age`, `SibSp`, `Parch`, and `Fare` are also expected.
* Repeated `Ticket` numbers may show that some passengers traveled together, for example as family members or friends.

### Decision

Repeated values in a column do not mean that passenger records are duplicated. For this reason, no data was removed. Fully identical rows were also checked, and none were found.

## Incorrect Data Types

All column data types were checked and found to be suitable. No changes were needed.

## Inconsistent Data Formats

Text columns were checked for extra spaces and unexpected values. Two values in the `Name` column had extra spaces, and they were removed. No other major problems were found.
## Outliers

The `Age`, `Fare`, `SibSp`, and `Parch` columns were checked with the IQR method. Values below `Q1 - 1.5 × IQR` or above `Q3 + 1.5 × IQR` were counted as outliers.

There are 11 outliers in `Age`, 116 in `Fare`, 46 in `SibSp`, and 213 in `Parch`. The biggest differences are in `Fare`, where the highest value is about 512. `Parch` has many outliers because most of its values are 0.

These values look real, so no data was removed.
