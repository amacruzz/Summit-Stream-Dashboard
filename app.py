"""
Summit & Stream Outfitters - STARTER dashboard (course project).

Name: Amanda Cruz
Course: ITS 46600

Run: streamlit run app.py

Dashboard includes:
- Five interactive sidebar slicers
- Five KPI cards
- Weekly revenue line chart
- Quarterly stacked column chart
- Profit margin bar chart
- Customer scatterplot
- United States choropleth map
- Interactive master table with search and CSV download

"""

from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


# ------------------------------------------------------------------
# PAGE CONFIGURATION
# ------------------------------------------------------------------

st.set_page_config(
    page_title="Summit & Stream Dashboard",
    layout="wide"
)

st.title("Summit & Stream Outfitters - Sales Dashboard")

st.caption(
    "Use the filters on the left to explore sales performance. "
    "Customer Segment affects the customer scatterplot only."
)


# ------------------------------------------------------------------
# 1. DATA
# ------------------------------------------------------------------

DATA_FILE = (
    Path(__file__).parent
    / "data"
    / "DataViz_Midterm_Synthetic_Dataset.xlsx"
)


# Cache the workbook so it is not loaded on every interaction
@st.cache_data
def load_data():

    sheets = pd.read_excel(
        DATA_FILE,
        sheet_name=[
            "Transactions",
            "Customers",
            "State_Data",
            "Events"
        ],
        dtype={"FIPS": str}
    )

    return (
        sheets["Transactions"],
        sheets["Customers"],
        sheets["State_Data"],
        sheets["Events"]
    )


tx, customers, states, events = load_data()

# Make sure transaction dates are stored as datetime values
tx["Date"] = pd.to_datetime(tx["Date"])


# ------------------------------------------------------------------
# 2. SLICERS (SIDEBAR)
# ------------------------------------------------------------------

st.sidebar.header("Filters")


# Create a multiselect with all options selected by default
def slicer(label, series, key):

    options = sorted(series.dropna().unique().tolist())

    return st.sidebar.multiselect(
        label,
        options,
        default=options,
        key=key
    )


years = slicer(
    "Year",
    tx["Year"],
    "f_year"
)

regions = slicer(
    "Region",
    tx["Region"],
    "f_region"
)

categories = slicer(
    "Category",
    tx["Category"],
    "f_category"
)

channels = slicer(
    "Channel",
    tx["Channel"],
    "f_channel"
)

segments = slicer(
    "Customer Segment",
    customers["Segment"],
    "f_segment"
)


# Reset all five filters
def reset_filters():

    for key in (
        "f_year",
        "f_region",
        "f_category",
        "f_channel",
        "f_segment"
    ):
        st.session_state.pop(key, None)


st.sidebar.button(
    "Reset filters",
    on_click=reset_filters
)

st.sidebar.divider()

st.sidebar.caption(
    "Sales charts and KPIs respond to Year, Region, "
    "Category, and Channel. The customer scatterplot "
    "responds to Region and Customer Segment only."
)


# ------------------------------------------------------------------
# 3. FILTER DATA
# ------------------------------------------------------------------

# Filter transactions using the four sales slicers
mask = (
    tx["Year"].isin(years)
    & tx["Region"].isin(regions)
    & tx["Category"].isin(categories)
    & tx["Channel"].isin(channels)
)

df = tx[mask].copy()


# Filter customer data separately
cust = customers[
    customers["Region"].isin(regions)
    & customers["Segment"].isin(segments)
].copy()


# ------------------------------------------------------------------
# 4. KPI CARDS
# ------------------------------------------------------------------

revenue = df["Revenue"].sum()

profit = df["Profit"].sum()

margin = profit / revenue if revenue != 0 else 0

orders = len(df)

return_rate = (
    (df["Returned"] == "Yes").mean()
    if orders > 0 else 0
)


# Display the five KPI cards
k1, k2, k3, k4, k5 = st.columns(5)

k1.metric(
    "Revenue",
    f"${revenue:,.0f}"
)

k2.metric(
    "Profit",
    f"${profit:,.0f}"
)

