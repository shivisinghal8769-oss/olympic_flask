"""
Global Olympic Sports Performance Analysis
Flask web app that embeds the Tableau Public dashboards and story.

Run:
    pip install flask
    python app.py
Then open http://127.0.0.1:5000 in the browser.
"""

from flask import Flask, render_template, abort

app = Flask(__name__)

# ---------------------------------------------------------------------------
# Tableau Public settings
# Workbook name on Tableau Public : olympicfinal
# Sheet (view) names are the tab names with the spaces removed.
# If any view does not load, open it on Tableau Public, click Share ->
# "Copy Link", and paste the part after "/viz/" into the 'view' value below.
# ---------------------------------------------------------------------------
TABLEAU_BASE = "https://public.tableau.com/views"
EMBED_OPTIONS = ":embed=y&:showVizHome=no&:display_count=n&:showAppBanner=false&:toolbar=yes"

VIEWS = {
    "dashboard1": {
        "title": "Global Sports Performance Dashboard",
        "subtitle": "World map, medal trend, average medals per athlete by sport and the top 10 countries.",
        "view": "olympicfinal/GlobalsportsperformanceDashboard",
        "filters": ["Year", "Sport Category", "Country"],
    },
    "dashboard2": {
        "title": "Regional Efficiency Dashboard",
        "subtitle": "Sports investment vs medals, efficiency by region, host nations and medals by region.",
        "view": "olympicfinal/RegionalefficiencyDashboard",
        "filters": ["Region", "Host Country"],
    },
    "story": {
        "title": "Olympic Story",
        "subtitle": "A four-point story: global overview, yearly trend, regional efficiency and the top countries.",
        "view": "olympicfinal/Story1",
        "filters": [],
    },
}

DATASETS = [
    {"name": "athletes.csv", "rows": "8,000", "cols": "26", "about": "Every athlete: sport, gender, age, medals"},
    {"name": "medal_results.csv", "rows": "910", "cols": "19", "about": "Medals per country per Games, investment, efficiency"},
    {"name": "games_summary.csv", "rows": "18", "cols": "10", "about": "Host city, host country and totals for each Games"},
    {"name": "alltime_country_rankings.csv", "rows": "60", "cols": "13", "about": "All-time medals, region and rank for each country"},
]


def embed_url(view: str) -> str:
    return f"{TABLEAU_BASE}/{view}?{EMBED_OPTIONS}"


@app.context_processor
def inject_globals():
    return {"nav": VIEWS, "embed_url": embed_url}


@app.route("/")
def home():
    return render_template("index.html", datasets=DATASETS)


@app.route("/view/<key>")
def view(key):
    page = VIEWS.get(key)
    if page is None:
        abort(404)
    return render_template("view.html", key=key, page=page)


@app.route("/about")
def about():
    return render_template("about.html", datasets=DATASETS)


if __name__ == "__main__":
    app.run(debug=True)
