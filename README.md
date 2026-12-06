# Lab 4 – Python Data Analytics

**Repository:** Lab-4-Python-Data-Analytics

This repository contains six Python programming tasks completed as part of Lab 4. It demonstrates the use of NumPy, Pandas, Matplotlib, and Seaborn for numerical computing, data analysis, data cleaning, and visualization.

## Technologies Used

- Python
- NumPy
- Pandas
- Matplotlib
- Seaborn
- Git and GitHub

## Questions and Tasks

### Q1 – NumPy Array Analyzer
- Find maximum, minimum, and mean.
- Display elements at odd indices.
- Add 5 to every array element using vectorized operations.

### Q2 – Pandas Student Eligibility
- Filter students based on marks and attendance.
- Sort eligible students by marks and name.
- Display the total number of eligible students.

### Q3 – Data Cleaning
- Identify and fill missing values using category-wise means.
- Display category averages.
- Save the cleaned data as `cleaned_data.csv`.

### Q4 – Sales Visualization
- Analyze total and highest sales.
- Generate a Matplotlib line chart.
- Generate a Seaborn bar chart.
- Save charts as `sales_line.png` and `sales_bar.png`.
- The submitted charts were generated using Sample 1.

### Q5 – Student Performance Analytics
- Calculate student averages and class average.
- Identify the topper.
- Check pass/fail conditions using subject marks and attendance.
- Save the report as `student_report.csv`.

### Q6 – Sales Category Analysis
- Calculate revenue using quantity × unit price.
- Identify the highest-revenue product.
- Calculate category-wise revenue.
- Save the report as `category_report.csv`.
- Generate `category_sales.png`.

## Repository Structure

```text
Lab-4-Python-Data-Analytics/
│
├── Q1_NumPy/
│   ├── main.py
│   └── samples/
│
├── Q2_Pandas/
│   ├── main.py
│   └── samples/
│
├── Q3_Data_Cleaning/
│   ├── main.py
│   ├── cleaned_data.csv
│   └── samples/
│
├── Q4_Visualization/
│   ├── main.py
│   ├── sales_line.png
│   ├── sales_bar.png
│   └── samples/
│
├── Q5_Student_Analytics/
│   ├── main.py
│   ├── student_report.csv
│   └── samples/
│
├── Q6_Sales_Analysis/
│   ├── main.py
│   ├── category_report.csv
│   ├── category_sales.png
│   └── samples/
│
├── .gitignore
└── README.md
```

## How to Run

1. Install Python 3.
2. Install the required libraries:

```bash
pip install numpy pandas matplotlib seaborn
```

3. Open the project folder in the terminal.
4. Run any question using:

```bash
python Q1_NumPy/main.py
```

Replace `Q1_NumPy` with the required question folder to run another program.

5. Enter the input when prompted.

## Testing

Each question includes three sample input files to demonstrate different test cases, including normal inputs, edge cases, and tie conditions.

## Author

**Om Shukla**  
B.Tech CSE (AI & ML)  
K.R. Mangalam University

