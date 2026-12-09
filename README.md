# Web Scraping — Book Catalog Data Pipeline

## Overview
This project extracts structured product, pricing, rating, and availability data across multiple web pages using Python and exports the cleaned dataset into a CSV file for downstream analysis.

## Tech Stack
* **Language:** Python 3
* **Libraries:** `requests`, `beautifulsoup4`, `pandas`

## Project Structure
```text
CodeAlpha_WebScraping/
├── scraper.py          # Multi-page web scraping script
├── books_scraped.csv   # Output dataset (100 records)
└── README.md           # Project documentation
```

## Features
* Paginates through multiple catalog pages automatically.
* Parses HTML elements to extract book titles, prices (£), star ratings, and stock availability.
* Cleans currency symbols and encoding artifacts before exporting to `books_scraped.csv`.

## How to Run
1. Install the required dependencies:
   ```bash
   pip install requests beautifulsoup4 pandas
   ```
2. Run the scraper script:
   ```bash
   python scraper.py
   ```

# Exploratory Data Analysis (EDA) — Book Catalog Dataset

## Overview
This project performs exploratory data analysis on the scraped book catalog dataset to audit data quality, summarize distributions, and test relationships between product pricing and customer star ratings.

## Tech Stack
* **Language:** Python 3
* **Libraries:** `pandas`

## Project Structure
```text
CodeAlpha_EDA/
├── eda.py              # Statistical analysis and data audit script
├── books_scraped.csv   # Input dataset
└── README.md           # Project documentation
```

## Key Analysis Steps
* **Data Quality Audit:** Checked data types, missing values, and duplicate records.
* **Descriptive Statistics:** Computed mean, median, standard deviation, and quartile ranges for book prices.
* **Feature Encoding:** Mapped categorical star ratings (`One` to `Five`) into numerical values (`1` to `5`).
* **Pattern & Anomaly Detection:** Grouped average and median prices by star rating, identified top-priced outliers, and calculated price-vs-rating correlation.

## How to Run
1. Install the required dependency:
   ```bash
   pip install pandas
   ```
2. Run the analysis script:
   ```bash
   python eda.py
   ```


# Data Visualization — Book Catalog Insights

## Overview
This project transforms exploratory data findings into high-resolution, presentation-ready charts using Matplotlib and Seaborn to communicate pricing distributions and inventory patterns.

## Tech Stack
* **Language:** Python 3
* **Libraries:** `pandas`, `matplotlib`, `seaborn`

## Project Structure
```text
CodeAlpha_DataVisualization/
├── visualize.py                # Visualization generation script
├── books_scraped.csv           # Input dataset
├── 1_price_distribution.png    # Histogram & KDE of book prices
├── 2_rating_counts.png         # Bar chart of inventory by star rating
├── 3_price_vs_rating.png       # Boxplot of price spread across ratings
└── README.md                   # Project documentation
```

## Visuals Generated
1. **Price Distribution (`1_price_distribution.png`):** Histogram with kernel density estimate (KDE) illustrating overall price spread.
2. **Inventory Count by Star Rating (`2_rating_counts.png`):** Count plot comparing book volume across 1-to-5 star tiers.
3. **Price Spread by Star Rating (`3_price_vs_rating.png`):** Boxplot highlighting medians, interquartile ranges, and pricing variance per rating.

## How to Run
1. Install the required dependencies:
   ```bash
   pip install pandas matplotlib seaborn
   ```
2. Run the visualization script:
   ```bash
   python visualize.py
   ```
