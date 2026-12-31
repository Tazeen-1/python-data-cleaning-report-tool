# Python Data Cleaning and Report Tool

A Python project that cleans messy student data from a CSV file and generates a summary report. It removes duplicate and invalid records, fixes missing values and formatting, and saves clean, ready-to-use data.

## Problem
Real-world data is rarely clean. It contains duplicate rows, missing values, extra spaces, wrong capitalisation, and invalid entries like marks above 100 or negative age. Analysing such data gives wrong results.

## Features
- Removes duplicate records
- Removes invalid rows (missing name, age or marks)
- Validates age between 5 and 100 and marks between 0 and 100
- Fixes missing city values as Unknown
- Removes extra spaces and fixes capitalisation of names and cities
- Converts text numbers into proper numeric values
- Generates a report with total rows, duplicates removed, invalid rows removed, average marks, highest and lowest marks, topper, and students by city

## Technologies Used
- Python 3
- csv module for reading and writing CSV files
- collections.Counter for city-wise counting
- os module for file checking

## Project Files
- main.py - main program
- sample_data.csv - messy input data used for testing
- cleaned_data.csv - output after cleaning
- report.txt - generated summary report

## How to Run
1. Download or clone this repository
2. Open terminal in the project folder
3. Run: python main.py
4. Check cleaned_data.csv and report.txt

## Sample Output
    DATA CLEANING REPORT

    Total rows before cleaning: 12
    Total rows after cleaning: 7
    Duplicate rows removed: 1
    Invalid rows removed: 4
    Missing values fixed: 1

    Average marks: 81.00
    Highest marks: 95.0
    Lowest marks: 59.0
    Topper: Fatima Begum

## What I Learned
- Reading and writing CSV files in Python
- Data validation and handling missing values
- Removing duplicates using a set
- Generating reports from cleaned data

## Author
Tazeen Jamna
