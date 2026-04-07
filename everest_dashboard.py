import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


uploaded_file = st.session_state.get("uploaded_file")

# =========================================================
# Global plotting configuration
# =========================================================

plt.switch_backend("Agg") 
sns.set_style("whitegrid")
plt.rcParams["font.family"] = "Arial Narrow"
plt.rcParams["figure.dpi"] = 300


# =========================================================
# Page configuration & global styling
# ========================================================= 

st.set_page_config(
                    page_title="Analysis of Mount Everest Summit Ascents",
                    page_icon="🏔️",
                    layout="wide"
                    )


# =========================================================
# Fullscreen background image setup
# =========================================================

st.markdown("""
<style>

html, body, [data-testid="stAppViewContainer"] {
                                                height: 100%;
                                                width: 100%;
                                                }

[data-testid="stAppViewContainer"] {
                                    background-image: url("https://upload.wikimedia.org/wikipedia/commons/d/d1/Mount_Everest_as_seen_from_Drukair2_PLW_edit.jpg");
                                    background-size: cover;
                                    background-position: center center;
                                    background-repeat: no-repeat;
                                    }

[data-testid="stHeader"] {
                            background: rgba(0,0,0,0);
                        }

</style>
""", unsafe_allow_html=True)


# =========================================================
# Load custom CSS styles
# =========================================================

