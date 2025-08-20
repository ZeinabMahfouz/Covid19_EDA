# 🌍 COVID-19 EDA Dashboard

## 📖 Project Description

This project provides an **interactive exploratory data analysis (EDA) dashboard** for the WHO COVID-19 global dataset. It uses **Streamlit** for interactivity and **Plotly** for dynamic visualizations. The app enables users to explore COVID-19 trends, regional and country-level statistics, seasonality, and severity indicators like Case Fatality Ratio (CFR).

The dashboard is designed to help analysts, researchers, and decision-makers understand pandemic dynamics from different perspectives.

---

## 📊 Dataset

* **Source**: [WHO COVID-19 Global Data](https://covid19.who.int/WHO-COVID-19-global-data.csv)
* **Columns Used**:

  * `Date_reported` → Date of report
  * `Country` → Country name
  * `WHO_region` → WHO region code
  * `New_cases` → New daily confirmed cases
  * `Cumulative_cases` → Cumulative confirmed cases
  * `New_deaths` → New daily deaths
  * `Cumulative_deaths` → Cumulative deaths

We also create a derived column:

* `season` → Winter, Spring, Summer, Autumn (based on month of `Date_reported`)

---

## 🚀 Features in Dashboard

* **Filters**: WHO Region, Country, Season (Winter/Spring/Summer/Autumn)
* **Visualizations**:

  1. Daily trend of **cases & deaths** (with 14-day moving average)
  2. Top countries by **cases & deaths**
  3. Seasonality: **Cases & Deaths by Season**
  4. Top countries by **Case Fatality Ratio (CFR)**
  5. **Country comparison** (select multiple countries)
  6. **Deaths vs Cases bubble chart** (log scale)

---

## 💡 Insights

* **Global Trend**: Multiple pandemic waves, strongest in 2020–2021.
* **Regional Differences**: Americas & Europe recorded the highest cases; CFR tends to be higher in Africa & Eastern Mediterranean.
* **Seasonality**: Cases and deaths peak in **Winter** due to higher indoor transmission.
* **Country-Level**: USA, India, Brazil dominate in total cases; some smaller nations report higher CFR.
* **Healthcare Impact**: Higher CFR often correlates with weaker healthcare systems.

---

## ⚙️ Running the Project

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/covid19-eda-dashboard.git
cd covid19-eda-dashboard
```

### 2. Create a Conda Environment (Recommended)

```bash
conda create -n covid19-eda python=3.10
conda activate covid19-eda
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

*(requirements.txt should include: streamlit, pandas, plotly)*

### 4. Run the Streamlit App

```bash
streamlit run covid_streamlit.py
```

### 5. Open in Browser

Streamlit will start a local server → open: [http://localhost:8501](http://localhost:8501)

---

## 📦 Project Structure

```
.
├── WHO-COVID-19-global-daily-data.csv   # Dataset
├── covid_streamlit.py                   # Streamlit Dashboard
├── README.md                            # Project Documentation
└── requirements.txt                     # Dependencies
```

---

## 🙌 Author

Created by **\[Zeinab Mahfouz]** as a data analysis project to showcase exploratory data analysis (EDA) and visualization skills using Python, Streamlit, and Plotly.
