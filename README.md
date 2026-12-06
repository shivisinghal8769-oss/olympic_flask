# Global Olympic Sports Performance Analysis

A Flask web app that embeds the Tableau Public dashboards and story for the
project **Global Olympic Sports Performance Analysis** (Data Analytics with Tableau).

## What is inside
- 4 CSV data files connected in Tableau (athletes, medal_results, games_summary, alltime_country_rankings)
- 8 visualizations, 2 dashboards and 1 story
- 5 filters (Year, Sport Category, Country, Region, Host Country)
- 1 calculated field (Gold Percentage)
- Flask website with Home, Dashboard 1, Dashboard 2, Story and About pages

## Run it
```
pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:5000

## Project structure
```
olympic_flask/
  app.py            Flask routes and Tableau embed links
  requirements.txt
  templates/        base, index, view, about
  static/style.css
```

## Tableau Public workbook
https://public.tableau.com/app/profile/shivani.singhal4184/viz/olympicfinal/GlobalsportsperformanceDashboard

Author: Shivani Singhal
