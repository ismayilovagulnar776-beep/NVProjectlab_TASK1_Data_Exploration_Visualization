# Titanic: Data Exploration & Visualization

**NV ProjectLab | AI Engineer | Task 1**

<img width="1600" height="900" alt="image" src="https://github.com/user-attachments/assets/60c5db34-3a2d-4cad-b527-4eb934d6ab0a" />

## A Brief History of the Titanic

The Titanic was a British passenger ship built in Belfast, Northern Ireland. At the time, it was one of the largest and most luxurious ships in the world.

On April 10, 1912, the Titanic began its first voyage from Southampton, England, to New York City. However, during the journey, the ship hit an iceberg in the North Atlantic Ocean and sank on April 15, 1912.

More than 1,500 people lost their lives, while around 700 people survived.

The Titanic disaster became one of the most famous tragedies in maritime history. More than a century later, its story continues to attract worldwide attention.

**Sources:**
- [NOAA – R.M.S. Titanic](https://noaa.gov/node/8383)
- [Royal Museums Greenwich – RMS Titanic facts](https://www.rmg.co.uk/stories/maritime-history/rms-titanic-facts)
- [World History Encyclopedia – RMS Titanic](https://www.worldhistory.org/RMS_Titanic/)

## 1.Project Overview

The Titanic dataset is a well-known dataset used for exploring passenger information and analyzing survival patterns.
In this project, I use Python to clean, analyze, and visualize the data.

The main goal is to understand how passenger information is related to survival. I also look for interesting patterns and useful results in the dataset.

The project explores different factors, such as age, gender, passenger class, and family size. It also looks at how these factors may be related to survival. Passenger class (Pclass) is used to understand the passengers' social and economic background.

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

## 4. Tools & Technologies
The project was developed using the following tools and libraries:

- Python 3.12
- Jupyter Notebook 1.1.1
- Pandas 3.0.6
- NumPy 2.5.4
- Matplotlib 3.11.2
- Seaborn 0.13.2
- Pytest 9.2.0

To install all required libraries, run:
```bash
pip install -r requirements.txt
```

## 5. Project Structure

```text
NVProjectlab_TASK1_Data_Exploration_Visualization/
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── data/
│   └── titanic.csv
│
├── notebook/
│   └── Titanic_Data_Analysis.ipynb
│
├── reports/
│   └── figures/
│       ├── output1.png
│       ├── output2.png
│       ├── output3.png
│       ├── output4.png
│       ├── output5.png
│       ├── output6.png
│       ├── output7.png
│       ├── output8.png
│       ├── output9.png
│       └── output10.png
│
├── src/
│   ├── __init__.py
│   └── stats.py
│
├── tests/
│   ├── __init__.py
│   └── test_stats.py
│
├── .gitignore
├── README.md
├── pytest.ini
└── requirements.txt
```
## 6. Data Understanding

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

## 7. Data Cleaning

The dataset was examined for potential data quality issues before conducting exploratory data analysis.

The following aspects were checked:

- Missing values
- Duplicate records
- Outliers
- Incorrect data types
- Inconsistent data formats

Each issue was evaluated based on the characteristics of the dataset. Data was modified only where necessary.

## Missing Values

The initial inspection identified missing values in three columns: `Age`, `Cabin`, and `Embarked`.

### Investigation and Decisions

- **Embarked:** Two passengers (`PassengerId` 62 and 830) have missing values in the `Embarked` column. Both passengers share the same ticket number (`113572`), cabin (`B28`), and fare (`80.00`), suggesting that they may have traveled together. Historical passenger information indicates that both passengers boarded at Southampton (`S`). However, their original dataset values were left unchanged to preserve the source data.

- **Age and Cabin:** Missing values were found in both columns. Since the available dataset does not provide sufficient information to reliably recover these values, they were retained without adding external information or removing passenger records.

No rows were removed because of missing values.

## Duplicate Records

The dataset was examined for repeated values within individual columns and fully duplicated rows.

### Observations

- Repeated values in categorical columns such as `Survived`, `Pclass`, `Sex`, and `Embarked` are expected.
- Repeated values in numerical columns such as `Age`, `SibSp`, `Parch`, and `Fare` are also normal.
- Repeated `Ticket` numbers may indicate passengers who traveled together, such as family members or other groups.
- Some passengers also share the same cabin.

### Decision

Repeated values within individual columns do not necessarily indicate duplicate passenger records.

A separate check for fully duplicated rows found no duplicates. Therefore, no records were removed.

## Incorrect Data Types

All column data types were inspected and found to be appropriate for their intended use. No data type conversions were necessary.

## Inconsistent Data Formats

Text columns were checked for unexpected values and leading or trailing whitespace.

Two values in the `Name` column contained extra spaces. These were corrected using the `strip()` method.

No other major formatting inconsistencies were identified.

## Outliers

Potential outliers in the `Age` and `Fare` columns were identified using the Interquartile Range (IQR) method.

Values below `Q1 - 1.5 × IQR` or above `Q3 + 1.5 × IQR` were classified as potential outliers.

Boxplots were created to visualize potential outliers in both columns.

The analysis identified:

- `Age`: 11 potential outliers
- `Fare`: 116 potential outliers

The `Fare` column contains particularly high values, with the maximum fare being approximately 512.

These observations were retained because extreme values may represent genuine passenger characteristics rather than data entry errors. No records were removed based on the IQR analysis.

<img width="1190" height="390" alt="image" src="https://github.com/user-attachments/assets/88ddcd87-5498-449d-81f4-4b2b9c09471c" />


**Zero fare:** 15 passengers have a fare of 0. My research suggests they were not ordinary paying passengers:

- 4 American Line employees travelling to New York ([source](https://www.encyclopedia-titanica.org/titanic-survivor/william-henry-tornquist.html))
- 8 members of the Harland & Wolff guarantee group ([source](https://encyclopedia-titanica.org/titanic-guarantee-group/))
- 3 people with complimentary tickets: Fry, Harrison and Reuchlin ([source](https://encyclopedia-titanica.org/community/posts/417685))

The dataset itself does not explain the zero values, and some historical records differ, so I kept them unchanged.


## 8. Exploratory Data Analysis (EDA)

### Challenge 1: Did women survive more often than men?

| Sex | Survival rate |
|---|---|
| Female | 74.2% |
| Male | 18.9% |

**Insight:** The survival rate of women was much higher than the survival rate of men. The difference is about 55 percentage points.

### Challenge 2: Was passenger class related to survival?

| Class | Survival rate |
|---|---|
| 1st | 63.0% |
| 2nd | 47.3% |
| 3rd | 24.2% |

**Insight:** Passengers in higher classes had higher survival rates.

### Challenge 3: What made a bigger difference, sex or class?

| Class | Female | Male |
|---|---|---|
| 1st | 96.8% | 36.9% |
| 2nd | 92.1% | 15.7% |
| 3rd | 50.0% | 13.5% |

**Insight:** Sex shows a bigger difference than class. Even women in 3rd class (50.0%) survived more often than men in 1st class (36.9%).

### Challenge 4: Did children have a higher survival rate?

| Group | Passengers | Survived | Survival rate |
|---|---|---|---|
| Children (under 18) | 113 | 61 | 54.0% |
| Adults (18 and over) | 601 | 229 | 38.1% |

**Insight:** Children had a higher survival rate than adults. 177 passengers with unknown age are not included.

### Challenge 5: Was it an advantage to travel with family?

| Family size | Survival rate |
|---|---|
| 1 (alone) | 30.4% |
| 2 | 55.3% |
| 3 | 57.8% |
| 4 | 72.4% |
| 5 | 20.0% |
| 6 | 13.6% |
| 7 | 33.3% |
| 8 | 0.0% |
| 11 | 0.0% |

**Insight:** Passengers with small families (2 to 4 people) had higher survival rates than people who were alone or in large families. Large family groups have few passengers, so these results should be read carefully.
### Challenge 6: Was fare related to survival?

| Group | Passengers | Mean fare | Median fare |
|---|---|---|---|
| Did not survive | 549 | 22.12 | 10.50 |
| Survived | 342 | 48.40 | 26.00 |

**Insight:** Survivors usually had more expensive tickets. This may be connected to passenger class.

### Challenge 7: Did survival differ by port of embarkation?

| Port | Survival rate |
|---|---|
| Cherbourg (C) | 55.4% |
| Queenstown (Q) | 39.0% |
| Southampton (S) | 33.7% |

**Insight:** Passengers from Cherbourg had the highest survival rate. This does not mean that the port itself affected survival. Passenger class may explain part of the difference.

### Challenge 8: How was age related to passenger class?

| Class | Mean age | Median age |
|---|---|---|
| 1st | 38.2 | 37 |
| 2nd | 29.9 | 29 |
| 3rd | 25.1 | 24 |

**Insight:** Passengers in 1st class were older on average. Passengers with unknown age are not included.

### Challenge 9: Who were the youngest and oldest passengers?

### Youngest Passenger

<img width="400" height="600" alt="image" src="https://github.com/user-attachments/assets/2bc112b7-327c-418b-baac-089f19f80807" />


**Age:** 0.42 years (approximately 5 months)  
**Name:** Assad Alexander Thomas  
**Passenger Class:** 3rd Class  
**Gender:** Male  
**Survived:** Yes

Although Assad Alexander Thomas was identified as the youngest passenger in the dataset (approximately 5 months old), historical records show that Millvina Dean was the youngest passenger aboard the Titanic. She was only about 2 months old during the voyage. However, she is not included in the dataset used in this analysis.

### Oldest Passenger

<img width="449" height="561" alt="image" src="https://github.com/user-attachments/assets/6ff11892-2465-42e4-9fca-a43240888ae5" />


**Age:** 80 years  
**Name:** Algernon Henry Wilson Barkworth  
**Passenger Class:** 1st Class  
**Gender:** Male  
**Survived:** Yes


### But... A Historical Data Discovery!
After identifying Algernon Henry Wilson Barkworth as the oldest passenger in the dataset (80 years old), I decided to investigate this result further.
Historical research revealed an interesting discrepancy: Barkworth was actually 47 years old at the time of the Titanic disaster in 1912. The age of 80 recorded in the dataset refers to his age at death in 1945, not his age during the voyage.
To investigate further, I used the following code to examine the five oldest passengers recorded in the dataset:
```python
titanic.iloc[titanic['Age'].nlargest(5).index]
```
The results showed that after Barkworth (80), the next oldest passenger was Johan Svensson (74).
After further historical research, Johan Svensson was identified as the oldest passenger among these records, at 74 years old.
**Key Finding:** This investigation revealed a historical age discrepancy in the Titanic dataset. Barkworth's age appears to have been incorrectly recorded, demonstrating why data analysis should go beyond simply accepting dataset values and should include validation against reliable historical sources.

<img width="473" height="648" alt="image" src="https://github.com/user-attachments/assets/8e1a0959-48a3-446b-803c-068f162ff0c5" />


**Age:** 74 years  
**Name:** Johan Svensson  
**Passenger Class:** 3rd Class  
**Gender:** Male  
**Survived:** No

**Sources:**
- [Encyclopedia Titanica – Assad Alexander Thomas](https://encyclopedia-titanica.org/titanic-survivor/assad-alexander-thomas-tannous.html)
- [Guinness World Records – Millvina Dean](https://www.guinnessworldrecords.com/news/2023/2/miraculous-story-of-the-youngest-titanic-survivor-millvina-dean-737507)
- [Encyclopedia Titanica – Algernon Barkworth](https://www.encyclopedia-titanica.org/titanic-survivor/algernon-barkworth.html)
- [Encyclopedia Titanica – Johan Svensson](https://www.encyclopedia-titanica.org/titanic-victim/johan-svensson.html)

### Challenge 10: Did passengers with the same ticket number have the same outcome?

There are 134 ticket numbers shared by two or more passengers.

| Outcome of the group | Number of tickets |
|---|---|
| All survived | 48 |
| All died | 37 |
| Mixed | 49 |

**Insight:** In 85 of 134 groups (63.4%), all passengers had the same outcome. This suggests a connection, but it does not prove that sharing a ticket affected survival.
## 9. Statistical Analysis

In addition to the exploratory data analysis, this project includes reusable statistical functions. They are stored in `src/stats.py` and are imported into the Jupyter Notebook.

### Overall Survival Rate

The `calculate_survival_rate()` function calculates:
- The total number of passengers.
- The number of passengers who survived.
- The overall survival rate.

### 95% Wilson Confidence Interval

The `wilson_confidence_interval()` function calculates a 95% Wilson confidence interval for a survival proportion.

A confidence interval gives a range of values that helps describe the uncertainty around an estimated survival rate. The Wilson method is suitable for proportions, including small samples and rates close to 0% or 100%.

### Group Survival Analysis

The `calculate_group_survival()` function calculates survival rates for groups in a selected column. It also returns a Wilson confidence interval for each group. This can be used to compare categories such as passenger class.

### Sex-Based Survival Analysis

The `calculate_sex_survival()` function compares survival rates for female and male passengers and provides confidence intervals for the groups.

### Statistical Functions

The following functions are available in `src/stats.py`:

```python
from src.stats import (
    wilson_confidence_interval,
    calculate_survival_rate,
    calculate_group_survival,
    calculate_sex_survival
)
```

Keeping these functions in a separate Python module makes the statistical calculations reusable and easier to test.

## 10. Data Visualization

In this section, I use charts to present the analysis results.

The visualizations help to understand survival patterns based on passenger gender, age, passenger class, ticket fare, family size, and embarkation port.

![Survival by sex](reports/figures/output1.png)
![Survival by class](reports/figures/output2.png)
![Survival by class and sex](reports/figures/output3.png)
![Children and adults](reports/figures/output4.png)
![Survival by family size](reports/figures/output5.png)
![Fare by survival](reports/figures/output6.png)
![Survival by port](reports/figures/output7.png)
![Age by class](reports/figures/output8.png)
![Age distribution](reports/figures/output9.png)
![Shared-ticket groups](reports/figures/output10.png)

## 11. Key Findings & Insights

* Women had a much higher survival rate (74.2%) than men (18.9%).
* Survival rates were higher in higher classes: 63.0% in 1st, 47.3% in 2nd, and 24.2% in 3rd class.
* Sex showed a bigger difference than class. Women in 3rd class (50.0%) survived more often than men in 1st class (36.9%).
* Children under 18 survived more often (54.0%) than adults (38.1%). Passengers with unknown age are not included.
* Small families (2 to 4 people) had higher survival rates than solo passengers and large families.
* In 85 of 134 shared-ticket groups (63.4%), all passengers had the same outcome.

## 12. Testing

This project uses **pytest** to test the statistical functions in `src/stats.py`.

The test file is `tests/test_stats.py`. It contains 24 tests that check:

- Wilson confidence interval calculations using expected numerical values for both 95% and 90% confidence levels.
- Edge cases, including zero successes and all successes.
- Overall survival rate calculations, including passenger counts, survivor counts, survival rates, and confidence intervals.
- Group survival calculations, including passenger counts and survival rates for each passenger class.
- Sex-based survival calculations, including passenger counts and survival rates for female and male passengers.
- Error handling for empty data, missing columns, missing values, invalid inputs, and incorrect data types.

The tests include specific expected values to verify the accuracy of statistical calculations, rather than checking only whether the results fall within a valid range.

### Run the Tests Locally

Open a terminal in the main project folder and install the packages:

```bash
pip install pytest pandas
```

Then run:

```bash
python -m pytest -v
```

The successful local test run should show:

```text
24 passed
```

You can also install all project dependencies with:

```bash
pip install -r requirements.txt
```

### Local Test Result

The screenshot below shows the test run from the project terminal. All 24 tests passed.

<img width="1180" height="837" alt="image" src="https://github.com/user-attachments/assets/e5aa608d-22b2-40f7-ac59-d898fed3978c" />

### GitHub Actions

The project includes a workflow in `.github/workflows/ci.yml`. GitHub Actions can run the pytest test suite automatically when code is pushed or a pull request is opened. This helps check that the statistical functions continue to work after changes.

The local test result and the GitHub Actions workflow provide two ways to check the project: one on the local computer and one on GitHub.

## 13. Conclusion

This project used data cleaning, exploratory analysis, and visualization to study the Titanic dataset. Sex, passenger class, age, and family size were all related to survival. These results show relationships, but they do not prove causes.

## 14. How to Run the Project

1. Clone the repository:

```bash
git clone https://github.com/ismayilovagulnar776-beep/NVProjectlab_TASK1_Data_Exploration_Visualization.git
```

2. Install the required libraries:

```bash
cd NVProjectlab_TASK1_Data_Exploration_Visualization
pip install -r requirements.txt
```

3. Open Jupyter Notebook:

```bash
jupyter notebook
```

4. Open `notebook/Titanic_Data_Analysis.ipynb` and run the cells.

5. Run the statistical tests:

   ```bash
   python -m pytest -v
   ```

## Author

Gulnar Ismayilova
NV ProjectLab, AI Engineer, Task 1

