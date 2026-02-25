# 🌾 Smart Multi-Crop Monitor & AI Advisor (v4.0)

A sophisticated academic prototype that provides real-time monitoring and AI-driven agricultural advisory for multiple crops in multiple languages.

## 🚀 Key Features

- **Real-time IoT Integration**: Fetches live sensor data from ThingSpeak.
- **Multi-Crop Support**: Specialized logic and thresholds for **Cotton, Sugarcane, Soybean, and Pulses**.
- **Multi-Language Interface**: Full dashboard support for **English, Hindi, and Marathi**.
- **Fertilizer Quantity Recommendation**: Calculates exact nutrient deficits and suggests fertilizer dosage (kg/acre) for Urea, DAP, and MOP.
- **AI Advisory System**:
    - Uses a **Decision Tree Classifier** for core predictions.
    - Displays **Confidence Scores** for every recommendation.
    - Provides **Step-by-step Explanations** and **Fertilizer Tips** (Urea, DAP, MOP).
- **Interactive Dashboard**:
    - **10-second Auto-Refresh** using `streamlit-autorefresh`.
    - **Historical Trend Graphs** for all 6 sensors (Temperature, Humidity, Soil Moisture, N, P, K).
    - **Nutrient Status Cards** with color-coded alerts (Red/Yellow/Green).
    - **Data Export**: One-click CSV download of historical records.

## 📁 Project Structure

- `app.py`: The heart of the system—the Streamlit multi-language/multi-crop dashboard.
- `train_model.py`: Script to generate synthetic data and train the AI model.
- `config.py`: IoT credentials and sensor mapping.
- `model.pkl`: The trained Decision Tree model.
- `features.pkl`: List of features for consistency.
- `requirements.txt`: Project dependencies.

## 🛠️ Setup & Installation

1.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

2.  **Generate AI Model**:
    ```bash
    python train_model.py
    ```

3.  **Configure ThingSpeak**:
    Update `CHANNEL_ID` and `READ_API_KEY` in `config.py`.

4.  **Launch Dashboard**:
    ```bash
    streamlit run app.py
    ```

## 🧪 AI Rule Logic (Base)
- **Soil Moisture**: Adjusted per crop (e.g., Sugarcane needs 60-85%, Cotton needs 40-70%).
- **Nutrients**: If Nitrogen/Phosphorus/Potassium falls below crop-specific minimums, specific fertilizers are recommended.

## 🌐 Languages Supported
- 🇬🇧 English
- 🇮🇳 Hindi (हिन्दी)
- 🇮🇳 Marathi (मराठी)

---
*Developed as an Academic Prototype for Smart Agriculture.*
