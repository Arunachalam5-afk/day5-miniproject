# Titanic Data Explorer

## Project Overview

Titanic Data Explorer is a Python-based data analysis project that loads a Titanic dataset and performs basic exploratory data analysis (EDA). The program provides insights into the dataset by displaying its structure, identifying missing values, generating summary statistics, and detecting outliers using the IQR method.

## Features

* Load Titanic dataset using Pandas
* Display dataset shape and column information
* View the first 5 rows of the dataset
* Check for missing values and percentages
* Generate summary statistics for numeric columns
* Detect outliers using the Interquartile Range (IQR) method

## Technologies Used

* Python
* Pandas
* OpenPyXL (for Excel file support)

## Project Structure

```text
day5_project/
│
├── explorer.py
├── titanic_150.csv
└── README.md
```

## Installation

Install the required packages:

```bash
pip install pandas openpyxl
```

## Running the Project

Open a terminal in the project folder and run:

```bash
python explorer.py
```

## Output

The program displays:

* Dataset shape
* Column names and data types
* First five rows
* Missing value analysis
* Summary statistics
* Outlier detection results

## Dataset

The project uses a Titanic passenger dataset containing information such as:

* PassengerId
* Survived
* Pclass
* Name
* Sex
* Age
* SibSp
* Parch
* Ticket
* Fare
* Cabin
* Embarked

## Learning Outcomes

This project demonstrates:

* Reading datasets with Pandas
* Exploratory Data Analysis (EDA)
* Handling missing values
* Statistical analysis
* Outlier detection using IQR
* Writing modular Python functions

## Author

Arunachalam A 
