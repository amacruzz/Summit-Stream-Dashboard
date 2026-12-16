Dashboard Development Log — Path B

Name: Amanda Cruz
Course: ITS 46600
Project: Summit & Stream Interactive Dashboard
Development Path: Path B — Without an LLM
Date: December 14th, 2026


# Development Log
Entry 1 - 12/14/26
    Goal: Understanding Project Requirements and Setup
    Source Used: Dashboard Instructions
    What fixed it/What I learned: Reviewing the project instructions and starter kit helped me understand the overall project and break it down into smaller and more manageable tasks. And making sure that I had Python downloaded on VS Code.

Entry 2 - 12/14/26
    Problem: Python/PowerShell Activation Problem
    Source Used: Download Python
    What fixed it/What I learned: I installed and updated my python on VS Code. This let me use the virtual environment's Python executable directly to install packages and run Streamlit.

Entry 3 - 12/16/26
    Goal: Adding the Customer Segment Slicer
    Resource: Streamlit filters and patterns
    What fixed it/What I learned: Implemented the Customer Segment slicer using the Customers worksheet rather than the Transactions worksheet. Verified that the filter and reset behavior worked properly before building the remaining charts.

Entry 4 - 12/16/26
    Goal: Creating the Profit Margin Bar Chart
    Resource: Consulted pandas aggregation documentation and data visualization references to build a horizontal profit margin bar chart from the filtered Transactions DataFrame, grouping by subcategory, sorting values, and adding a dashed overall profit margin reference line.
    What fixed it/What I learned: Learned to calculate profit margin by dividing total profit by total revenue rather than averaging individual transaction percentages.

Entry 5 - 12/16/26
    Goal: Organizing the Dashboard Layout
    Resource: Streamlit layout visualizations
    What fixed it/What I learned: Structured space for the weekly revenue chart, quarterly revenue chart, profit margin chart, and choropleth map. Learned how Streamlit columns and tabs organize multi-chart dashboard views cleanly.

Entry 6 - 12/16/26
    Goal: Completing the Remaining Charts
    Resource: Built out the chart definitions under the charts section—including a weekly revenue line chart, quarterly stacked column chart, horizontal bar chart, customer scatterplot, and choropleth map—using documentation for the plotting libraries.
    What fixed it/What I learned: Learned to match chart types to specific analytical questions and normalize choropleth map values by population rather than plotting raw revenue totals.

Entry 7 - 12/16/26
    Goal: Correcting the Dashboard Code
    Resource: Traced variable ordering and execution flow in app.py after encountering undefined chart variable errors in the layout section.
    What fixed it/What I learned: Reordered the script so chart objects are instantiated before layout rendering, added consistent color styling, search filtering, and user-friendly warnings for empty filter selections, and verified that the app ran without errors.

Entry 8 - 12/16/26
    Goal: Dashboard Testing and Validation
    Resource: Ran manual test cases across slicers, the reset button, the master table, search input, CSV export, and empty filter states, and cross-checked outputs against the source Excel workbook.
    What fixed it/What I learned: Learned that a clean UI and error free execution do not guarantee accurate numbers, and that outputs must be reconciled directly against the underlying source data.

Entry 9 - 12/16/26
    Goal: Creating the README File
    Resource: Reviewed open-source and project documentations to draft a README covering the project overview, target audience, dashboard features, setup/installation commands, tech stack, known limitations, and references.
    What fixed it/What I learned:Learned that clear documentation is essential so others can understand, install, and run the project independently.