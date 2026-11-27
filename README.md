# The Late Delivery Mystery

An end-to-end data analysis project that finds out why food deliveries are late, and what a delivery app can do about it.

## The problem
A food delivery app in Noida and Greater Noida sees rising late-delivery complaints. The goal: find out why orders are late and recommend what to fix.

## Dataset
Practice dataset of 1,525 orders (1,500 after removing duplicates), 13 columns: order date and time, restaurant type, area, distance, weather, rider rating, prep time, promised time, delivery time, order value and customer rating. It is not real company data. It was built to behave like a real delivery app.

An order is **late** if it arrives more than 5 minutes after the promised time.

## Tools used
Excel, Power Query, PostgreSQL, Python (NumPy, Pandas, Matplotlib, Seaborn), Power BI, Git and GitHub, PyCharm.

## Project structure
- data/raw: original file, never edited
- data/clean: cleaned file
- excel: Excel and Power Query work
- sql: SQL queries
- python: analysis, charts and business analysis scripts
- charts: saved charts
- dashboards: Power BI dashboard

## Data cleaning
- Removed 25 duplicate rows
- Standardised spelling in weather, area and restaurant type
- Marked missing weather and restaurant type as Unknown
- Left missing numbers blank, instead of guessing
- Removed 13 rows with impossible delivery times (zero, negative, or 8 to 12 hours)
- Blanked out impossible distance, rating and order value values
- Final dataset: 1,487 orders, 17 columns

## Key findings
- About 1 in 3 orders (34.8%) is late
- Rush hours (1 to 2 PM and 8 to 10 PM) are 53% of orders but 90% of late orders: 59% late vs 7% outside rush hours
- Rain: 56% late, Fog: 42%, Clear: 26%. Rain plus rush hour: 85% late
- Gaur City and Sector 62 are about 49% late, versus 24 to 30% elsewhere
- Distance does not explain lateness (correlation of -0.04), and neither does food type
- The app's promised time stays about 36 minutes in rush hours, but delivery takes about 43

## Recommendations
1. Make the promised time depend on the hour. Adding about 7 minutes in rush hours would cut late orders from 517 to 142 in this data (needs testing)
2. Add extra time when it rains
3. Check rider supply in Gaur City and Sector 62 at lunch and dinner
4. Support low-rated riders
5. Track late %, average delay and rush-hour late % every week

## Charts
![Late by hour](charts/01_late_by_hour.png)
![Late by area](charts/02_late_by_area.png)
![Weather vs rush hour](charts/03_weather_vs_rush.png)
![Weather vs rush hour](charts/04_distance_vs_delay.png)
![Promised vs actual](charts/05_promised_vs_actual.png)

## Dashboard
![Power BI dashboard](dashboards/dashboard.png)

## Limitations
This is practice data. It does not show why rush hours are slow (rider supply, restaurant delays or traffic). That would need more data.

## How to run
1. Install the libraries from requirements.txt
2. Run python/01_analysis.py, then 02_charts.py, then 03_business.py
3. Open the dashboard in Power BI Desktop

## Author
YOUR NAME | LINKEDIN LINK
