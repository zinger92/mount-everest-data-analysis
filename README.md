# Mount Everest Expeditions: Exploratory Data Analysis


## Project Overview
This project presents an exploratory data analysis (EDA) of Mount Everest summit expeditions between 1953 and 2020.
The analysis focuses on climber demographics, expedition dynamics, oxygen usage, fatality patterns, and structural trends over time.


## Data Source
The analysis is based on a publicly available dataset obtained from Kaggle:
- Mount Everest Ascent Data (1953–2020):  
  https://www.kaggle.com/datasets/ropandey12/mount-everest-ascent-data-19532020/data

Each row in the dataset represents a single climber who successfully reached the summit.

The dataset includes the following key variables:

- Year and season of ascent
- Date and time of summit
- Climber name
- Citizenship
- Gender
- Age
- Oxygen usage (Yes/No)
- Fatal outcome (Yes/No)
- Expedition host country (Nepal / China)


## Analysis Scope
The analysis addresses the following key questions:

- How did summit activity evolve over time?
- What are the dominant seasonal and monthly climbing patterns?
- What is the age and gender distribution of summit climbers?
- How does oxygen usage relate to mortality risk?
- Which countries and continents dominate Everest participation?
- Who are the most experienced climbers in terms of multiple ascents?


## Key Findings

- Everest participation is structurally dominated by male climbers aged 25-45.
- Summit activity increased significantly after the mid-1990s and peaked in 2019.
- Climbing is highly seasonal, with May accounting for the vast majority of ascents.
- Nepal is the dominant route and has a lower relative fatality rate than the Chinese side.
- Oxygen-supported climbing is the standard approach and is strongly associated with lower mortality.
- Multiple ascents are heavily concentrated among Nepalese high-altitude guides.


## Data Limitations

- Covers only successful summit ascents (1953-2020).
- Excludes post-2020 data (2021-2025).
- Does not include expedition costs.
- Omits failed summit attempts and most pre-summit fatalities.
- Minor data inconsistencies required cleaning.


## Tools

- Pandas
- NumPy
- Matplotlib
- Seaborn
- Datetime
- SQLite / SQL
- SQLAlchemy
- Streamlit


## Repository Structure

- `project_4.ipynb` - main exploratory data analysis notebook
- `plots/` - directory with exported .png visualizations from data analysis
- `data/` - raw and processed datasets used in the project
- `ME_database_cleaned.csv` - cleaned dataset used for analysis and dashboard
- `README.md` - project documentation
- `requirements.txt` - Python dependencies
- `style.css` - custom Streamlit dashboard styling
- `mountain_database.db` - SQLite database version of cleaned dataset
- `everest_dashboard.py` - Streamlit dashboard for interactive visualization of Titanic survival analysis
