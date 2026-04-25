# 🌱 Smart Crop Advisory System

An **AI-powered, web-based platform** specifically designed for small and marginal farmers. It provides localized crop recommendations, accurate disease detection, live market trends, and real-time weather alerts—all accessible in multiple regional languages.

## ✨ Features

- **🌾 AI Crop Planning:** Get data-driven recommendations on what to plant based on soil type, season, and weather.
- **🔍 Disease Detection:** Upload photos of your crops for instant, AI-driven disease identification and treatment advice.
- **📈 Market Trends:** Track live market prices and trends to get the best value for your produce.
- **🌤️ Real-time Weather:** Accurate weather forecasting and soil moisture tracking for optimal irrigation.
- **🤖 Multilingual AI Assistant:** Chat with our farming assistant in your native language.
- **🌐 Multilingual Support:** Fully localized in English, Hindi, Kannada, Tamil, and Telugu.

## 🛠️ Technology Stack

- **Backend:** Python, Flask
- **Frontend:** HTML5, CSS3, JavaScript, Bootstrap
- **Database:** SQLite
- **AI/ML Models:** TensorFlow, Scikit-Learn
- **Integrations:** OpenWeather API, OpenAI/Gemini (for intelligent chatbots)

## 🚀 Quick Start

Follow these steps to run the application locally:

### 1. Install Dependencies
Make sure you have Python installed, then run:
```bash
pip install -r requirements.txt
```

### 2. Environment Setup
Rename `.env.example` to `.env` and add your API keys:
```bash
cp .env.example .env
```
*(You will need an OpenWeather API key and an OpenAI API key for full functionality).*

### 3. Start the Server
```bash
python app.py
```

### 4. Access the Platform
Open your web browser and navigate to:
```
http://localhost:5000
```

## 🔐 Default Login Credentials
For testing purposes, you can use the following admin account:
- **Username:** admin
- **Password:** admin123
