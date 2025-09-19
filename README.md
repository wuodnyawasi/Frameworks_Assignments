# COVID-19 Research Analysis 📊🦠  

## 1. Introduction  
The COVID-19 pandemic triggered an unprecedented surge in global research output. Millions of publications were released across journals, preprint servers, and online repositories.  

This project explores the **CORD-19 dataset**, which contains metadata of COVID-19 related publications, to analyze publication trends, identify key journals, and highlight common research themes.  

👉 An **interactive Streamlit web app (`app.py`)** was also developed to make the findings accessible to non-technical users.  

---

## 2. Methodology  

### Dataset  
- **Source**: COVID-19 Open Research Dataset (CORD-19)  
- **Format**: CSV metadata file with columns such as `title`, `authors`, `journal`, and `publish_time`.  

### Tools & Libraries  
- **Python** (data processing & visualization)  
- **Pandas** – data cleaning  
- **Matplotlib / Seaborn** – plotting charts  
- **WordCloud** – word cloud generation  
- **Streamlit** – interactive dashboard (`app.py`)  

### Data Cleaning  
- Removed duplicate entries  
- Standardized missing values (e.g., journals marked as "Unknown")  
- Extracted publication year from `publish_time` for trend analysis  

---

## 3. Results & Analysis  

### 3.1 Publications by Year  
 

- Publications **surged in 2020–2021**, exceeding 200,000 articles in one year.  
- Reflects the urgency of global collaboration in response to the pandemic.  

---

### 3.2 Top Journals Publishing COVID-19 Research  

- Most active publishers include:  
  - *PLOS One* (~10,000 papers)  
  - *bioRxiv* (~9,000 papers)  
  - *IJERPH* (~8,000 papers)  
- Preprint servers and peer-reviewed journals both played critical roles.  

---

### 3.3 Word Cloud of Paper Titles  
 

- Dominant terms: **COVID, SARS-CoV, pandemic, patient, impact, infection**  
- Research emphasis: **clinical treatment, virology, and public health**  

---

## 4. Streamlit Application (app.py)  

An interactive **Streamlit dashboard** (`app.py`) was built to visualize the dataset dynamically.  

### Features  
- Upload and explore the dataset  
- Dynamic plots of publication trends  
- Top journals with filtering options  
- Word cloud visualization  

### Run the App  
```bash
streamlit run app.py
