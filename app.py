import streamlit as st
import pandas as pd
import numpy as np
import joblib
import requests
import time
from datetime import datetime
from streamlit_autorefresh import st_autorefresh
import config
import io

# Page configuration
st.set_page_config(
    page_title="Multi-Language Smart Agri Monitor",
    page_icon="🌾",
    layout="wide"
)

# 1️⃣ REAL-TIME AUTO REFRESH (Every 10 seconds)
count = st_autorefresh(interval=10000, limit=None, key="framer_refresh")

# Load model and features
@st.cache_resource
def load_model():
    model = joblib.load('model.pkl')
    features = joblib.load('features.pkl')
    return model, features

model, features = load_model()

# --- 2️⃣ TRANSLATION SYSTEM ---
translations = {
    "English": {
        "title": "🌾 Multi-Crop Monitor & AI Advisor",
        "lang_select": "Select Language",
        "crop_select": "🌱 Select Your Crop:",
        "last_sync": "Last Sync",
        "refresh_rate": "Refresh Rate",
        "live_data": "📊 Live Sensor Data",
        "temp": "Temperature",
        "humidity": "Humidity",
        "moisture": "Soil Moisture",
        "nutrients": "🧪 Nutrient Levels",
        "nitrogen": "Nitrogen (N)",
        "phosphorus": "Phosphorus (P)",
        "potassium": "Potassium (K)",
        "low": "🔴 Low",
        "moderate": "🟡 Moderate",
        "good": "🟢 Good",
        "ai_advisor": "🤖 AI Advisory System",
        "confidence": "AI Confidence",
        "ideal_ranges": "Ideal Ranges",
        "reason": "Reason",
        "action": "Action",
        "analytics": "📈 Crop Analytics",
        "export": "📥 Export Data",
        "download_btn": "📥 Download Records (CSV)",
        "pump_on": "Turn ON irrigation pump",
        "pump_off": "Turn OFF irrigation pump",
        "add_n": "Add Nitrogen",
        "add_p": "Add Phosphorus",
        "add_k": "Add Potassium",
        "no_action": "No Action Needed",
        "urea_name": "Urea",
        "dap_name": "DAP",
        "mop_name": "MOP",
        "urea": "Apply **Urea fertilizer** (46% Nitrogen).",
        "dap": "Apply **DAP fertilizer** (18-46-0).",
        "mop": "Apply **MOP fertilizer** (0-0-60).",
        "wait": "Maintain current monitoring schedule.",
        "moisture_low_msg": "Soil moisture is below the minimum threshold.",
        "moisture_high_msg": "Soil moisture exceeds the healthy limit.",
        "nutrient_low_msg": "level is below optimal.",
        "optimal_msg": "All parameters are within the ideal range.",
        "fert_qty_header": "📦 Fertilizer Quantity Recommendation",
        "current_val": "Current",
        "ideal_min": "Ideal Minimum",
        "deficit_label": "Deficit",
        "recommended_fert": "Recommended Fertilizer",
        "apply_approx": "Apply approximately",
        "per_acre": "kg per acre",
        "fert_explanation": "Urea contains 46% Nitrogen, DAP contains 46% Phosphorus, and MOP contains 60% Potassium. This amount compensates the nutrient deficiency.",
        "no_fert_req": "No fertilizer required. Nutrient levels are within optimal range.",
        "disclaimer": "Note: This is an estimated recommendation based on sensor data. Final fertilizer application should follow soil testing and agricultural expert advice."
    },
    "Hindi": {
        "title": "🌾 मल्टी-क्रॉप मॉनिटर और एआई सलाहकार",
        "lang_select": "भाषा चुनें",
        "crop_select": "🌱 अपनी फसल चुनें:",
        "last_sync": "पिछला सिंक",
        "refresh_rate": "रिफ्रेश दर",
        "live_data": "📊 लाइव सेंसर डेटा",
        "temp": "तापमान",
        "humidity": "नमी (Humidity)",
        "moisture": "मिट्टी की नमी",
        "nutrients": "🧪 पोषक तत्व स्तर",
        "nitrogen": "नाइट्रोजन (N)",
        "phosphorus": "फास्फोरस (P)",
        "potassium": "पोटेशियम (K)",
        "low": "🔴 कम",
        "moderate": "🟡 मध्यम",
        "good": "🟢 अच्छा",
        "ai_advisor": "🤖 एआई सलाहकार प्रणाली",
        "confidence": "एआई आत्मविश्वास",
        "ideal_ranges": "आदर्श सीमा",
        "reason": "कारण",
        "action": "कार्रवाई",
        "analytics": "📈 फसल विश्लेषण",
        "export": "📥 डेटा निर्यात करें",
        "download_btn": "📥 रिकॉर्ड डाउनलोड करें (CSV)",
        "pump_on": "सिंचाई पंप चालू करें",
        "pump_off": "सिंचाई पंप बंद करें",
        "add_n": "नाइट्रोजन डालें",
        "add_p": "फास्फोरस डालें",
        "add_k": "पोटेशियम डालें",
        "no_action": "किसी कार्रवाई की आवश्यकता नहीं",
        "urea_name": "यूरिया",
        "dap_name": "डीएपी",
        "mop_name": "एमओपी",
        "urea": "**यूरिया खाद** डालें (46% नाइट्रोजन)।",
        "dap": "**डीएपी (DAP) खाद** डालें (18-46-0)।",
        "mop": "**एमओपी (MOP) खाद** डालें (0-0-60)।",
        "wait": "वर्तमान निगरानी कार्यक्रम बनाए रखें।",
        "moisture_low_msg": "मिट्टी की नमी न्यूनतम सीमा से नीचे है।",
        "moisture_high_msg": "मिट्टी की नमी स्वस्थ सीमा से अधिक है।",
        "nutrient_low_msg": "स्तर इष्टतम से नीचे है।",
        "optimal_msg": "सभी पैरामीटर आदर्श सीमा के भीतर हैं।",
        "fert_qty_header": "📦 उर्वरक मात्रा अनुशंसा",
        "current_val": "वर्तमान",
        "ideal_min": "आदर्श न्यूनतम",
        "deficit_label": "कमी",
        "recommended_fert": "अनुशंसित उर्वरक",
        "apply_approx": "लगभग लागू करें",
        "per_acre": "किलोग्राम प्रति एकड़",
        "fert_explanation": "यूरिया में 46% नाइट्रोजन, डीएपी में 46% फास्फोरस होता है और एमओपी में 60% पोटेशियम होता है। यह मात्रा पोषक तत्वों की कमी को पूरा करती है।",
        "no_fert_req": "किसी उर्वरक की आवश्यकता नहीं है। पोषक तत्व स्तर इष्टतम सीमा के भीतर हैं।",
        "disclaimer": "नोट: यह सेंसर डेटा के आधार पर एक अनुमानित अनुशंसा है। अंतिम उर्वरक आवेदन मिट्टी परीक्षण और कृषि विशेषज्ञ की सलाह के अनुसार होना चाहिए।"
    },
    "Marathi": {
        "title": "🌾 मल्टी-क्रॉप मॉनिटर आणि एआय सल्लागार",
        "lang_select": "भाषा निवडा",
        "crop_select": "🌱 तुमचे पीक निवडा:",
        "last_sync": "अंतिम सिंक",
        "refresh_rate": "रिफ्रेश दर",
        "live_data": "📊 लाइव्ह सेन्सर डेटा",
        "temp": "तापमान",
        "humidity": "आर्द्रता (Humidity)",
        "moisture": "जमिनीतील ओलावा",
        "nutrients": "🧪 पोषक तत्वांची पातळी",
        "nitrogen": "नायट्रोजन (N)",
        "phosphorus": "फॉस्फरस (P)",
        "potassium": "पोटॅशियम (K)",
        "low": "🔴 कमी",
        "moderate": "🟡 मध्यम",
        "good": "🟢 चांगले",
        "ai_advisor": "🤖 एआय सल्लागार प्रणाली",
        "confidence": "एआय आत्मविश्वास",
        "ideal_ranges": "आदर्श श्रेणी",
        "reason": "कारण",
        "action": "कृती",
        "analytics": "📈 पीक विश्लेषण",
        "export": "📥 डेटा एक्सपोर्ट करा",
        "download_btn": "📥 रेकॉर्ड डाउनलोड करा (CSV)",
        "pump_on": "पाणी पंप सुरू करा",
        "pump_off": "पाणी पंप बंद करा",
        "add_n": "नायट्रोजन वापरा",
        "add_p": "फॉस्फरस वापरा",
        "add_k": "पोटॅशियम वापरा",
        "no_action": "काहीही करण्याची गरज नाही",
        "urea_name": "युरिया",
        "dap_name": "डीएपी",
        "mop_name": "एमओपी",
        "urea": "**युरिया खत** वापरा (46% नायट्रोजन).",
        "dap": "**डीएपी (DAP) खत** वापरा (18-46-0).",
        "mop": "**एमओपी (MOP) खत** वापरा (0-0-60).",
        "wait": "सध्याचे निरीक्षण सुरू ठेवा.",
        "moisture_low_msg": "जमिनीतील ओलावा किमान मर्यादेपेक्षा कमी आहे.",
        "moisture_high_msg": "जमिनीतील ओलावा निरोगी मर्यादेपेक्षा जास्त आहे.",
        "nutrient_low_msg": "पातळी इष्टतम मर्यादेपेक्षा कमी आहे.",
        "optimal_msg": "सर्व घटक आदर्श मर्यादेत आहेत.",
        "fert_qty_header": "📦 खताची मात्रा शिफारस",
        "current_val": "चालू",
        "ideal_min": "आदर्श किमान",
        "deficit_label": "तुटवडा",
        "recommended_fert": "शिफारस केलेले खत",
        "apply_approx": "अंदाजे वापरा",
        "per_acre": "किलो प्रति एकर",
        "fert_explanation": "युरियामध्ये 46% नायट्रोजन, डीएपीमध्ये 46% फॉस्फरस असते आणि एमओपीमध्ये 60% पोटॅशियम असते. ही मात्रा पोषक तत्वांची कमतरता भरून काढते.",
        "no_fert_req": "कोणत्याही खताची गरज नाही. पोषक तत्वांची पातळी आदर्श मर्यादेत आहे।",
        "disclaimer": "टीप: सेन्सर डेटावर आधारित ही एक अंदाजित शिफारस आहे. अंतिम खत वापर माती परीक्षण आणि कृषी तज्ञांच्या सल्ल्यानुसार असावा।"
    }
}

