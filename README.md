# 🦅 Sentinel Pro - Institutional Financial NLP

![Python](https://img.shields.io/badge/Python-3.10-blue)
![AI Model](https://img.shields.io/badge/Model-FinBERT--Tone-green)
![Platform](https://img.shields.io/badge/Streamlit-Enterprise-red)

### 🔴 **Live Terminal:** [Launch Sentinel Dashboard](https://sentinelanalyser.streamlit.app/)

**Sentinel Pro** is an institutional-grade sentiment analysis engine designed for quantitative finance. Unlike generic NLP tools, Sentinel is powered by **FinBERT-Tone**, a Large Language Model (LLM) fine-tuned on **100,000+ financial filings and earnings call transcripts**.

It provides real-time strategic intelligence by classifying financial news into **Buy (Positive)**, **Sell (Negative)**, or **Hold (Neutral)** signals with <50ms latency.

## 🚀 Key Capabilities

### ⚡ **1. Real-Time Neural Engine**
* **Zero-Shot Classification:** Instantly analyzes complex financial text without retraining.
* **Institutional Latency:** Optimized inference pipeline delivers signals in milliseconds.
* **Confidence Scoring:** Provides a probability metric (0-100%) for risk management.

### 📂 **2. Bulk Strategic Processing (Pro Feature)**
* **Mass Ingestion:** Upload CSV files containing thousands of headlines or tweets.
* **Automated Alpha:** The system processes the entire batch and generates a downloadable **Strategic Report**.
* **Market Distribution:** Visualizes overall market sentiment using interactive Plotly pie charts.

### 🖥️ **3. Bloomberg-Style Interface**
* **Dark Mode UI:** High-contrast, fatigue-reducing design inspired by the Bloomberg Terminal.
* **Monolith Architecture:** A single-file, class-based deployment for maximum stability on cloud infrastructure.

## 🛠️ Technical Stack
* **Core AI:** Hugging Face Transformers (`yiyanghkust/finbert-tone`)
* **Backend:** PyTorch (TorchScript optimized)
* **Visualization:** Plotly Express (Interactive charts)
* **Data Engineering:** Pandas & NumPy
* **Deployment:** Streamlit Cloud

## 📸 Usage Guide
1.  **Live Analysis:** Paste any financial news snippet (e.g., *"Tesla deliveries beat estimates by 15%..."*) into the input terminal.
2.  **Bulk Mode:** Switch to the **"Bulk Data Processing"** tab and upload a CSV with a `Headline` column.
3.  **Export:** Download the resulting `Sentinel_Report.csv` for offline quantitative analysis.

## 💿 Local Installation
```bash
git clone [https://github.com/Roxstar21/Sentinel-Financial-NLP.git](https://github.com/Roxstar21/Sentinel-Financial-NLP.git)
cd Sentinel-Financial-NLP
pip install -r requirements.txt
streamlit run app_deploy.py