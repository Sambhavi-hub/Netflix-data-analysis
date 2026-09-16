# Netflix Movies and TV Shows — Data Analysis

## 📌 Project Overview

This project analyzes a Netflix Movies and TV Shows dataset using Python.

The main goal of this project is to clean the dataset, explore the available information, transform data using NumPy, and create visualizations to identify useful insights.

## 🛠️ Technologies Used

- Python
- NumPy
- Pandas
- Seaborn
- Matplotlib
- VS Code

## 📊 Dataset

The dataset contains information about Netflix movies and TV shows, including:

- Title
- Content type
- Creator
- Cast
- Release year
- Rating
- Duration
- Genres
- Country
- Description

The dataset contains **3,256 records and 11 columns**.

## 🧹 Data Cleaning

The following data-cleaning steps were performed:

- Checked the dataset structure and dimensions
- Checked for missing values
- Calculated missing-value percentages
- Checked for duplicate records
- Filled missing values in `creator`, `country`, and `genres`
- Verified the dataset after cleaning

No duplicate rows were found in the dataset.

## 🔢 NumPy Data Transformation

NumPy was used to create a new column that identifies whether the duration represents:

- Minutes for movies
- Seasons for TV shows

A numerical duration value was also extracted from the original `time` column.

## 📈 Visualizations

### 1. Movies vs TV Shows

This visualization compares the number of movies and TV shows in the dataset.

![Movies vs TV Shows](movies_vs_tvshows.png)

**Observation:**

The dataset contains **1,662 movies** and **1,594 TV shows**. Movies are slightly more numerous than TV shows, resulting in a fairly balanced distribution.

### 2. Netflix Titles by Release Year

This visualization shows the number of Netflix titles across different release years.

![Netflix Titles by Release Year](titles_by_year.png)

**Observation:**

The number of titles varies across release years. Some years contain considerably more titles than others, helping identify periods with higher levels of content production.

This visualization compares the number of movies and TV shows in the dataset.

**Observation:**

The dataset contains **1,662 movies** and **1,594 TV shows**. Movies are slightly more numerous than TV shows, resulting in a fairly balanced distribution.

### 2. Netflix Titles by Release Year

This visualization shows the number of Netflix titles across different release years.

**Observation:**

The number of titles varies across release years. Some years contain considerably more titles than others, helping identify periods with higher levels of content production.

## 💡 Key Learnings

Through this project, I learned how to:

- Load and explore a dataset using Pandas
- Identify and handle missing values
- Check for duplicate records
- Perform basic data cleaning
- Use NumPy for data transformation
- Create visualizations using Seaborn and Matplotlib
- Interpret graphs and extract insights
- Follow a basic data-analysis workflow

## 🎯 Conclusion

This project helped me understand the complete beginner-level data analysis workflow, starting from data loading and cleaning to visualization and interpretation.

It also gave me practical experience using Python libraries commonly used in data analysis.

## 👩‍💻 Author

**Sambhavi Petkar**

This project was created as part of my journey toward becoming a job-ready Data Analyst.