# --- CROP THRESHOLDS ---
CROP_THRESHOLDS = {
    'Cotton': {'moisture': (40, 70), 'n': (50, 80), 'p': (40, 60), 'k': (50, 70)},
    'Sugarcane': {'moisture': (60, 85), 'n': (60, 100), 'p': (40, 60), 'k': (60, 90)},
    'Soybean': {'moisture': (45, 70), 'n': (30, 50), 'p': (40, 60), 'k': (40, 60)},
    'Pulses (Tur/Gram/Moong)': {'moisture': (35, 60), 'n': (25, 45), 'p': (40, 60), 'k': (35, 55)}
}

# --- Helper Functions ---

def fetch_thingspeak_data(results=1):
    if config.CHANNEL_ID == "YOUR_CHANNEL_ID" or config.CHANNEL_ID == "":
        return None
    url = f"https://api.thingspeak.com/channels/{config.CHANNEL_ID}/feeds.json?api_key={config.READ_API_KEY}&results={results}"
    try:
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            data = response.json()
            if data['feeds']:
                df_list = []
                for feed in data['feeds']:
                    row = {}
                    row['Time'] = feed.get('created_at')
                    for field, sensor_name in config.FIELD_MAP.items():
                        val = feed.get(field)
                        row[sensor_name] = float(val) if val is not None else 0.0
                    df_list.append(row)
                return pd.DataFrame(df_list)
    except Exception as e:
        st.error(f"Error fetching data: {e}")
    return None