k3.metric(
    "Profit margin",
    f"{margin:.1%}" if revenue != 0 else "N/A"
)

k4.metric(
    "Orders",
    f"{orders:,}"
)

k5.metric(
    "Return rate",
    f"{return_rate:.1%}" if orders > 0 else "N/A"
)

st.divider()


# ------------------------------------------------------------------
# 5. CHARTS
# ------------------------------------------------------------------

# Colour-blind-safe palette (Okabe-Ito)
PALETTE = [
    "#0072B2",
    "#E69F00",
    "#009E73",
    "#CC79A7",
    "#56B4E9",
    "#D55E00"
]


# Shared chart styling
def style(fig, title):

    fig.update_layout(
        title=dict(
            text=title,
            x=0,
            font=dict(size=16)
        ),
        template="simple_white",
        font=dict(size=13),
        margin=dict(
            l=10,
            r=10,
            t=70,
            b=20
        ),
        legend=dict(
            orientation="h",
            y=1.02,
            title_text=""
        ),
        height=450
    )

    return fig


# Keep category colours consistent when filters change
category_order = [
    "Apparel",
    "Footwear",
    "Equipment",
    "Accessories",
    "Nutrition"
]

category_colors = dict(
    zip(category_order, PALETTE)
)

segment_order = sorted(
    customers["Segment"].dropna().unique().tolist()
)

segment_colors = {
    segment: PALETTE[i % len(PALETTE)]
    for i, segment in enumerate(segment_order)
}


