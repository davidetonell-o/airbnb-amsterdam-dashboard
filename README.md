Airbnb Market Analysis – Amsterdam 🏙️

An interactive Streamlit dashboard designed to explore Airbnb listings in Amsterdam.
The app provides insights into prices, neighbourhood trends, availability patterns, and listing popularity.

🚀 Overview

This dashboard allows users to:

Filter listings by neighbourhood, room type, price range, and number of reviews

Explore market differences across Amsterdam districts

Analyze price distributions and demand indicators

Identify patterns between availability, pricing, and review counts

Extract actionable insights for pricing strategy and short-term rental analysis

Built entirely with Python, Streamlit, Pandas, and Matplotlib.

🧭 Features
🔍 Filters

Neighbourhood (exact selection, including “All neighbourhoods”)

Room type (Entire home, Private room, Shared room)

Price range (€)

Number of reviews

📊 Visualizations

Average Price by Neighbourhood
Bar chart showing the most and least expensive districts.

Price Distribution
Histogram with outlier removal (top 1%).

Price vs Number of Reviews
Scatter plot showing how demand relates to pricing.

Availability vs Price
Scatter plot showing the relationship between price and yearly availability.

🧮 KPIs

Displayed at the top of the dashboard:

Average Price (€)

Median Price (€)

Total Listings

Average Reviews per Month

📂 Project Structure
'''
.
├── app.py
├── archive/
│   └── listings.csv
├── requirements.txt
└── README.md
'''
📦 Installation & Run
1. Install requirements
pip install -r requirements.txt

2. Run the dashboard
streamlit run app.py

📊 Dataset

This dashboard uses the Airbnb Amsterdam dataset:

Source: Kaggle

File: listings.csv

Fields include: price, neighbourhood, room_type, number_of_reviews, availability_365, reviews_per_month, and more.

🧠 Key Insights

Central neighbourhoods consistently show higher prices than outer districts.

Entire apartments command a significantly higher price compared to private rooms.

Lower-priced listings tend to receive more reviews, indicating stronger demand.

Expensive listings usually have lower availability, suggesting fewer booking days per year.

Price variation is much wider for entire apartments, while private rooms follow a more stable range.

🛠 Tech Stack

Python

Streamlit

Pandas

NumPy

Matplotlib

📩 Author


Davide Tonello