def get_mock_history(rows=50):
    data = []
    for i in range(rows):
        data.append({
            'Time': datetime.now().strftime("%H:%M:%S"),
            'Temperature': np.random.uniform(20, 35),
            'Humidity': np.random.uniform(40, 80),
            'Soil_Moisture': np.random.uniform(15, 85),
            'Nitrogen': np.random.uniform(20, 90),
            'Phosphorus': np.random.uniform(20, 90),
            'Potassium': np.random.uniform(20, 90)
        })
    return pd.DataFrame(data)

def get_status_label(value, lang_dict):
    if value < 40: return lang_dict["low"], "#ffcdd2"
    elif 40 <= value <= 60: return lang_dict["moderate"], "#fff9c4"
    else: return lang_dict["good"], "#c8e6c9"

# --- Main Dashboard UI ---

# 1️⃣ LANGUAGE & CROP SELECTORS
top_col1, top_col2 = st.columns(2)
with top_col1:
    selected_lang = st.selectbox("🌐 Select Language / भाषा निवडा", list(translations.keys()))
    t = translations[selected_lang] # Shortcut for translations dictionary

with top_col2:
    selected_crop = st.selectbox(t["crop_select"], list(CROP_THRESHOLDS.keys()))
    thresholds = CROP_THRESHOLDS[selected_crop]

