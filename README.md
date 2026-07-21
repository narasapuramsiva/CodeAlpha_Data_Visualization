# 📊 Data Visualization & Executive Data Storytelling Studio

A production-ready, interactive Data Analytics, Visualization, and Data Storytelling web application built using **Python**, **Streamlit**, **Plotly**, **Seaborn**, and **Matplotlib**. Features persistent JSON database logging, automated statistical insights, IQR anomaly detection, 13 chart types, and full compatibility for **Render** cloud deployment.

---

## 🌟 Key Features

1. **📁 Dataset Upload & Quality Inspector**
   - Upload CSV and Excel (`.xlsx`) datasets up to 200MB.
   - Pre-loaded sample datasets (*Global Sales Performance* and *HR & Employee Analytics*) for instant testing.
   - Interactive data preview, column type analysis, non-null counts, missing value breakdown, and duplicate row detection.
   - Persistent logging of dataset upload history to `data/history.json`.

2. **📈 Interactive Chart Studio (13 Visualizations)**
   - Supports 13 chart types: **Bar Chart**, **Line Chart**, **Pie Chart**, **Scatter Plot**, **Histogram**, **Box Plot**, **Heatmap**, **Correlation Matrix**, **Count Plot**, **Area Chart**, **Violin Plot**, **Pair Plot**, and **Distribution Plot**.
   - Dual Rendering Engine: Toggle between **Plotly (Interactive Zoom/Pan)** and **Seaborn/Matplotlib (Static High-Res)**.
   - Customized color palette themes (*Deep Violet*, *Oceanic Blue*, *Viridis*, *Plasma*, *Sunset Glow*, *Coolwarm*, *Spectral*, *Vivid Modern*).
   - Dynamic real-time numerical range sliders and categorical multi-select filters.

3. **📊 Executive Dashboard**
   - High-impact KPI summary cards: *Total Rows*, *Total Columns*, *Data Quality Score*, *Missing Data %*, *Duplicate Count*, and *RAM Usage*.

4. **📑 Automated Data Storytelling & Insights Engine**
   - Executive summaries detailing key stats (Averages, Medians, Extremes).
   - High correlation relationship discovery ($|r| \ge 0.55$).
   - Statistical anomaly detection using 1.5x IQR (Interquartile Range) bounds.
   - Top-performing categorical leader identification.
   - Actionable strategic business decision-making recommendations.

5. **📜 Persistent JSON Database Storage**
   - Upload history stored in `data/history.json`.
   - Data Story reports saved into `data/database.json`.
   - Download generated executive reports as Markdown (`.md`).

---

## 📂 Project Structure

```text
Data_Visualization_Project/
│
├── app.py                             # Main Streamlit application entry point
├── requirements.txt                   # Python project dependencies
├── README.md                          # Comprehensive documentation & deployment guide
├── render.yaml                        # Render cloud deployment configuration blueprint
├── Procfile                           # Web service execution command
│
├── .streamlit/
│   └── config.toml                    # Streamlit custom dark theme configuration
│
├── data/
│   ├── history.json                   # JSON database storing upload history
│   ├── database.json                  # JSON database storing saved reports
│   ├── sales_sample.csv               # Sample global sales dataset
│   └── employee_sample.xlsx           # Sample HR employee dataset
│
├── uploads/                           # Destination folder for user uploaded files
│
├── utils/
│   ├── __init__.py
│   ├── db_handler.py                  # JSON database controller (read/write/delete)
│   ├── data_loader.py                 # File loader with encoding resilience & sample fallbacks
│   ├── stats_calculator.py            # Summary stats & data quality index calculator
│   ├── chart_builder.py               # 13 Chart types rendering engine (Plotly & Seaborn)
│   ├── storyteller.py                 # Automated data storytelling & insights engine
│   └── ui_components.py               # Custom CSS injector & styled metric cards
│
└── pages/
    ├── 1_📊_Upload_&_Overview.py          # Page 1: File Uploader & Structural Audit
    ├── 2_📈_Interactive_Visualizations.py # Page 2: 13 Chart Studio & Dynamic Filters
    ├── 3_📑_Data_Story_&_Insights.py      # Page 3: Automated Insights & Strategic Recommendations
    └── 4_📜_History_&_Reports.py          # Page 4: JSON DB History & Saved Reports Manager
```

---

## 🚀 Quick Start (Local Setup)

### 1. Clone or Extract the Repository
```bash
cd "c:/Users/sivan/OneDrive/Desktop/Data Visualization"
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Launch Streamlit Application
```bash
streamlit run app.py
```

The application will open automatically in your default browser at `http://localhost:8501`.

---

## ☁️ Deployment Guide (Render)

This project is fully pre-configured for seamless deployment on **Render**:

### Step 1: Push Code to GitHub
1. Create a new repository on GitHub.
2. Commit and push your code to your repository:
   ```bash
   git init
   git add .
   git commit -m "Initial release of Data Visualization Platform"
   git branch -M main
   git remote add origin https://github.com/YOUR_USERNAME/data-visualization-studio.git
   git push -u origin main
   ```

### Step 2: Deploy on Render
1. Log in to [Render Dashboard](https://dashboard.render.com).
2. Click **New +** and select **Web Service**.
3. Connect your GitHub repository.
4. Render will auto-detect settings from `render.yaml` or you can manually configure:
   - **Environment:** `Python`
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `streamlit run app.py --server.port $PORT --server.address 0.0.0.0`
5. Click **Create Web Service**.

Your app will build and deploy live with a dedicated URL!

---

## 🛡️ Error Handling & Robustness

- **Resilient Encoding:** Tries `utf-8`, `latin1`, `cp1252`, `iso-8859-1` for CSV parsing.
- **Safe JSON Persistence:** Gracefully handles missing files, invalid JSON syntax, and provides fallback database defaults.
- **Data Validation:** Prevents crashes when rendering charts on empty dataframes or mismatched data types.
- **Zero Placeholder Code:** All features are fully functional and production-tested.