# Build sales charts only when transactions are available
if not df.empty:

    # ==============================================================
    # CHART 1: WEEKLY REVENUE LINE CHART
    # Project instructions: Snippet S5
    # ==============================================================

    weekly = (
        df.set_index("Date")["Revenue"]
        .resample("W")
        .sum()
        .reset_index()
    )

    # Exclude weeks outside the selected years
    weekly = weekly[
        weekly["Date"].dt.year.isin(years)
    ]

    fig_trend = px.line(
        weekly,
        x="Date",
        y="Revenue",
        color_discrete_sequence=[PALETTE[0]]
    )

    fig_trend.update_yaxes(
        title="Weekly revenue ($)",
        tickformat="$,.0f"
    )

    fig_trend.update_xaxes(
        title="Date"
    )

    # Shade promotion and disruption periods
    ev = events.copy()

    ev["Start"] = pd.to_datetime(ev["Start"])
    ev["End"] = pd.to_datetime(ev["End"])

    ev = ev[
        ev["Start"].dt.year.isin(years)
    ]

    for _, e in ev.iterrows():

        fig_trend.add_vrect(
            x0=e["Start"],
            x1=e["End"] + pd.Timedelta(days=1),
            fillcolor="#999999",
            opacity=0.15,
            line_width=0
        )

    style(
        fig_trend,
        "Weekly revenue (shaded = promotions / outage)"
    )


    # ==============================================================
    # CHART 2: QUARTERLY STACKED COLUMN CHART
    # Project instructions: Snippet S6
    # ==============================================================

    quarterly = df.assign(
        YearQuarter=(
            df["Year"].astype(str)
            + "-"
            + df["Quarter"].astype(str)
        )
    )

    mix = quarterly.groupby(
        ["YearQuarter", "Category"],
        as_index=False
    )["Revenue"].sum()

    fig_mix = px.bar(
        mix,
        x="YearQuarter",
        y="Revenue",
        color="Category",
        barmode="stack",
        category_orders={
            "Category": category_order,
            "YearQuarter": sorted(
                mix["YearQuarter"].unique().tolist()
            )
        },
        color_discrete_map=category_colors
    )

    fig_mix.update_yaxes(
        title="Revenue ($)",
        tickformat="$,.0f"
    )

    fig_mix.update_xaxes(
        title="Quarter"
    )

    style(
        fig_mix,
        "Quarterly revenue by category"
    )


    # ==============================================================
    # CHART 3: PROFIT MARGIN BAR CHART
    # Project instructions: Snippet S7
    # ==============================================================

    sub = df.groupby("Subcategory").agg(
        Revenue=("Revenue", "sum"),
        Profit=("Profit", "sum")
    )

    # Remove groups where profit margin is undefined
    sub = sub[sub["Revenue"] != 0].copy()

    # Calculate profit margin for each subcategory
    sub["Margin"] = (
        sub["Profit"] / sub["Revenue"]
    )

    # Sort subcategories by profit margin
    sub = sub.sort_values(
        "Margin"
    ).reset_index()

    # Calculate the overall profit margin
    overall = (
        df["Profit"].sum() / df["Revenue"].sum()
        if df["Revenue"].sum() != 0 else 0
    )

    fig_bar = px.bar(
        sub,
        x="Margin",
        y="Subcategory",
        orientation="h",
        color_discrete_sequence=[PALETTE[0]],
        text=sub["Margin"].map("{:.1%}".format)
    )

    # Display the overall profit margin as a dashed line
    if revenue != 0:

        fig_bar.add_vline(
            x=overall,
            line_dash="dash",
            line_color="#444444"
        )

    fig_bar.update_xaxes(
        title="Profit margin",
        tickformat=".0%",
        rangemode="tozero"
    )

    fig_bar.update_yaxes(
        title="Subcategory",
        categoryorder="array",
        categoryarray=sub["Subcategory"].tolist()
    )

    fig_bar.update_traces(
        textposition="auto"
    )

    style(
        fig_bar,
        "Profit margin by subcategory (dashed = overall)"
    )


    # ==============================================================
    # CHART 4: CHOROPLETH MAP
    # Project instructions: Snippet S9
    # ==============================================================

    # Aggregate revenue from filtered transactions by state
    by_state = (
        df.groupby(
            "State",
            as_index=False
        )["Revenue"].sum()

        .rename(
            columns={"State": "Abbrev"}
        )

        .merge(
            states[
                [
                    "Abbrev",
                    "State",
                    "Population_2023_M"
                ]
            ],
            on="Abbrev"
        )
    )

    # Exclude missing or invalid population values
    by_state = by_state[
        by_state["Population_2023_M"] > 0
    ].copy()

    # Convert population from millions to thousands
    pop_k = by_state["Population_2023_M"] * 1000

    # Calculate revenue per 1,000 residents
    by_state["Revenue per 1,000 residents"] = (
        by_state["Revenue"] / pop_k
    )

    fig_map = px.choropleth(
        by_state,
        locations="Abbrev",
        locationmode="USA-states",
        scope="usa",
        color="Revenue per 1,000 residents",
        hover_name="State",
        color_continuous_scale="Blues",
        hover_data={
            "Abbrev": False,
            "Revenue": ":$,.2f",
            "Revenue per 1,000 residents": ":$,.2f"
        }
    )

    style(
        fig_map,
        "Revenue per 1,000 residents by state"
    )

    fig_map.update_layout(
        margin=dict(
            l=0,
            r=0,
            t=70,
            b=0
        )
    )

    fig_map.update_coloraxes(
        colorbar_tickprefix="$",
        colorbar_tickformat=",.0f",
        colorbar_title="Revenue<br>per 1,000"
    )


# ==============================================================
# CHART 5: CUSTOMER SCATTERPLOT
# Project instructions: Snippet S8
# ==============================================================

# Logarithmic axes require positive values
cust_plot = cust[
    (cust["Annual_Income_K"] > 0)
    & (cust["Total_Spend"] > 0)
].copy()

if not cust_plot.empty:

    fig_scatter = px.scatter(
        cust_plot,
        x="Annual_Income_K",
        y="Total_Spend",
        color="Segment",
        opacity=0.45,
        log_x=True,
        log_y=True,
        color_discrete_map=segment_colors,
        category_orders={
            "Segment": segment_order
        },
        hover_data=[
            "CustomerID",
            "Orders"
        ]
    )

    fig_scatter.update_xaxes(
        title="Annual income ($ thousands, log scale)"
    )

    fig_scatter.update_yaxes(
        title="Total spend ($, log scale)"
    )

    style(
        fig_scatter,
        "Income vs. lifetime spend by segment"
    )