# Data Acquisition
if config.CHANNEL_ID == "3271972":
    history_df = fetch_thingspeak_data(results=50)
    if history_df is None:
        history_df = get_mock_history(50)
        st.sidebar.warning("Using Mock Data")
        data_time = datetime.now()
    else:
        st.sidebar.success(f"Connected to ThingSpeak")
        # Get the actual timestamp from the ThingSpeak record
        raw_time = history_df.iloc[-1]['Time']
        data_time = pd.to_datetime(raw_time).tz_convert('Asia/Kolkata')
else:
    history_df = get_mock_history(50)
    st.sidebar.warning("Mock Data Mode")
    data_time = datetime.now()

current_data = history_df.iloc[-1]

st.title(t["title"])
# Show both Dashboard Refresh and Source Data Refresh
st.markdown(f"**{t['last_sync']} (Dashboard):** {datetime.now().strftime('%H:%M:%S')} | **Raw Data Time:** {data_time.strftime('%H:%M:%S')} | **{t['refresh_rate']}:** 10s")
st.markdown("---")

# --- SECTION 1: LIVE SENSOR DATA ---
st.subheader(t["live_data"])
m_col1, m_col2, m_col3 = st.columns(3)
m_col1.metric(t["temp"], f"{current_data['Temperature']:.1f} °C")
m_col2.metric(t["humidity"], f"{current_data['Humidity']:.1f} %")
m_col3.metric(t["moisture"], f"{current_data['Soil_Moisture']:.1f} %")

# --- SECTION 2: NUTRIENT STATUS ---
st.markdown("---")
st.subheader(t["nutrients"])
n_col, p_col, k_col = st.columns(3)

n_stat, n_c = get_status_label(current_data['Nitrogen'], t)
n_col.markdown(f'<div style="background-color: {n_c}; padding: 15px; border-radius: 10px; border: 1px solid #ddd; text-align: center;"><strong>{t["nitrogen"]}</strong><br><span style="font-size: 24px; font-weight: bold;">{current_data["Nitrogen"]:.1f}%</span><br>{n_stat}</div>', unsafe_allow_html=True)

p_stat, p_c = get_status_label(current_data['Phosphorus'], t)
p_col.markdown(f'<div style="background-color: {p_c}; padding: 15px; border-radius: 10px; border: 1px solid #ddd; text-align: center;"><strong>{t["phosphorus"]}</strong><br><span style="font-size: 24px; font-weight: bold;">{current_data["Phosphorus"]:.1f}%</span><br>{p_stat}</div>', unsafe_allow_html=True)

k_stat, k_c = get_status_label(current_data['Potassium'], t)
k_col.markdown(f'<div style="background-color: {k_c}; padding: 15px; border-radius: 10px; border: 1px solid #ddd; text-align: center;"><strong>{t["potassium"]}</strong><br><span style="font-size: 24px; font-weight: bold;">{current_data["Potassium"]:.1f}%</span><br>{k_stat}</div>', unsafe_allow_html=True)

# --- SECTION 3: AI ADVISORY CARD (MULTI-LANGUAGE) ---
st.markdown("---")
st.subheader(f"{t['ai_advisor']} ({selected_crop})")

input_features = ['Temperature', 'Humidity', 'Soil_Moisture', 'Nitrogen', 'Phosphorus', 'Potassium']
input_df = pd.DataFrame([current_data[input_features]])
prediction_raw = model.predict(input_df)[0]
confidence = np.max(model.predict_proba(input_df)) * 100

