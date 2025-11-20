# Import libraries
import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Set page configuration
st.set_page_config(page_title="Airbnb Dashboard", layout="wide")

# Title and subtitle
st.title("Airbnb Market Analysis – Amsterdam")
st.write(
    "Interactive dashboard to explore prices, availability, and listing characteristics "
    "of Airbnb stays in Amsterdam."
)

# Load data
@st.cache_data
def load_data():
    return pd.read_csv("archive/listings.csv")

df = load_data()

# Basic cleaning
df.drop(columns=["neighbourhood_group"], inplace=True)

# Preview data
st.write(df.head(40))

# -----------------------------
# Sidebar – Filters
# -----------------------------
st.sidebar.header("Filters")

# Neighbourhood filter
neighbourhoods = ["All neighbourhoods"] + sorted(
    df["neighbourhood"].fillna("Unknown").unique().tolist()
)
neighbourhood = st.sidebar.selectbox("Neighbourhood", neighbourhoods, index=0)

# Room type filter (no "All types")
room_types = sorted(df["room_type"].dropna().unique().tolist())
selected_room_types = st.sidebar.multiselect(
    "Room type",
    room_types,
    default=room_types,  # all selected by default
)

# Price range
pmin, pmax = int(df["price"].min()), int(df["price"].max())
price_range = st.sidebar.slider("Price range (€)", pmin, pmax, (pmin, pmax))

# Number of reviews range
rmin, rmax = int(df["number_of_reviews"].min()), int(df["number_of_reviews"].max())
reviews = st.sidebar.slider("Number of reviews", rmin, rmax, (rmin, rmax))

# -----------------------------
# Build filtered dataset
# -----------------------------
filtered = df.copy()

# Neighbourhood filter (exact match)
if neighbourhood != "All neighbourhoods":
    filtered = filtered[filtered["neighbourhood"] == neighbourhood]

# Room type filter (based on explicit selection)
if selected_room_types:
    filtered = filtered[filtered["room_type"].isin(selected_room_types)]
else:
    # If the user deselects everything → empty DataFrame
    filtered = filtered.iloc[0:0]

# Price range filter
filtered = filtered[filtered["price"].between(price_range[0], price_range[1])]

# Reviews filter
filtered = filtered[filtered["number_of_reviews"].between(reviews[0], reviews[1])]

# -----------------------------
# KPIs
# -----------------------------
if filtered.empty:
    st.warning("No listings were found with the selected filters.")

    avg_price = "N/A"
    median_price = "N/A"
    avg_rev_month = "N/A"
    total_listings = 0
else:
    # Average price
    avg_price_raw = filtered["price"].dropna().mean()
    if pd.isna(avg_price_raw):
        avg_price = "N/A"
    else:
        avg_price = f"€{avg_price_raw:,.2f}"

    # Median price
    median_price_raw = filtered["price"].dropna().median()
    if pd.isna(median_price_raw):
        median_price = "N/A"
    else:
        median_price = f"€{median_price_raw:,.2f}"

    # Average reviews per month
    avg_rev_month_raw = filtered["reviews_per_month"].dropna().mean()
    if pd.isna(avg_rev_month_raw):
        avg_rev_month = "N/A"
    else:
        avg_rev_month = f"{avg_rev_month_raw:.2f}"

    # Total listings
    total_listings = filtered.shape[0]

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(label="Average Price", value=avg_price)

with col2:
    st.metric(label="Median Price", value=median_price)

with col3:
    st.metric(label="Total Listings", value=f"{int(total_listings):,}")

with col4:
    st.metric(label="Average Reviews / Month", value=avg_rev_month)

# -----------------------------
# 1. Average price per neighbourhood
# -----------------------------
st.subheader("Average Price by Neighbourhood")

if filtered.empty:
    st.info("No data available to generate this chart with the selected filters.")
else:
    # Calculate average price per neighbourhood
    avg_price_neigh = (
        filtered.groupby("neighbourhood")["price"]
        .mean()
        .dropna()
        .sort_values(ascending=False)  # most expensive → least
    )

    # Display bar chart
    st.bar_chart(avg_price_neigh)

    # Insight text
    st.caption(
        "💡 *Central neighbourhoods show the highest average prices, significantly above the city median.*"
    )