# ------------------------------------------------------------------
# 6. LAYOUT
# Project instructions: Snippet S11
# ------------------------------------------------------------------

tab_overview, tab_customers, tab_data = st.tabs(
    [
        "Overview",
        "Customers",
        "Data table"
    ]
)


# ==============================================================
# OVERVIEW TAB
# ==============================================================

with tab_overview:

    if df.empty:

        st.warning(
            "No transactions match the selected filters. "
            "Please widen your selection."
        )

    else:

        st.subheader("Sales Performance Overview")

        # First row of charts
        left, right = st.columns(2)

        with left:

            st.plotly_chart(fig_trend)

            st.caption(
                "Shaded areas represent promotions and disruptions. "
                "Event windows respond to the Year filter only."
            )

        with right:

            st.plotly_chart(fig_mix)

        # Second row of charts
        left2, right2 = st.columns(2)

        with left2:

            st.plotly_chart(fig_bar)

            st.caption(
                "The dashed line represents the overall profit "
                "margin for the selected transactions."
            )

        with right2:

            if by_state.empty:

                st.warning(
                    "No matching state population data is available."
                )

            else:

                st.plotly_chart(fig_map)

                st.caption(
                    "Revenue is normalized by population to allow "
                    "comparisons between states."
                )


# ==============================================================
# CUSTOMERS TAB
# ==============================================================

with tab_customers:

    st.subheader("Customer Analysis")

    if cust.empty:

        st.warning(
            "No customers match the selected filters."
        )

    elif cust_plot.empty:

        st.warning(
            "No customers have positive income and spending "
            "values for the logarithmic chart."
        )

    else:

        st.plotly_chart(fig_scatter)

        st.write(
            f"{len(cust_plot):,} customers displayed."
        )

        if len(cust_plot) < len(cust):

            st.caption(
                f"{len(cust) - len(cust_plot):,} customers "
                "were excluded because logarithmic axes "
                "require positive values."
            )

    st.caption(
        "Note: This chart responds to Region and Customer Segment "
        "only. Year, Category, and Channel do not affect this chart."
    )


# ==============================================================
# DATA TABLE TAB
# Project instructions: Snippet S10
# ==============================================================

with tab_data:

    st.subheader("Transaction Master Table")

    # Search box
    search = st.text_input(
        "Search transactions",
        placeholder="Enter a state, category, product, or other value"
    )

    # Start with the filtered transaction data
    table_data = df.copy()

    # Search across all transaction columns
    if search.strip():

        search_mask = (
            table_data.astype(str)
            .apply(
                lambda column: column.str.contains(
                    search.strip(),
                    case=False,
                    regex=False,
                    na=False
                )
            )
            .any(axis=1)
        )

        table_data = table_data[search_mask]

    # Allow users to select which columns to display
    all_cols = list(df.columns)

    shown = st.multiselect(
        "Columns to show",
        all_cols,
        default=all_cols,
        key="f_cols"
    )

    # Display the matching row count
    st.write(
        f"{len(table_data):,} rows match the current filters and search."
    )

    if table_data.empty:

        st.warning(
            "No transactions match your filters or search."
        )

    elif not shown:

        st.warning(
            "Please select at least one column to display."
        )

    else:

        # Sort transactions by date, newest first
        table = (
            table_data
            .sort_values("Date", ascending=False)[shown]
        )

        # Display interactive and sortable table
        st.dataframe(
            table,
            hide_index=True,
            height=450
        )

        # Export the displayed rows and columns
        st.download_button(
            "Download filtered data (CSV)",
            data=table.to_csv(
                index=False
            ).encode("utf-8"),
            file_name="filtered_transactions.csv",
            mime="text/csv"
        )


# ------------------------------------------------------------------
# 7. FOOTER
# ------------------------------------------------------------------

st.divider()

st.caption(
    "Summit & Stream Outfitters | Interactive Data Dashboard | "
    "Amanda Cruz | ITS 46600"
)
