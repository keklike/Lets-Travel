import os
import requests
import streamlit as st
from dotenv import load_dotenv

load_dotenv()

# Hem yerel (.env) hem de Streamlit Cloud (Secrets) ortamından API anahtarını güvenli çeker
GOOGLE_FLIGHTS_API = os.getenv("GOOGLE_FLIGHTS_API") or st.secrets.get("GOOGLE_FLIGHTS_API")

def search_flights(origin, destination, date):
    url = "https://google-flights2.p.rapidapi.com/api/v1/searchFlights"

    querystring = {
        "departure_id": origin,      # Örn: IST
        "arrival_id": destination,   # Örn: ADB
        "outbound_date": date,       # Örn: 2026-09-05
        "currency": "TRY",           # Para birimi
        "adults": "1",               # Kişi sayısı
        "travel_class": "ECONOMY",   # Ekonomi sınıfı
        "show_hidden": "1"           # Gizli uçuşları da göster
    }

    headers = {
        "X-RapidAPI-Key": GOOGLE_FLIGHTS_API,
        "X-RapidAPI-Host": "google-flights2.p.rapidapi.com"
    }

    try:
        response = requests.get(url, headers=headers, params=querystring)
        return response.json()
    except Exception as e:
        print(f"API Bağlantı Hatası: {e}")
        return {}

def filter_flights(raw_data):
    if not raw_data or "data" not in raw_data:
        return []
        
    flights_list = raw_data["data"].get("itineraries", {}).get("topFlights", [])
    cleaned_results = []
    
    for item in flights_list:
        try:
            price = item["price"]
            segment = item["flights"][0]
            airline = segment["airline"]
            logo = item.get("airline_logo", "")
            duration = item["duration"]["text"]
            dep_time = segment["departure_airport"]["time"].split(" ")[1]
            arr_time = segment["arrival_airport"]["time"].split(" ")[1]
            
            flight_info = {
                "airline": airline,
                "price": price,
                "logo": logo,
                "duration": duration,
                "time": f"{dep_time} - {arr_time}"
            }
            cleaned_results.append(flight_info)

        except Exception as e:
            print(f"Hata oluşan uçuş atlandı: {e}")
            continue

    return cleaned_results

# Sadece bu dosyayı tek başına test etmek istediğinde çalışır
if __name__ == "__main__":
    origin = "IST"
    destination = "ADB"
    going_date = "2026-12-15"
    
    print(f"🛫 GİDİŞ ARANIYOR: {origin} -> {destination} ({going_date})")
    raw_going = search_flights(origin, destination, going_date)
    cleaned_going = filter_flights(raw_going)
    
    for flight in cleaned_going:
        print(f"✈️ {flight['airline']} ({flight['duration']}) | {flight['time']} | {flight['price']} TL")
