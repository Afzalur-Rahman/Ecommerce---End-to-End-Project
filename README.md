# Ecommerce---End-to-End-Project   


<img width="1920" height="1080" alt="PowerBi Final visuals demo" src="https://github.com/user-attachments/assets/baecf12c-5728-4529-98e3-50c7ffb0801e" />


# End-to-End E-Commerce Sales & Profit Analysis

An end-to-end data analysis project transforming raw, messy e-commerce records into an interactive Power BI dashboard. I used Python for data cleaning and feature engineering, MySQL for relational storage and querying, and Power BI for executive reporting.

![Power BI Dashboard Preview](images/PowerBi%20Final%20visuals%20demo.png)

## Project Workflow
`Raw Excel Data` ➔ `Python (Cleaning & Feature Engineering)` ➔ `MySQL Database` ➔ `SQL Analysis` ➔ `Power BI Dashboard`

## Tools & Technologies
* **Python (Pandas, NumPy, SQLAlchemy):** Data cleaning, validation, feature engineering, and automated database loading.
* **MySQL:** Data warehousing and ad-hoc business querying.
* **Power BI:** DAX calculations, KPI tracking, and interactive data visualization.

---

## Key Steps & Methodology

### 1. Data Cleaning & Preprocessing (Python)
Working with `Ecommerce_Unclean_Project.xlsx`, I built a repeatable cleaning pipeline to prepare the dataset for analysis:
* **Deduplication & Null Handling:** Removed duplicate rows, standardized inconsistent null strings (`"N/A"`, `"NULL"`, blanks), and imputed missing discounts, phone numbers, and delivery dates.
* **Text & Format Standardization:** Stripped leading/trailing whitespace, formatted names and locations to Title Case, and filtered out invalid email addresses.
* **Type Casting & Validation:** Converted dates to standard datetime objects, cast quantities and prices to numeric types, and removed invalid records with negative order quantities.

### 2. Feature Engineering
To enable deeper financial and time-series analysis, I derived several new metrics:
* **Financials:** `Sales` (Qty × Unit Price), `Net Amount` (post-discount revenue), and estimated `Profit` (20% margin).
* **Time Intelligence:** Extracted `Year`, `Month`, and `Weekday` from order dates to uncover seasonal and weekly buying patterns.

### 3. Database Integration & SQL Analysis
Using `SQLAlchemy` and `PyMySQL`, I pushed the cleaned dataset directly into a local MySQL database (`orders` table) and ran queries to evaluate:
* Overall revenue, total order volume, and cancellation rates.
* Top-performing products and highest-profit categories.
* Revenue distribution across cities, months, and payment modes.

### 4. Interactive Power BI Dashboard
Connected Power BI to the MySQL database and built custom DAX measures (**Total Sales**, **Total Profit**, **Total Orders**, and **Average Order Value**) to power an interactive report featuring:
* **Executive KPI Cards** for high-level performance tracking.
* **Trend & Category Visuals:** Monthly sales trends, category/product revenue breakdowns, profit margins by category, and geographic sales distribution.
* **Operational Breakdowns:** Payment mode and order status distributions.
* **Interactive Slicers:** Filter dynamically by Year, Month, Category, City, and Payment Mode.

---

## Repository Structure
* `data/` — Raw (`Ecommerce_Unclean_Project.xlsx`) and cleaned (`Clean_Ecommerce.csv`) datasets.
* `notebooks/` — Jupyter Notebook (`EcommerceFirstProject.ipynb`) containing the complete Python cleaning and SQL export code.
* `powerbi/` — Power BI Desktop file (`ecommerceDashboard.pbix`) and static PDF export (`ecommerceDashboard.pdf`).
* `images/` — Screenshots of the final dashboard, Python script execution, and MySQL queries.
