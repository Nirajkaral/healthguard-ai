# 🩺 HealthGuard AI — Your Personal Health Assistant

A Streamlit-based AI web app that lets you chat with an AI doctor, upload medical reports, and predict your diabetes risk using Machine Learning.

---

## 🚀 Features

- 💬 **AI Health Chat** — Ask any health question, powered by Google Gemini
- 📄 **PDF Medical Report Upload** — Upload your report and get AI-based insights
- 📊 **Diabetes Risk Prediction** — Enter Age, BMI, Glucose, Blood Pressure → get Low/High Risk result
- 📥 **Download Report** — Save your chat history + prediction as a `.txt` file
- 🎨 **Theme Switcher** — Green & White or Red & White UI

---

## 🗂️ Project Structure

```
Halth_chatbot/
├── app.py                  # Main Streamlit app (all UI)
├── diabetes.csv            # Training dataset (768 rows)
├── .env                    # API keys (keep this secret!)
├── requirements.txt        # Python dependencies
├── assets/
│   └── logo.png            # App logo
├── models/
│   ├── train_model.py      # Train & save ML model
│   └── health_model.pkl    # Saved model (generated after training)
└── utils/
    ├── ai_chatbot.py       # Gemini AI chat helper
    ├── pdf_utils.py        # PDF text extraction
    ├── prediction.py       # Load model & predict
    └── styles.py           # CSS theme helper
```

---

## ⚙️ Setup & Installation

### Step 1 — Clone or download the project

```bash
cd Halth_chatbot
```

### Step 2 — Install all dependencies

```bash
pip install -r requirements.txt
pip install accelerate
```

### Step 3 — Add your API keys

Create a `.env` file in the root folder:

```
API_KEY=your_google_gemini_api_key_here
HUGGINGFACE_TOKEN=your_huggingface_token_here
```

> Get Gemini API key from: https://makersuite.google.com/app/apikey  
> Get HuggingFace token from: https://huggingface.co/settings/tokens

### Step 4 — Train the ML model (run once)

```bash
cd models
python train_model.py
cd ..
```

This creates `models/health_model.pkl`.

### Step 5 — Run the app

```bash
python -m streamlit run app.py
```

Open your browser at: **http://localhost:8501**

---

## 🧠 How to Use

| Feature | How |
|---|---|
| AI Chat | Type your health question in the chat box at the bottom |
| PDF Upload | Click Upload in the sidebar → select a PDF → then ask questions |
| Risk Prediction | Enter Age, BMI, Glucose, Blood Pressure → click **Predict Health Risk** |
| Download Report | Appears after prediction → click **Download My Report** |
| Change Theme | Select Green or Red from the sidebar |

---

## 📦 Dependencies

```
streamlit
google-generativeai
pymupdf
pandas
python-dotenv
scikit-learn
huggingface_hub
transformers
torch
joblib
accelerate
```

---

## 🤖 ML Model Details

- **Algorithm:** Random Forest Classifier
- **Dataset:** Pima Indians Diabetes Dataset (768 rows)
- **Features used:** Age, BMI, Glucose, BloodPressure
- **Output:** Low Risk / High Risk + Risk Score (%)

---

## ⚠️ Important Notes

- Never share your `.env` file publicly — it contains secret API keys
- Run `train_model.py` before starting the app for the first time
- The app requires an active internet connection for AI chat (Gemini API)
- PDF upload supports files up to 200MB

---

## 📄 License

This project is for educational and personal use only. Not a substitute for professional medical advice.