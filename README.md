# ✈️ Let's Travel — AI-Powered Trip Planner (Demo)

> **⚠️ Demo Notice:** This application is a functional prototype/demo built for portfolio and educational purposes. While the **AI Landmark Discovery & Itinerary Generation** runs live via the Google Gemini API, the **Flight & Hotel Search** modules currently operate on **simulated mock data** to ensure uninterrupted demo availability without exhausting third-party paid API quotas. However, the complete REST API integration and JSON parsing pipeline for live flight data are fully implemented in the codebase.

**Let's Travel** is an end-to-end travel planning web application built with **Python**, **Streamlit**, and the **Google Gemini API**. It demonstrates how generative AI can be combined with structured travel data pipelines to curate personalized, day-by-day travel itineraries.

🔗 **Live Demo:** [https://lets-travel44.streamlit.app](https://lets-travel44.streamlit.app)

---

## 🎯 Key Features

* **Live AI Destination Discovery:** Uses Google Gemini (`gemini-1.5-flash`) to dynamically generate tailored landmark and activity recommendations based on the selected city.
* **Flight & Hotel Aggregation Pipeline (Demo Mode):** Features a complete API integration and data-cleaning architecture (`flight_service.py`) designed for Google Flights (RapidAPI), currently serving realistic mock flight datasets for seamless demo testing.
* **Interactive Itinerary Customization:** Enables users to hand-pick preferred destinations from AI-generated lists via batched forms.
* **Automated Day-by-Day Route Generation:** Synthesizes selected flights, accommodations, and landmarks into a structured daily travel schedule.

---

## 🛠️ Tech Stack & Architecture

* **Frontend & State Management:** Python, Streamlit (`st.session_state`, `st.form`)
* **Generative AI Engine:** Google Generative AI SDK (`gemini-1.5-flash`)
* **External Data & APIs:** RESTful APIs via `requests` (RapidAPI Google Flights schema + Mock Data Fallback)
* **Environment & Security:** `python-dotenv`, Streamlit Cloud Secrets

---

## 🧠 Engineering Highlights & Challenges Solved

1. **API Quota Optimization & State Caching:** 
   * *Challenge:* Streamlit's stateless execution model re-runs the entire script on every widget interaction, causing redundant LLM calls that rapidly exhausted free-tier rate limits (`ResourceExhausted`).
   * *Solution:* Implemented a stateful caching barrier using `st.session_state` combined with `st.form` batching, ensuring LLM prompts execute only once per unique city query.
2. **Decoupled Data Pipeline (Mock vs. Live API Ready):** 
   * *Challenge:* Third-party flight APIs impose strict monthly request limits on free tiers, risking broken demos for recruiters or reviewers.
   * *Solution:* Designed `search_flights` and `filter_flights` with an interchangeable schema. The app serves structured mock flight data by default for zero-downtime demos, while keeping the live RapidAPI request and nested JSON sanitization logic ready to toggle on.
3. **Environment-Agnostic Secret Management:** 
   * Configured seamless fallback between local `.env` files and Streamlit Cloud Secrets to keep API credentials secure.

---

## 🚀 Local Setup & Installation

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/keklike/lets-travel.git](https://github.com/keklike/lets-travel.git)
   cd lets-travel
