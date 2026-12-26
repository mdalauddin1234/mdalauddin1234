"""Everything personal lives here. Edit this file, re-run `python scripts/render_all.py`."""

USERNAME = "mdalauddin1234"
NAME = "MD Alauddin"
PROMPT_USER = "MD Alauddin"
PROMPT_HOST = "github"

# Cycled by the typing animation in header.svg
ROLES = [
  "Senior Data Analyst | SQL, Python, Power BI & Tableau",
  "Turning Complex Data into Strategic Business Insights",
  "Advanced Analytics | Business Intelligence | Data Visualization",
  "Driving Data-Driven Decisions Through Predictive Analytics & Automation"
]

TAGLINE = "Raipur, IN  ·  Transforming Complex Data into Actionable Insights with SQL, Python, Power BI & Advanced Analytics"

# neofetch-style rows on info-card.svg. "{...}" placeholders are filled from live data.
INFO_ROWS = [
    ("Role", "Data Analyst"),
    ("Uptime", "{uptime} on GitHub"),
    ("Location", "India"),
    ("Focus", "Data Analytics · Business Intelligence · Data Visualization"),
    ("Analytics", "SQL · Python · Advanced Excel"),
    ("Visualization", "Power BI · Tableau"),
    ("Database", "MySQL · PostgreSQL"),
    ("Python", "Pandas · NumPy · Matplotlib"),
    ("Tools", "Git · GitHub · Jupyter Notebook · VS Code"),
    ("Expertise", "EDA · ETL · Data Modeling · DAX · Power Query"),
    ("Langs", "{top_langs}"),
    ("Repos", "{public_repos} public  ·  {stars} stars"),
    ("Activity", "{total} contributions this year"),
    ("Streak", "{current_streak}d current  ·  {longest_streak}d best"),
]


# globe.svg: home pin + arcs to the cloud regions you ship to (lat, lon)
HOME = ("Raipur, C.G", 21.25, 81.63)
REGIONS = [
    ("ap-south-1", 19.08, 72.88),
    ("ap-southeast-1", 1.35, 103.82),
    ("eu-central-1", 50.11, 8.68),
    ("us-east-1", 38.95, -77.45),
    ("asia-northeast1", 35.68, 139.69),
]

# tech-sphere.svg: category -> labels (each category gets its own colour)

TECH = {
    "languages": [
        "Python", "SQL", "DAX", "R",
    ],
    "data_analysis": [
        "Pandas", "NumPy", "Matplotlib", "Seaborn",
        "Exploratory Data Analysis (EDA)",
        "Statistical Analysis", "Data Cleaning",
    ],
    "visualization": [
        "Power BI", "Tableau", "Microsoft Excel",
        "Advanced Excel", "Power Query",
    ],
    "databases": [
        "MySQL", "PostgreSQL", "SQL Server",
        "Oracle",
    ],
    "data_engineering": [
        "ETL", "Data Transformation", "Data Modeling",
        "Data Warehousing", "Data Validation",
    ],
    "business_intelligence": [
        "KPI Reporting", "Dashboard Development",
        "Business Intelligence", "Business Analytics",
        "Data-Driven Decision Making",
    ],
    "machine_learning": [
        "Predictive Analytics", "Regression",
        "Forecasting", "Scikit-learn",
    ],
    "tools": [
        "Jupyter Notebook", "Google Colab",
        "Git", "GitHub", "VS Code",
    ],
}