# -----------------------------
# 2. Price distribution histogram
# -----------------------------
st.subheader("Price Distribution")

if filtered.empty:
    st.info("No data available to generate the histogram with the selected filters.")
else:
    # Remove extreme outliers (top 1%)
    price_series = filtered["price"].dropna()
    upper_limit = price_series.quantile(0.99)
    cleaned_prices = price_series[price_series <= upper_limit]

    # Create histogram using matplotlib
    fig, ax = plt.subplots(figsize=(10, 4))
    ax.hist(cleaned_prices, bins=30)
    ax.set_title("Distribution of Prices (Outliers Removed)")
    ax.set_xlabel("Price (€)")
    ax.set_ylabel("Count")

    st.pyplot(fig)

    # Insight
    st.caption(
        "💡 *The majority of listings fall between €60 and €160, with a small number of high-end outliers.*"
    )

# -----------------------------
# 3. Price vs number of reviews (scatter plot)
# -----------------------------
st.subheader("Price vs Number of Reviews")

if filtered.empty:
    st.info("No data available to generate the scatter plot with the selected filters.")
else:
    # Select relevant columns and drop NaNs
    scatter_df = filtered[["number_of_reviews", "price"]].dropna()

    # If there are no valid points
    if scatter_df.empty:
        st.info("Not enough valid data to display this visualization.")
    else:
        # Remove extreme outliers (top 1% of price and reviews)
        price_limit = scatter_df["price"].quantile(0.99)
        review_limit = scatter_df["number_of_reviews"].quantile(0.99)

        scatter_df = scatter_df[
            (scatter_df["price"] <= price_limit)
            & (scatter_df["number_of_reviews"] <= review_limit)
        ]

        # Create scatter plot
        fig, ax = plt.subplots(figsize=(10, 4))
        ax.scatter(
            scatter_df["number_of_reviews"],
            scatter_df["price"],
            alpha=0.4,
        )

        ax.set_title("Price vs Number of Reviews (Outliers Removed)")
        ax.set_xlabel("Number of Reviews")
        ax.set_ylabel("Price (€)")

        st.pyplot(fig)

        # Insight text
        st.caption(
            "💡 *Cheaper listings tend to receive more reviews, suggesting higher demand for budget stays.*"
        )

# -----------------------------
# 4. Availability vs price (scatter plot)
# -----------------------------
st.subheader("Availability vs Price")

if filtered.empty:
    st.info("No data available to generate the scatter plot with the selected filters.")
else:
    # Select relevant columns and drop NaNs
    avail_df = filtered[["availability_365", "price"]].dropna()

    if avail_df.empty:
        st.info("Not enough valid data to display this visualization.")
    else:
        # Remove extreme outliers (top 1% for both axes)
        price_limit = avail_df["price"].quantile(0.99)
        avail_limit = avail_df["availability_365"].quantile(0.99)

        avail_df = avail_df[
            (avail_df["price"] <= price_limit)
            & (avail_df["availability_365"] <= avail_limit)
        ]

        if avail_df.empty:
            st.info("Not enough non-outlier data to display this visualization.")
        else:
            # Create scatter plot
            fig, ax = plt.subplots(figsize=(10, 4))
            ax.scatter(
                avail_df["availability_365"],
                avail_df["price"],
                alpha=0.4,
            )

            ax.set_title("Availability vs Price (Outliers Removed)")
            ax.set_xlabel("Availability (days per year)")
            ax.set_ylabel("Price (€)")

            st.pyplot(fig)

            # Insight text
            st.caption(
                "💡 *Listings with very high availability are usually cheaper, while high-priced listings "
                "tend to be booked less frequently.*"
            )
# -----------------------------
# Key findings
# -----------------------------
st.subheader("Key Findings")

st.markdown(
    """
- **Neighbourhoods closer to the city centre generally have higher average prices** compared to outer districts.  
- **Entire apartments tend to be significantly more expensive** than private rooms or shared rooms.  
- **Private rooms usually show a narrower and more predictable price range**, while entire apartments span a wider range.  
- **Listings with lower prices often receive more reviews**, indicating stronger demand for affordable stays.  
- **High-priced listings tend to have lower availability** (fewer days open per year), while budget listings are typically available for longer periods.  
"""
)