# Logic to determine translated Recommendation & Explanation
rec_key = "no_action"
expl_msg = t["optimal_msg"]
act_msg = t["wait"]
c_bg = "#e8f5e9"; b_c = "#4caf50"; icon = "🌾"

if current_data['Soil_Moisture'] < thresholds['moisture'][0]:
    rec_key = "pump_on"; expl_msg = t["moisture_low_msg"]
    act_msg = t["pump_on"]; c_bg = "#e3f2fd"; b_c = "#2196f3"; icon = "💧"
elif current_data['Soil_Moisture'] > thresholds['moisture'][1]:
    rec_key = "pump_off"; expl_msg = t["moisture_high_msg"]
    act_msg = t["pump_off"]; c_bg = "#eeeeee"; b_c = "#9e9e9e"; icon = "⏹️"
elif current_data['Nitrogen'] < thresholds['n'][0]:
    rec_key = "add_n"; expl_msg = f"{t['nitrogen']} {t['nutrient_low_msg']}"
    act_msg = t["urea"]; c_bg = "#fff9c4"; b_c = "#fbc02d"; icon = "🧪"
elif current_data['Phosphorus'] < thresholds['p'][0]:
    rec_key = "add_p"; expl_msg = f"{t['phosphorus']} {t['nutrient_low_msg']}"
    act_msg = t["dap"]; c_bg = "#fff9c4"; b_c = "#fbc02d"; icon = "🧪"
elif current_data['Potassium'] < thresholds['k'][0]:
    rec_key = "add_k"; expl_msg = f"{t['potassium']} {t['nutrient_low_msg']}"
    act_msg = t["mop"]; c_bg = "#fff9c4"; b_c = "#fbc02d"; icon = "🧪"

st.markdown(f"""
    <div style="background-color: {c_bg}; padding: 30px; border-radius: 15px; border-left: 10px solid {b_c}; box-shadow: 2px 2px 10px rgba(0,0,0,0.1);">
        <h1 style="text-align: center; color: #1a237e; margin-top: 0;">{icon} {t[rec_key].upper()}</h1>
        <hr style="border-top: 1px solid {b_c}; margin: 20px 0;">
        <div style="display: flex; justify-content: space-around; flex-wrap: wrap; color: #2c3e50;">
            <div style="text-align: center; flex: 1; min-width: 150px;">
                <p style="color: #555; margin-bottom: 5px; font-weight: bold;">{t['confidence']}</p>
                <h2 style="color: {b_c}; margin: 0;">{confidence:.1f}%</h2>
            </div>
            <div style="flex: 2; padding: 0 20px; min-width: 300px; color: #2c3e50;">
                <p style="margin-bottom: 10px;"><strong style="color: #333;">{t['ideal_ranges']} ({selected_crop}):</strong><br> 
                   Moisture: {thresholds['moisture'][0]}-{thresholds['moisture'][1]}% | NPK: {thresholds['n'][0]}/{thresholds['p'][0]}/{thresholds['k'][0]} min</p>
                <p style="margin-bottom: 10px;"><strong style="color: #333;">{t['reason']}:</strong><br> {expl_msg}</p>
                <p style="font-size: 1.1em;"><strong style="color: #1b5e20;">{t['action']}:</strong><br> {act_msg}</p>
            </div>
        </div>
    </div>
""", unsafe_allow_html=True)

# --- 📦 NEW SECTION: FERTILIZER QUANTITY RECOMMENDATION ---
st.markdown("---")
st.subheader(t["fert_qty_header"])

# Calculation Logic
n_deficit = max(0, thresholds['n'][0] - current_data['Nitrogen'])
p_deficit = max(0, thresholds['p'][0] - current_data['Phosphorus'])
k_deficit = max(0, thresholds['k'][0] - current_data['Potassium'])

