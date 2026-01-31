<h1 align="center">Insurance Claim Fraud Analysis Dashboard</h1>

<p align="center">
  <b>Identifying Fraud Patterns, Claim Trends, and Financial Risk using Python & Power BI</b>
</p>

<hr>

<h2> Project Overview</h2>

<p>
This project focuses on analyzing insurance claim data to identify fraud patterns,
understand high-risk claim behaviors, and support data-driven decision-making.
</p>

<p>
The solution combines <b>Python for data processing & modeling</b> and 
<b>Power BI for interactive business dashboards</b>.
</p>

<hr>

<h2>🛠️ Tools & Technologies</h2>

<ul>
  <li><b>Python</b> (pandas, matplotlib, scikit-learn)</li>
  <li><b>Power BI</b> (Power Query, DAX, Interactive Dashboards)</li>
  <li><b>Machine Learning</b> (Logistic Regression, Random Forest)</li>
  <li><b>VS Code</b> & <b>GitHub</b></li>
</ul>

<hr>

<h2>📂 Project Structure</h2>

<pre>
INSURANCE_CLAIM_FRAUD_ANALYSIS/
│
├── data/
│   ├── raw/
│   │   └── insurance_claims.xlsx
│   └── processed/
│       ├── insurance_claims_cleaned.csv
│       └── insurance_claims_features.csv
│
├── python/
│   ├── 01_data_loading.py
│   ├── 02_data_cleaning.py
│   ├── 03_eda.py
│   ├── 04_feature_engineering.py
│   ├── 05_model_building.py
│   └── 06_model_optimization.py
│
├── powerbi/
│   ├── 01_insurance_fraud_dashboard_overview.png
│   └── 02_insurance_fraud_dashboard_filtered_view.png
│
└── README.md
</pre>

<hr>

<h2> Python Workflow</h2>

<h3>1️⃣ Data Loading</h3>
<ul>
  <li>Loaded raw Excel dataset</li>
  <li>Validated structure, data types, and missing values</li>
  <li>python python/01_data_loading.py (in terminal run these)</li>
</ul>

<h3>2️⃣ Data Cleaning</h3>
<ul>
  <li>Handled missing values (<code>authorities_contacted</code>)</li>
  <li>Encoded target variable (<b>fraud_reported</b>)</li>
  <li>Checked and confirmed no duplicate records</li>
  <li>python python/02_data_cleaning.py (in terminal run these)</li>
</ul>

<h3>3️⃣ Exploratory Data Analysis (EDA)</h3>
<ul>
  <li>Fraud vs Non-Fraud distribution</li>
  <li>Fraud by incident severity</li>
  <li>Fraud by number of vehicles involved</li>
  <li>python python/03_eda.py (in terminal run these)</li>
</ul>

<h3>4️⃣ Feature Engineering</h3>
<ul>
  <li>Dropped ID and date columns</li>
  <li>Encoded categorical variables using Label Encoding</li>
  <li>Prepared feature dataset for modeling</li>
  <li>python python/04_feature_engineering.py (in terminal run these)</li>
</ul>

<h3>5️⃣ Model Building</h3>
<ul>
  <li>Logistic Regression (baseline model)</li>
  <li>Random Forest Classifier</li>
  <li>Train-test split with stratification</li>
  <li>python python/05_model_building.py (in terminal run these)</li>
</ul>

<h3>6️⃣ Model Optimization</h3>
<ul>
  <li>Feature scaling using StandardScaler</li>
  <li>Class imbalance handled using <code>class_weight</code></li>
  <li>Hyperparameter tuning for Random Forest</li>
  <li>python python/06_model_optimization.py (in terminal run these)</li>
</ul>

<hr>

<h2> Power BI Dashboard</h2>

<h3>🔹 Key KPIs</h3>
<ul>
  <li>Total Claims</li>
  <li>Confirmed Fraud Cases</li>
  <li>Fraud Rate (%)</li>
  <li>Average Claim Amount</li>
</ul>

<h3>🔹 Interactive Visuals</h3>
<ul>
  <li>Fraud Distribution by Incident Severity</li>
  <li>Fraud Distribution by Vehicles Involved</li>
</ul>

<h3>🔹 Filters (Slicers)</h3>
<ul>
  <li>Incident Severity</li>
  <li>Policy State</li>
  <li>Insured Sex</li>
</ul>

<hr>

<h2> Dashboard Screenshots</h2>

<h3> Overview Dashboard</h3>
<img src="powerbi/01_insurance_fraud_dashboard_overview.png" width="100%">

<h3> Filtered Analysis View</h3>
<img src="powerbi/02_insurance_fraud_dashboard_filtered_view.png" width="100%">

<hr>

<h2> Business Insights</h2>

<ul>
  <li>Major damage incidents show significantly higher fraud rates</li>
  <li>Single-vehicle and multi-vehicle claims reveal distinct fraud patterns</li>
  <li>Fraud rate dynamically changes based on policy state and insured demographics</li>
</ul>

<hr>

<h2> Key Takeaways</h2>

<ul>
  <li>End-to-end data analytics project (Python → Power BI)</li>
  <li>Strong focus on business metrics and decision-making</li>
  <li>Production-style dashboard suitable for stakeholders</li>
</ul>

<hr>

<p align="center">
  <b>Author:</b> KIRAN HB <br>
  <b>Role:</b> Data Analyst
</p>
