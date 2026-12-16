# Summit & Stream Outfitters - Interactive Sales Dashboard

## Project Information

- Author: Amanda Cruz
- Course: ITS 46600 - Data Visualization
- Development Path: Path B - Without an LLM

## Project Overview

This project is an interactive sales dashboard developed for 
Summit & Stream Outfitters, a fictional outdoor equipment retailer.

The purpose of this dashboard is to help regional sales managers 
analyze sales performance, profitability, customer spending, and 
geographic sales trends. Users can interact with filters to explore 
different areas of the business and make informed decisions.

The dashboard uses synthetic sales data from 2023 through 2025.

## Dashboard Features

### Interactive Filters

- Year
- Region
- Category
- Channel
- Customer Segment
- Reset filters button

### Key Performance Indicators (KPIs)

- Total Revenue
- Total Profit
- Profit Margin
- Total Orders
- Return Rate

### Data Visualizations

- Weekly revenue line chart with shaded promotion and outage periods
- Quarterly revenue stacked column chart by product category
- Horizontal profit margin bar chart by subcategory
- Customer income versus lifetime spending scatterplot
- United States choropleth map showing revenue per 1,000 residents

### Interactive Master Table

- Search transaction records
- Sort transaction records
- Select which columns to display
- View the number of matching transactions
- Download filtered data as a CSV file

## Technologies Used

- Python
- Streamlit
- Pandas
- Plotly Express
- Openpyxl
- Visual Studio Code

## Installation and Setup

Python 3.11 or newer is required.

Create a virtual environment:

```powershell
python -m venv .venv
```

Install the required Python packages:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Run the dashboard:

```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Open the following address in a web browser:

http://localhost:8501

To stop the dashboard, press Ctrl + C in the terminal.


## Dashboard Design

The dashboard uses Gestalt principles such as proximity, similarity, 
alignment, and grouping to organize information. Related charts are 
placed together, while the KPI cards are displayed at the top so 
users can quickly understand overall business performance.

The Okabe-Ito color palette was selected to improve accessibility 
for users with color vision deficiencies. Consistent colors, clear 
titles, axis labels, and percentage formatting help reduce cognitive 
load and improve readability.

## Known Limitations

- The dataset is synthetic and does not represent an actual retailer.
- The dataset only covers the years 2023 through 2025.
- The customer scatterplot responds only to Region and Customer 
  Segment because the Customers worksheet does not contain Year, 
  Category, or Channel information.
- State population values are based on approximate 2023 populations.
- The dashboard currently runs locally rather than being hosted online.
- The logarithmic scatterplot excludes non-positive income or 
  spending values.

## Future Improvements

- Add additional filters for states and product subcategories.
- Add year-over-year performance comparisons.
- Connect the dashboard to a live database.
- Add additional customer and sales performance metrics.
- Deploy the dashboard using Streamlit Community Cloud.

## References

- ITS 46600 Interactive Data Dashboard Project Instructions
- ITS 46600 Dashboard Starter Kit
- Streamlit Documentation: https://docs.streamlit.io/
- Pandas Documentation: https://pandas.pydata.org/docs/
- Plotly Documentation: https://plotly.com/python/
