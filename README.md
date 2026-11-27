# InsightMart – Retail Business Decision Support System

InsightMart is a Python-based retail business intelligence and decision support application designed to analyse sales performance, identify potential business problems, simulate discount scenarios, and track business decisions.

The application provides an interactive dashboard that helps users explore retail data and understand business performance through data analysis and visualizations.

## Project Objectives

- Analyse retail sales and profit performance.
- Identify potential loss-making products and low-performing business areas.
- Visualize category, regional, and monthly sales performance.
- Explore simplified discount scenarios and their estimated profit impact.
- Record business decisions and compare profit before and after an action.

## Key Features

### 1. Data Cleaning and Preprocessing
- Load retail data using Pandas.
- Inspect missing values and duplicate records.
- Convert date columns into datetime format.
- Create additional columns such as Order Year, Order Month, Shipping Days, and Profit Margin.
- Export the cleaned dataset.

### 2. SQL-Based Business Analysis
- Store the cleaned dataset in an SQLite database.
- Perform SQL queries to analyse sales, profit, products, categories, regions, and discounts.

### 3. Interactive Business Intelligence Dashboard
- Display key performance indicators:
  - Total Sales
  - Total Profit
  - Quantity Sold
  - Total Records
  - Profit Margin
- Filter records by category, region, and order date.
- Visualize category performance, regional profit, and monthly sales trends.
- Compare sales and profit across categories.

### 4. Business Problem Detective
- Identify products with negative total profit.
- Find the category and region with the lowest total profit.
- Highlight transactions involving high discounts.
- Display findings and suggested actions.

### 5. What-If Discount Simulator
- Allow users to select a hypothetical discount percentage.
- Calculate an estimated profit difference using a simplified assumption.
- Compare current profit with simulated profit.

**Note:** This is an illustrative scenario calculation, not a predictive model or guaranteed business forecast. It assumes sales and costs remain unchanged.

### 6. Decision Impact Tracker
- Record a business problem and action taken.
- Enter profit before and after the action.
- Calculate the recorded profit difference.
- Save and display decision history using a CSV file.

**Note:** The before-and-after values are entered by the user. The tracker records the reported change; it does not independently verify that the action caused it.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Data cleaning and analysis |
| SQLite | Database management |
| SQL | Business data queries |
| Streamlit | Interactive dashboard |
| Plotly Express | Data visualization |

## Project Structure

```text
InsightMart/
│
├── data/
│   └── superstore.csv
│
├── utils/
│   ├── data_cleaning.py
│   ├── database.py
│   ├── problem_detective.py
│   ├── what_if_simulator.py
│   └── impact_tracker.py
│
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

Generated files such as the SQLite database, cleaned dataset, and impact history are created when the application runs.

## Dataset

This project uses the Sample Superstore retail dataset.

Source: [Kaggle – Sample Superstore Dataset](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final)

Download the dataset and place the original CSV file inside the `data` folder as:

`superstore.csv`

Check the dataset's license and usage conditions before redistributing it.

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd insightmart
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment on Windows

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Prepare the dataset

Download the Sample Superstore dataset from Kaggle and place it at:

```text
data/superstore.csv
```

Make sure the `data` folder exists.

### 6. Clean the dataset

```bash
python utils/data_cleaning.py
```

### 7. Create and populate the SQLite database

```bash
python utils/database.py
```

### 8. Run the application

```bash
streamlit run main.py
```

The application will open in your browser.

## Learning Outcomes

Through this project, I practised:

- Python programming and modular code organization.
- Data cleaning and preprocessing.
- Pandas-based exploratory data analysis.
- SQL queries and SQLite database integration.
- Interactive dashboard development.
- Business performance analysis.
- Scenario-based calculations and decision tracking.

## Future Enhancements

- Add more business performance metrics.
- Introduce predictive sales analysis.
- Improve recommendation logic.
- Add exportable business reports.
- Add more advanced scenario simulations.

## Author

**Sanofar Thasleem K.**

B.Tech – Artificial Intelligence and Data Science

*InsightMart – Turning Retail Data into Business Insights.*
