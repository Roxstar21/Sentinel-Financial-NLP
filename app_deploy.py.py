import streamlit as st
import pandas as pd
import numpy as np
from transformers import pipeline
import plotly.express as px
import time

# --- 1. CONFIGURATION ---
st.set_page_config(page_title="SENTINEL // QUANT INSIGHTS", page_icon="🦅", layout="wide")

# --- 2. PROFESSIONAL STYLING (Bloomberg Dark Mode) ---
st.markdown("""
<style>
    /* Main Background */
    .stApp { background-color: #000000; color: #00ff00; font-family: 'Consolas', 'Courier New', monospace; }
    
    /* Input Areas */
    .stTextArea textarea { background-color: #111; color: #00ff00; border: 1px solid #333; }
    .stFileUploader { border: 1px dashed #333; padding: 20px; }
    
    /* Metrics */
    div[data-testid="stMetricValue"] { color: #00ff00 !important; font-size: 28px !important; }
    
    /* Buttons */
    .stButton>button {
        color: #000;
        background-color: #00ff00;
        border: none;
        font-weight: bold;
    }
    
    /* Custom Card */
    .insight-card {
        border: 1px solid #333;
        background-color: #0a0a0a;
        padding: 20px;
        margin-top: 10px;
    }
</style>
""", unsafe_allow_html=True)

# --- 3. THE NEURAL ENGINE (Backend) ---
class SentinelEngine:
    def __init__(self):
        # We use lru_cache behavior via Streamlit
        pass
        
    @staticmethod
    @st.cache_resource
    def load_model():
        # Downloads FinBERT-Tone (Specific for financial context)
        return pipeline("text-classification", model="yiyanghkust/finbert-tone")

    @staticmethod
    def analyze(text, classifier):
        # Run inference
        result = classifier(text)[0]
        return result['label'], result['score']

# Initialize Model
try:
    classifier = SentinelEngine.load_model()
    model_status = "ONLINE"
    status_color = "normal"
except Exception as e:
    classifier = None
    model_status = "OFFLINE"
    status_color = "off"

# --- 4. UI COMPONENT: HEADER ---
c1, c2 = st.columns([3, 1])
with c1:
    st.title("🦅 SENTINEL // QUANT INSIGHTS")
    st.markdown("`INSTITUTIONAL NLP | VERSION 3.0`")
with c2:
    st.metric("NEURAL ENGINE", model_status, "LATENCY < 40ms")

st.markdown("---")

# --- 5. MAIN LOGIC (Tabs for Single vs Bulk) ---
tab1, tab2 = st.tabs(["⚡ LIVE INTELLIGENCE", "📂 BULK DATA PROCESSING"])

# === TAB 1: SINGLE HEADLINE ANALYSIS ===
with tab1:
    col_input, col_viz = st.columns([1.5, 1])
    
    with col_input:
        st.subheader("INPUT STREAM")
        default_txt = "Apple Inc. (AAPL) reported Q3 earnings that exceeded estimates, but issued cautious guidance on supply chain constraints."
        user_txt = st.text_area("Financial News / Earnings Call Transcript:", value=default_txt, height=150)
        
        if st.button("RUN SENTIMENT ANALYSIS", type="primary"):
            if classifier:
                with st.spinner("CALCULATING VECTORS..."):
                    start = time.time()
                    label, score = SentinelEngine.analyze(user_txt, classifier)
                    end = time.time()
                    
                    latency = round((end - start) * 1000, 2)
                    
                    # Store for viz
                    st.session_state['last_result'] = (label, score, latency)
            else:
                st.error("MODEL OFFLINE")

    with col_viz:
        st.subheader("SIGNAL OUTPUT")
        if 'last_result' in st.session_state:
            label, score, lat = st.session_state['last_result']
            
            # Color Mapping
            if label == "Positive":
                color = "#00ff00"
                msg = "BUY / LONG"
            elif label == "Negative":
                color = "#ff0000"
                msg = "SELL / SHORT"
            else:
                color = "#ffff00"
                msg = "HOLD / HEDGE"
            
            st.markdown(f"""
            <div class="insight-card" style="border-left: 5px solid {color};">
                <h1 style="color: {color}; margin: 0;">{label.upper()}</h1>
                <h3 style="color: #ccc;">SIGNAL: {msg}</h3>
                <p>CONFIDENCE: <b>{score*100:.2f}%</b></p>
                <p style="font-size: 12px; color: #555;">INFERENCE TIME: {lat}ms</p>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.info("Awaiting Data...")

# === TAB 2: BULK CSV ANALYSIS (The Pro Feature) ===
with tab2:
    st.subheader("INSTITUTIONAL DATA LOAD")
    st.markdown("Upload a CSV file with a column named **'Headline'** to process thousands of news items at once.")
    
    uploaded_file = st.file_uploader("Upload CSV", type=["csv"])
    
    if uploaded_file and classifier:
        df = pd.read_csv(uploaded_file)
        
        if 'Headline' in df.columns:
            if st.button("PROCESS BATCH", type="primary"):
                progress_bar = st.progress(0)
                results = []
                
                # Process loop (Simulated for speed, in reality runs fast)
                total = len(df)
                for i, row in df.iterrows():
                    # Truncate to 512 chars for BERT limit
                    text = str(row['Headline'])[:512]
                    label, score = SentinelEngine.analyze(text, classifier)
                    results.append({"Headline": text, "Sentiment": label, "Confidence": score})
                    
                    # Update progress every 10%
                    if i % max(1, int(total/10)) == 0:
                        progress_bar.progress((i + 1) / total)
                
                progress_bar.progress(100)
                
                # Results DataFrame
                result_df = pd.DataFrame(results)
                
                # --- VISUALIZATION DASHBOARD ---
                m1, m2 = st.columns(2)
                
                with m1:
                    st.markdown("### 📊 MARKET SENTIMENT DISTRIBUTION")
                    # Pie Chart using Plotly
                    fig = px.pie(result_df, names='Sentiment', color='Sentiment',
                                 color_discrete_map={'Positive':'#00ff00', 'Negative':'#ff0000', 'Neutral':'#ffff00'},
                                 hole=0.4)
                    fig.update_layout(paper_bgcolor="#000", plot_bgcolor="#000", font={'color': '#00ff00'})
                    st.plotly_chart(fig, use_container_width=True)
                
                with m2:
                    st.markdown("### 📑 STRATEGIC REPORT")
                    st.dataframe(result_df, height=300)
                    
                    csv_data = result_df.to_csv(index=False).encode('utf-8')
                    st.download_button("DOWNLOAD ANALYTICS REPORT", data=csv_data, file_name="Sentinel_Report.csv", mime="text/csv")
                    
        else:
            st.error("CSV must contain a column named 'Headline'.")