try:
    with open("/home/vader/Dokumenty/ML/PROJECTS/data_analysis/project_4/style.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
except FileNotFoundError:
    pass


# =========================================================
# Landing page 
# =========================================================

if uploaded_file is None:

    st.markdown("""
    <div class='hero-container'>
        <h1 class='hero-title'>Analysis of Ascents on Mount Everest</h1>
        <p class='hero-subtitle'>Interactive Data Analysis (1953 - 2020)</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <style>

    .bottom-panel {
                    position: absolute;
                    top: 50vh;
                    left: 0;
                    right: 0;
                    width: 100%;
                    height: 25vh;
                    background: rgba(0,0,0, 0.4);
                    backdrop-filter: blur(3px);
                    transform: translateY(-50%); 
                    display: flex;
                    justify-content: center;
                    align-items: center;
                    box-shadow: 0 4px 30px rgba(0,0,0,0.4);
                    margin: 0;
                }

    .upload-box-inner {
                        width: 100%;
                        }

    [data-testid="stFileUploader"] {
                                    margin-top: 420px !important;
                                    width: 100% !important;
                                    }

    [data-testid="stFileUploader"] > div {
                                            display: absolute !important;       
                                            flex-direction: column !important;
                                            align-items: center !important; 
                                            justify-content: center !important;
                                        }
            
    </style>

                
    <div class="bottom-panel">
        <div class="upload-box-inner">
    """, unsafe_allow_html=True)

    file = st.file_uploader("Upload CSV file", type=["csv"])

    if file is not None:
        st.session_state["uploaded_file"] = file
        st.rerun()   # go to screen 2

    st.markdown("</div></div>", unsafe_allow_html=True)

    st.stop()


# =========================================================
#  Main dashboard view
# =========================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Poppins:wght@600;700&display=swap');

[data-testid="stAppViewContainer"] {
                                    background: radial-gradient(circle at top, #0f1c2e 0%, #0a1523 40%, #070e17 100%);
                                    color: #d6eef3;
                                    font-family: 'Inter', 'Arial Narrow', sans-serif;
                                    }

h1, h2, h3 {
            font-family: 'Poppins', sans-serif !important;
            color: #4de2e3 !important;
            }

</style>
""", unsafe_allow_html=True)


# =========================================================
# Load dataset from uploaded file 
# =========================================================

uploaded_file = st.session_state.get("uploaded_file")

uploaded_file.seek(0)  
df = pd.read_csv(uploaded_file)

if "Unnamed: 0" in df.columns:
    df.drop(columns=["Unnamed: 0"], inplace=True)


# =========================================================
#  Data preview section (UI mockup)
# =========================================================

st.markdown("<div class='dataframe-title'>Preview of Source Data</div>", unsafe_allow_html=True)
st.markdown("<div class='dataframe-box'>", unsafe_allow_html=True)
st.dataframe(df, use_container_width=True)
st.markdown("</div>", unsafe_allow_html=True)


# =========================================================
# KPI cards (key summary metrics)
# =========================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@500;600;700&family=Inter:wght@300;400;500;600&display=swap');

.dataframe-box {
                background: rgba(255,255,255,0.03);
                border: 1px solid rgba(77,226,227,0.25);
                border-radius: 22px;
                padding: 25px;
                margin-top: 10px;
                backdrop-filter: blur(8px);
                box-shadow: 0 0 25px rgba(77,226,227,0.08);
                }

.dataframe-title {
                    font-size: 34px;
                    font-weight: 700;
                    font-family: 'Poppins';
                    color: #4de2e3;
                    text-align: center;
                    margin-bottom: 15px;
                    text-shadow: 0 0 10px rgba(77,226,227,0.4);
                }

thead tr th {
                background: rgba(255,255,255,0.04) !important;
                color: #56e0ff !important;
                font-weight: 600 !important;
                font-size: 14px !important;
                padding: 10px 6px !important;
            }

tbody tr {
            background: rgba(255,255,255,0.015) !important;
            border-radius: 10px;
        }

tbody tr:hover {
                background: rgba(77,226,227,0.12) !important;
                transform: scale(1.01);
                transition: 0.15s;
                }

tbody td {
            padding: 9px 6px !important;
            color: #d7faff !important;
        }

[data-testid="stDataFrame"] div {
                                    background-color: transparent !important;
                                }

</style>
""", unsafe_allow_html=True)


# =========================================================
# Core dataset statistics
# =========================================================

total_entries = len(df)
unique_climbers = df["name"].nunique() if "name" in df.columns else None
unique_countries = df["citizenship_1st"].nunique() if "citizenship_1st" in df.columns else None


# =========================================================
# Death-related metrics
# =========================================================

death_col = None
for c in ["died_on_descent", "is_died", "dth"]:
    if c in df.columns:
        death_col = c
        break

if death_col:
    total_deaths = df[df[death_col] == True].shape[0]
    death_rate = round((total_deaths / total_entries) * 100, 2)
else:
    total_deaths = 0
    death_rate = 0


# =========================================================
# Dataset time range
# =========================================================

if "date" in df.columns:
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    year_range = f"{int(df['date'].dt.year.min())} – {int(df['date'].dt.year.max())}"
else:
    year_range = "No data"


# =========================================================
# Custom BI-style card design 
# =========================================================

st.markdown("""
<style>
.stat-card {
            background: linear-gradient(135deg, rgba(15,40,55,0.65), rgba(12,28,44,0.65));
            padding: 24px;
            border-radius: 22px;
            text-align: center;
            border: 1px solid rgba(77,226,227,0.25);  
            box-shadow: 0 0 25px rgba(77,226,227,0.20);  
            backdrop-filter: blur(10px);
            transition: 0.25s ease-in-out;
            }

.stat-card:hover {
                    transform: translateY(-6px);
                    box-shadow: 0 0 35px rgba(77,226,227,0.45);
                    border: 1px solid rgba(77,226,227,0.50);
                }

.stat-value {
                font-size: 32px;
                font-weight: 700;
                color: #4de2e3;
                margin-bottom: 6px;
                font-family: 'Poppins';
                text-shadow: 0 0 8px rgba(77,226,227,0.4);
            }

.stat-label {
                font-size: 15px;
                color: #d6eef3;
                font-family: 'Inter';
                letter-spacing: 0.4px;
            }

.stat-icon {
            font-size: 32px;
            margin-bottom: 10px;
            color: #4de2e3;
            text-shadow: 0 0 10px rgba(77,226,227,0.55);
            }
</style>
""", unsafe_allow_html=True)


# =========================================================
# KPI cards layout 
# =========================================================

col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.markdown(f"""
        <div class="stat-card">
            <div class="stat-icon">🧗</div>
            <div class="stat-value">{total_entries:,}</div>
            <div class="stat-label">Summits</div>
        </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
        <div class="stat-card">
            <div class="stat-icon">👤</div>
            <div class="stat-value">{unique_climbers:,}</div>
            <div class="stat-label">Climbers</div>
        </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
        <div class="stat-card">
            <div class="stat-icon">🌍</div>
            <div class="stat-value">{unique_countries}</div>
            <div class="stat-label">Nationalities</div>
        </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown(f"""
        <div class="stat-card">
            <div class="stat-icon">⚰️</div>
            <div class="stat-value">{total_deaths} ({death_rate}%)</div>
            <div class="stat-label">Deaths</div>
        </div>
    """, unsafe_allow_html=True)

with col5:
    st.markdown(f"""
        <div class="stat-card">
            <div class="stat-icon">📅</div>
            <div class="stat-value">{year_range}</div>
            <div class="stat-label">Year Range</div>
        </div>
    """, unsafe_allow_html=True)


# =========================================================
# Data preprocessing & cleaning
# =========================================================

# Data type conversions
if "date" in df.columns and not np.issubdtype(df["date"].dtype, np.datetime64):
    try:
        df["date"] = pd.to_datetime(df["date"])
    except Exception:
        pass

if "year" not in df.columns and "date" in df.columns and np.issubdtype(df["date"].dtype, np.datetime64):
    df["year"] = df["date"].dt.year


# Clean age column (handle missing values)
if "age" in df.columns: 
    df["age"] = pd.to_numeric(df["age"], errors="coerce")


# Detect available geographic columns
country_col = None
for cand in ["citizenship_1st", "citizenship_1", "country"]:
    if cand in df.columns:
        country_col = cand
        break

continent_col = None
for cand in ["continent_1st", "continent"]:
    if cand in df.columns:
        continent_col = cand
        break


# =========================================================
# Dashboard sections (tabs navigation)
# =========================================================

st.markdown("""
<style>

.stTabs [role="tablist"] {
                            gap: 14px;
                            justify-content: center;
                            padding-top: 6px;
                            padding-bottom: 8px;
                        }

.stTabs [role="tab"] {
                        background: rgba(255,255,255,0.10);
                        backdrop-filter: blur(12px);
                        padding: 12px 26px;              
                        height: 46px;                    
                        line-height: 22px;               
                        border-radius: 14px;
                        font-size: 15px;
                        color: #d8e8ef;
                        border-bottom: 2px solid var(--text-color);
                        transition: 0.25s ease-in-out;
                        font-family: 'Inter', sans-serif;
                        letter-spacing: 0.3px;
                        overflow: visible !important;    
                    }

.stTabs [role="tab"]:hover {
                            color: #7CFF8C;
                            border-color: rgba(124,255,140,0.55);
                            box-shadow: 0 0 14px rgba(124,255,140,0.45);
                            transform: translateY(-3px);
                        }
  
.stTabs [aria-selected="true"] {
                                background: rgba(124,255,140,0.18);
                                color: #7CFF8C !important;
                                font-weight: 600;
                                border: 1px solid rgba(124,255,140,0.65);
                                box-shadow: 0 0 28px rgba(124,255,140,0.50);
                                transform: translateY(-2px);
                            }

.stTabs [role="tab"]:focus {
                            outline: none !important;
                            box-shadow: none !important;
                        }

</style>
""", unsafe_allow_html=True)


st.markdown("---")
tabs = st.tabs([
    "Overview",
    "Age & Gender",
    "Season Trends",
    "Oxygen",
    "Host",
    "Fatal Cases",
    "Records",
    "Poland",
])


# =========================================================
# Overview section
# =========================================================
with tabs[0]:

    col1, col2 = st.columns([1, 1])   
    st.markdown("<div style='height:40px'></div>", unsafe_allow_html=True)
    with col1:
        file_path = "/home/vader/Dokumenty/ML/PROJECTS/data_analysis/project_4/plots/top_10_nationality_distribution.png"

        import base64
        with open(file_path, "rb") as img_file:
            img_base64 = base64.b64encode(img_file.read()).decode("utf-8")

        st.markdown(
            f"""
            <div class="chart-box">
                <div class="chart-title-wrapper">
                    <div class="chart-title">Top 10 Nationalities</div>
                    <div class="chart-title-line"></div>
                </div>
                <div class="chart-img-container">
                    <img src="data:image/png;base64,{img_base64}" class="chart-img"/>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col2:
        file_path2 = "/home/vader/Dokumenty/ML/PROJECTS/data_analysis/project_4/plots/continent_distribution.png"  
        import base64        
        with open(file_path2, "rb") as img_file:
            img_base64_2 = base64.b64encode(img_file.read()).decode("utf-8")

        st.markdown(
            f"""
            <div class="chart-box">
                <div class="chart-title-wrapper">
                    <div class="chart-title">Number of Climbers by Continent</div>
                    <div class="chart-title-line"></div>
                </div>
                <div class="chart-img-container">
                    <img src="data:image/png;base64,{img_base64_2}" class="chart-img"/>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )
    
    col3, col4 = st.columns([1, 1])

    with col3:
        file_path3 = "/home/vader/Dokumenty/ML/PROJECTS/data_analysis/project_4/plots/number_of_ascents_by_year.png"  
        import base64
        with open(file_path3, "rb") as img_file:
            img_base64_3 = base64.b64encode(img_file.read()).decode("utf-8")

        st.markdown(
            f"""
            <div class="chart-box">
                <div class="chart-title">Number of Ascents Over Time</div>
                <div class="chart-title-line"></div>
                <div class="chart-img-container">
                    <img src="data:image/png;base64,{img_base64_3}" class="chart-img"/>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col4:
        file_path4 = "/home/vader/Dokumenty/ML/PROJECTS/data_analysis/project_4/plots/top10_ascent_years_barplot.png"  
        import base64
        with open(file_path4, "rb") as img_file:
            img_base64_4 = base64.b64encode(img_file.read()).decode("utf-8")    
        st.markdown(
            f"""
            <div class="chart-box">
                <div class="chart-title">TOP 10 Years with the Most Ascents</div>
                <div class="chart-title-line"></div>
                <div class="chart-img-container">
                    <img src="data:image/png;base64,{img_base64_4}" class="chart-img"/>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

# =========================================================
# Age & gender analysis
# =========================================================

with tabs[1]:

    col5, col6 = st.columns([1, 1])

    with col5:
        file_path5  = "/home/vader/Dokumenty/ML/PROJECTS/data_analysis/project_4/plots/age_histogram.png"
        import base64
        with open(file_path5, "rb") as img_file:
            img_base64_5 = base64.b64encode(img_file.read()).decode("utf-8")

        st.markdown(
            f"""
            <div class="chart-box">
                <div class="chart-title">Age Histogram</div>
                <div class="chart-title-line"></div>
                <div class="chart-img-container">
                    <img src="data:image/png;base64,{img_base64_5}" class="chart-img"/>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col6:
        file_path6 = "/home/vader/Dokumenty/ML/PROJECTS/data_analysis/project_4/plots/average_age_continent.png"
        import base64
        with open(file_path6, "rb") as img_file:
            img_base64_6 = base64.b64encode(img_file.read()).decode("utf-8")    
        st.markdown(
            f"""
            <div class="chart-box">
                <div class="chart-title">Average Age by Continent</div>
                <div class="chart-title-line"></div>
                <div class="chart-img-container">
                    <img src="data:image/png;base64,{img_base64_6}" class="chart-img"/>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    col7 = st.columns(1)[0]

    with col7:
        file_path7  = "/home/vader/Dokumenty/ML/PROJECTS/data_analysis/project_4/plots/gender_distribution.png"
        import base64
        with open(file_path7, "rb") as img_file:
            img_base64_7 = base64.b64encode(img_file.read()).decode("utf-8")

        st.markdown(
            f"""
            <div class="chart-card-neon">
                <div class="chart-title">Number of Ascents by Gender</div>
                <div class="chart-title-line"></div>
                <div class="chart-img-container">
                    <img src="data:image/png;base64,{img_base64_7}" class="chart-img"/>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    col8, col9 = st.columns([1, 1])

    with col8:
        file_path8 = "/home/vader/Dokumenty/ML/PROJECTS/data_analysis/project_4/plots/top_10_nationality_female_distribution.png"  
        import base64
        with open(file_path8, "rb") as img_file:
            img_base64_8 = base64.b64encode(img_file.read()).decode("utf-8")

        st.markdown(
            f"""
            <div class="chart-box">
                <div class="chart-title">Top 10 Countries Represented by Women</div>
                <div class="chart-title-line"></div>
                <div class="chart-img-container">
                    <img src="data:image/png;base64,{img_base64_8}" class="chart-img"/>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col9:
        file_path9 = "/home/vader/Dokumenty/ML/PROJECTS/data_analysis/project_4/plots/top_10_nationality_male_distribution.png"  
        import base64
        with open(file_path9, "rb") as img_file:
            img_base64_9 = base64.b64encode(img_file.read()).decode("utf-8")    
        st.markdown(
            f"""
            <div class="chart-box">
                <div class="chart-title">Top 10 Countries Represented by Men</div>
                <div class="chart-title-line"></div>
                <div class="chart-img-container">
                    <img src="data:image/png;base64,{img_base64_9}" class="chart-img"/>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )   

    col10, col11 = st.columns([1, 1])

    with col10:
        file_path10 = "/home/vader/Dokumenty/ML/PROJECTS/data_analysis/project_4/plots/age_trend_female_lineplot.png"  
        import base64
        with open(file_path10, "rb") as img_file:
            img_base64_10 = base64.b64encode(img_file.read()).decode("utf-8")

        st.markdown(
            f"""
            <div class="chart-box">
                <div class="chart-title">Age Trend of Women</div>
                <div class="chart-title-line"></div>
                <div class="chart-img-container">
                    <img src="data:image/png;base64,{img_base64_10}" class="chart-img"/>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col11:
        file_path11 = "/home/vader/Dokumenty/ML/PROJECTS/data_analysis/project_4/plots/age_trend_male_lineplot.png"  
        import base64
        with open(file_path11, "rb") as img_file:
            img_base64_11 = base64.b64encode(img_file.read()).decode("utf-8")    
        st.markdown(
            f"""
            <div class="chart-box">
                <div class="chart-title">Age Trend of Men</div>
                <div class="chart-title-line"></div>
                <div class="chart-img-container">
                    <img src="data:image/png;base64,{img_base64_11}" class="chart-img"/>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )   

# =========================================================
# Seasonal trends analysis
# =========================================================

with tabs[2]:   

    col12 = st.columns(1)[0]

    with col12:
        file_path12  = "/home/vader/Dokumenty/ML/PROJECTS/data_analysis/project_4/plots/ascent_heatmap_years_seasons.png"
        import base64
        with open(file_path12, "rb") as img_file:
            img_base64_12 = base64.b64encode(img_file.read()).decode("utf-8")

        st.markdown(
            f"""
            <div class="chart-card-neon">
                <div class="chart-title">Seasonal Trends of Ascents</div>
                <div class="chart-title-line"></div>
                <div class="chart-img-container">
                    <img src="data:image/png;base64,{img_base64_12}" class="chart-img"/>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )


    col13, col14 = st.columns([1, 1])

    with col13:
        file_path13 = "/home/vader/Dokumenty/ML/PROJECTS/data_analysis/project_4/plots/ascent_per_season_barplot.png"
        with open(file_path13, "rb") as img_file:
            img_base64_13 = base64.b64encode(img_file.read()).decode("utf-8")
        st.markdown(
            f"""
            <div class="chart-box">
                <div class="chart-title">Number of Ascents by Seasons</div>
                <div class="chart-title-line"></div>
                <div class="chart-img-container">
                    <img src="data:image/png;base64,{img_base64_13}" class="chart-img"/>
                </div>
            </div>
            """, unsafe_allow_html=True
        )

    with col14:
        file_path14 = "/home/vader/Dokumenty/ML/PROJECTS/data_analysis/project_4/plots/ascent_spring_months_barplot.png"
        with open(file_path14, "rb") as img_file:
            img_base64_14 = base64.b64encode(img_file.read()).decode("utf-8")
        st.markdown(
            f"""
            <div class="chart-box">
                <div class="chart-title">Spring Season: Ascents</div>
                <div class="chart-title-line"></div>
                <div class="chart-img-container">
                    <img src="data:image/png;base64,{img_base64_14}" class="chart-img"/>
                </div>
            </div>
            """, unsafe_allow_html=True
        )

# =========================================================
# Oxygen usage analysis
# =========================================================
with tabs[3]:

    colA, colB = st.columns([1, 1.3])

    with colA:
        file_path15 = "/home/vader/Dokumenty/ML/PROJECTS/data_analysis/project_4/plots/ascent_with_oxygen_barplot.png"
        with open(file_path15, "rb") as img_file:
            img_base64_15 = base64.b64encode(img_file.read()).decode("utf-8")

        st.markdown(
            f"""
            <div class="chart-card-neon-wide">
                <div class="chart-title">Number of Ascents vs Oxygen Presence</div>
                <div class="chart-title-line"></div>
                <div class="chart-img-container">
                    <img src="data:image/png;base64,{img_base64_15}" class="chart-img"/>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with colB:
        file_path19 = "/home/vader/Dokumenty/ML/PROJECTS/data_analysis/project_4/plots/top_10_nationality_oxygen_free_climbers_barplot.png"
        with open(file_path19, "rb") as img_file:
            img_base64_19 = base64.b64encode(img_file.read()).decode("utf-8")

        st.markdown(
            f"""
            <div class="chart-box-wide">
                <div class="chart-title">Oxygen-Free Ascents vs Nationality</div>
                <div class="chart-title-line"></div>
                <div class="chart-img-container">
                    <img src="data:image/png;base64,{img_base64_19}" class="chart-img"/>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )


    col16, col17 = st.columns([1,1])

    with col16:
        file_path16 = "/home/vader/Dokumenty/ML/PROJECTS/data_analysis/project_4/plots/oxygen_free_ascents_by_gender_barplot.png"
        with open(file_path16, "rb") as img_file:
            img_base64_16 = base64.b64encode(img_file.read()).decode("utf-8")
        
        st.markdown(
            f"""
            <div class="chart-box">
                <div class="chart-title">Oxygen-Free Ascents by Gender</div>
                <div class="chart-title-line"></div>
                <div class="chart-img-container">
                    <img src="data:image/png;base64,{img_base64_16}" class="chart-img"/>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col17:
        file_path17 = "/home/vader/Dokumenty/ML/PROJECTS/data_analysis/project_4/plots/deaths_with_oxygen_barplot.png"
        with open(file_path17, "rb") as img_file:
            img_base64_17 = base64.b64encode(img_file.read()).decode("utf-8")
        
        st.markdown(
            f"""
            <div class="chart-box">
                <div class="chart-title">Deaths Rate vs Oxygen Presence</div>
                <div class="chart-title-line"></div>
                <div class="chart-img-container">
                    <img src="data:image/png;base64,{img_base64_17}" class="chart-img"/>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )


# =========================================================
# Host country analysis
# =========================================================

with tabs[4]:

    col20, col21 = st.columns([1,1])

    with col20:
        file_path20 = "/home/vader/Dokumenty/ML/PROJECTS/data_analysis/project_4/plots/ascent_per_host_barplot.png"
        with open(file_path20, "rb") as img_file:
            img_base64_20 = base64.b64encode(img_file.read()).decode("utf-8")
        
        st.markdown(
            f"""
            <div class="chart-box">
                <div class="chart-title">Host</div>
                <div class="chart-title-line"></div>
                <div class="chart-img-container">
                    <img src="data:image/png;base64,{img_base64_20}" class="chart-img"/>
                </div>  
            </div>
            """,
            unsafe_allow_html=True
        )

    with col21:
        file_path21 = "/home/vader/Dokumenty/ML/PROJECTS/data_analysis/project_4/plots/deaths_per_host_barplot.png"
        with open(file_path21, "rb") as img_file:
            img_base64_21 = base64.b64encode(img_file.read()).decode("utf-8")
        
        st.markdown(
            f"""
            <div class="chart-box">
                <div class="chart-title">Number of Deaths by Host</div>
                <div class="chart-title-line"></div>
                <div class="chart-img-container">
                    <img src="data:image/png;base64,{img_base64_21}" class="chart-img"/>
                </div>
            </div>  
            """,
            unsafe_allow_html=True
        )


# =========================================================
# Fatality analysis 
# =========================================================

with tabs[5]:

    col22 = st.columns(1)[0]

    with col22:
        file_path22 = "/home/vader/Dokumenty/ML/PROJECTS/data_analysis/project_4/plots/deaths_over_years_lineplot.png"
        import base64
        with open(file_path22, "rb") as img_file:
            img_base64_22 = base64.b64encode(img_file.read()).decode("utf-8")

        st.markdown(
            f"""
            <div class="chart-card-neon">
                <div class="chart-title">Number of Deaths Over Time</div>
                <div class="chart-title-line"></div>
                <div class="chart-img-container">
                    <img src="data:image/png;base64,{img_base64_22}" class="chart-img"/>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )


    col23, col25 = st.columns([1,1])

    with col23:
        file_path23 = "/home/vader/Dokumenty/ML/PROJECTS/data_analysis/project_4/plots/deaths_by_gender_barplot.png"
        with open(file_path23, "rb") as img_file:
            img_base64_23 = base64.b64encode(img_file.read()).decode("utf-8")

        st.markdown(
            f"""
            <div class="chart-box">
                <div class="chart-title">Number of Deaths by Gender</div>
                <div class="chart-title-line"></div>
                <div class="chart-img-container">
                    <img src="data:image/png;base64,{img_base64_23}" class="chart-img"/>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col25:
        file_path25 = "/home/vader/Dokumenty/ML/PROJECTS/data_analysis/project_4/plots/top10_death_years_barplot.png"
        with open(file_path25, "rb") as img_file:
            img_base64_25 = base64.b64encode(img_file.read()).decode("utf-8")

        st.markdown(
            f"""
            <div class="chart-box">
                <div class="chart-title">Top 10 Years with the Highest Mortality</div>
                <div class="chart-title-line"></div>
                <div class="chart-img-container">
                    <img src="data:image/png;base64,{img_base64_25}" class="chart-img"/>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    col24 = st.columns(1)[0]

    with col24:
        file_path24 = "/home/vader/Dokumenty/ML/PROJECTS/data_analysis/project_4/plots/top10_deaths_by_country_barplot.png"
        with open(file_path24, "rb") as img_file:
            img_base64_24 = base64.b64encode(img_file.read()).decode("utf-8")

    st.markdown(
        f"""
        <div class="chart-box-wide">
            <div class="chart-title">Top 10 Countries by Mortality Rate</div>
            <div class="chart-title-line"></div>
            <div class="chart-img-container">
                <img src="data:image/png;base64,{img_base64_24}" class="chart-img"/>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )


# =========================================================
# Records & Extreme Cases
# =========================================================

with tabs[6]:
    
    col26, col27 = st.columns([1, 1])

    with col26:
        file_path26 = "/home/vader/Dokumenty/ML/PROJECTS/data_analysis/project_4/plots/top_5_climbers_multiple_ascents.png"
        with open(file_path26, "rb") as img_file:
            img_base64_26 = base64.b64encode(img_file.read()).decode("utf-8")
        
        st.markdown(
            f"""
            <div class="chart-box">
                <div class="chart-title">People with the Most Ascents</div>
                <div class="chart-title-line"></div>
                <div class="chart-img-container">
                    <img src="data:image/png;base64,{img_base64_26}" class="chart-img"/>
                </div>  
            </div>
            """,
            unsafe_allow_html=True
        )

    with col27:
        file_path27 = "/home/vader/Dokumenty/ML/PROJECTS/data_analysis/project_4/plots/top_10_climbers_multiple_ascents_excl_nepal.png"
        with open(file_path27, "rb") as img_file:
            img_base64_27 = base64.b64encode(img_file.read()).decode("utf-8")
        
        st.markdown(
            f"""
            <div class="chart-box">
                <div class="chart-title">People with the Most Ascents (Excluding Nepal)</div>
                <div class="chart-title-line"></div>
                <div class="chart-img-container">
                    <img src="data:image/png;base64,{img_base64_27}" class="chart-img"/>
                </div>
            </div>  
            """,
            unsafe_allow_html=True
        )


    col28, col29 = st.columns([1, 1])

    with col28:
        file_path28  = "/home/vader/Dokumenty/ML/PROJECTS/data_analysis/project_4/plots/youngest_climbers_distribution.png"
        import base64
        with open(file_path28, "rb") as img_file:
            img_base64_28 = base64.b64encode(img_file.read()).decode("utf-8")

        st.markdown(
            f"""
            <div class="chart-card-neon">
                <div class="chart-title">Youngest Climbers (&lt;18)</div>
                <div class="chart-title-line"></div>
                <div class="chart-img-container">
                    <img src="data:image/png;base64,{img_base64_28}" class="chart-img"/>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )
    
    with col29:
        file_path29  = "/home/vader/Dokumenty/ML/PROJECTS/data_analysis/project_4/plots/oldest_climbers_distribution.png"
        import base64
        with open(file_path29, "rb") as img_file:
            img_base64_29 = base64.b64encode(img_file.read()).decode("utf-8")

        st.markdown(
            f"""
            <div class="chart-card-neon">
                <div class="chart-title">Oldest Climbers (&gt;60)</div>
                <div class="chart-title-line"></div>
                <div class="chart-img-container">
                    <img src="data:image/png;base64,{img_base64_29}" class="chart-img"/>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )


    col30, col31 = st.columns([1, 1])

    with col30:
        file_path30 = "/home/vader/Dokumenty/ML/PROJECTS/data_analysis/project_4/plots/top_nationality_under_18_distribution.png"
        with open(file_path30, "rb") as img_file:
            img_base64_30 = base64.b64encode(img_file.read()).decode("utf-8")
        
        st.markdown(
            f"""
            <div class="chart-box">
                <div class="chart-title">Top Nationalities Under 18</div>
                <div class="chart-title-line"></div>
                <div class="chart-img-container">
                    <img src="data:image/png;base64,{img_base64_30}" class="chart-img"/>
                </div>  
            </div>
            """,
            unsafe_allow_html=True
        )

    with col31:
        file_path31 = "/home/vader/Dokumenty/ML/PROJECTS/data_analysis/project_4/plots/top_nationality_above_60_distribution.png"
        with open(file_path31, "rb") as img_file:
            img_base64_31 = base64.b64encode(img_file.read()).decode("utf-8")
        
        st.markdown(
            f"""
            <div class="chart-box">
                <div class="chart-title">Top Nationalities Above 60</div>
                <div class="chart-title-line"></div>
                <div class="chart-img-container">
                    <img src="data:image/png;base64,{img_base64_31}" class="chart-img"/>
                </div>
            </div>  
            """,
            unsafe_allow_html=True
        )


# =========================================================
# Poland-specific analysis
# =========================================================

with tabs[7]:

        col32, col33 = st.columns([1,1])

        with col32:
            file_path32 = "/home/vader/Dokumenty/ML/PROJECTS/data_analysis/project_4/plots/polish_climbers_gender_distribution.png"
            with open(file_path32, "rb") as img_file:
                img_base64_32 = base64.b64encode(img_file.read()).decode("utf-8")
        
            st.markdown(
                f"""
                <div class="chart-box">
                    <div class="chart-title">Polish Climbers by Gender</div>
                    <div class="chart-title-line"></div>
                    <div class="chart-img-container">
                        <img src="data:image/png;base64,{img_base64_32}" class="chart-img"/>
                    </div>  
                </div>
                """,
                unsafe_allow_html=True
            )

        with col33:
            file_path33 = "/home/vader/Dokumenty/ML/PROJECTS/data_analysis/project_4/plots/polish_climbers_multiple_ascents.png"
            with open(file_path33, "rb") as img_file:
                img_base64_33 = base64.b64encode(img_file.read()).decode("utf-8")
        
            st.markdown(
                f"""
                <div class="chart-box">
                    <div class="chart-title">Polish Climbers with Multiple Ascents</div>
                    <div class="chart-title-line"></div>
                    <div class="chart-img-container">
                        <img src="data:image/png;base64,{img_base64_33}" class="chart-img"/>
                    </div>
                </div>  
                """,
                unsafe_allow_html=True
            )