if n_deficit > 0 or p_deficit > 0 or k_deficit > 0:
    q_col1, q_col2, q_col3 = st.columns(3)
    
    if n_deficit > 0:
        urea_qty = round(n_deficit / 0.46)
        with q_col1:
            st.markdown(f"""
            <div style="background-color: #fffde7; padding: 20px; border-radius: 12px; border: 1px solid #fbc02d; color: #2c3e50; min-height: 180px;">
                <h4 style="margin: 0; color: #d32f2f;">{t['nitrogen']}</h4>
                <p style="margin: 5px 0;">{t['current_val']}: <b>{current_data['Nitrogen']:.1f}</b></p>
                <p style="margin: 5px 0;">{t['ideal_min']}: <b>{thresholds['n'][0]}</b></p>
                <p style="margin: 5px 0; color: #d84315;">{t['deficit_label']}: <b>{n_deficit:.1f}</b></p>
                <hr style="border-top: 1px solid #fbc02d; margin: 10px 0;">
                <p style="margin: 0; font-size: 1.1em;">{t['recommended_fert']}:<br>
                <span style="color: #1b5e20;"><b>{t['apply_approx']} {urea_qty} {t['per_acre']} {t['urea_name']}</b></span></p>
            </div>
            """, unsafe_allow_html=True)
            
    if p_deficit > 0:
        dap_qty = round(p_deficit / 0.46)
        with q_col2:
            st.markdown(f"""
            <div style="background-color: #f1f8e9; padding: 20px; border-radius: 12px; border: 1px solid #4caf50; color: #2c3e50; min-height: 180px;">
                <h4 style="margin: 0; color: #2e7d32;">{t['phosphorus']}</h4>
                <p style="margin: 5px 0;">{t['current_val']}: <b>{current_data['Phosphorus']:.1f}</b></p>
                <p style="margin: 5px 0;">{t['ideal_min']}: <b>{thresholds['p'][0]}</b></p>
                <p style="margin: 5px 0; color: #d84315;">{t['deficit_label']}: <b>{p_deficit:.1f}</b></p>
                <hr style="border-top: 1px solid #4caf50; margin: 10px 0;">
                <p style="margin: 0; font-size: 1.1em;">{t['recommended_fert']}:<br>
                <span style="color: #1b5e20;"><b>{t['apply_approx']} {dap_qty} {t['per_acre']} {t['dap_name']}</b></span></p>
            </div>
            """, unsafe_allow_html=True)
            
    if k_deficit > 0:
        mop_qty = round(k_deficit / 0.60)
        with q_col3:
            st.markdown(f"""
            <div style="background-color: #e3f2fd; padding: 20px; border-radius: 12px; border: 1px solid #2196f3; color: #2c3e50; min-height: 180px;">
                <h4 style="margin: 0; color: #1565c0;">{t['potassium']}</h4>
                <p style="margin: 5px 0;">{t['current_val']}: <b>{current_data['Potassium']:.1f}</b></p>
                <p style="margin: 5px 0;">{t['ideal_min']}: <b>{thresholds['k'][0]}</b></p>
                <p style="margin: 5px 0; color: #d84315;">{t['deficit_label']}: <b>{k_deficit:.1f}</b></p>
                <hr style="border-top: 1px solid #2196f3; margin: 10px 0;">
                <p style="margin: 0; font-size: 1.1em;">{t['recommended_fert']}:<br>
                <span style="color: #1b5e20;"><b>{t['apply_approx']} {mop_qty} {t['per_acre']} {t['mop_name']}</b></span></p>
            </div>
            """, unsafe_allow_html=True)
            
    st.info(f"💡 {t['fert_explanation']}")
else:
    st.success(t["no_fert_req"])

st.caption(f"⚠️ {t['disclaimer']}")

# --- SECTION 4: GRAPHS ---
st.markdown("---")
st.subheader(f"{t['analytics']} ({selected_crop})")
g_col1, g_col2 = st.columns(2)
with g_col1:
    st.write(f"**{t['moisture']} (%)**")
    st.line_chart(history_df.set_index('Time')['Soil_Moisture'])
with g_col2:
    st.write(f"**{t['nutrients']} (N-P-K)**")
    st.line_chart(history_df.set_index('Time')[['Nitrogen', 'Phosphorus', 'Potassium']])

# --- SECTION 5: DOWNLOAD DATA ---
st.markdown("---")
st.subheader(t["export"])
csv = history_df.to_csv(index=False).encode('utf-8')
st.download_button(t["download_btn"], csv, "agri_data.csv", "text/csv")

st.sidebar.markdown("---")
st.sidebar.write(f"Language: {selected_lang}")
st.sidebar.write(f"Crop: {selected_crop}")
st.sidebar.caption("App Version: 4.1 (Fertilizer Quantity)")
