
# OLA Ride Analytics Dashboard 🚖

End‑to‑end **Data Analyst portfolio project** combining:
- SQL analysis
- Python data analysis
- Streamlit interactive dashboard
- Power BI dashboard integration

## Project Structure
```
OLA-Ride-Analytics
│
├── app.py
├── requirements.txt
│
├── data
│   └── ola_rides_cleaned.csv
│
├── sql
│   ├── schema.sql
│   └── queries.sql
│
└── venv
```

## Features
- KPI metrics (Revenue, Total Rides, Avg Distance)
- SQL query analysis displayed in Streamlit
- Interactive Plotly visualizations
- Embedded Power BI dashboard

## Setup

### 1️⃣ Create virtual environment
```bash
python -m venv venv
```

### 2️⃣ Activate environment

Windows:
```bash
venv\Scripts\activate
```

Mac/Linux:
```bash
source venv/bin/activate
```

### 3️⃣ Install dependencies
```bash
pip install -r requirements.txt
```

### 4️⃣ Run the dashboard
```bash
streamlit run app.py
```

## Power BI Integration
Publish your Power BI report and paste the **embed link** inside:

```
powerbi_link = "YOUR_POWERBI_EMBED_LINK"
```

## Skills Demonstrated
- SQL
- Python (Pandas, Plotly)
- Data Visualization
- Streamlit Dashboarding
- Business Analytics
