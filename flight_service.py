# import os
# from dotenv import load_dotenv
# import requests
# load_dotenv()
# GOOGLE_FLIGHTS_API =os.getenv("GOOGLE_FLIGHTS_API")
#
#
# def search_flights(origin, destination, date):
#     # 1. Burada API'den uçuş bilgilerini çekeceğimiz bir fonksiyon yazdık.
#     # 2. Kalkış varış yeri ve tarih parametreleri ile çalışıyoruz.
#
#     url = "https://google-flights2.p.rapidapi.com/api/v1/searchFlights"
#
#     # 2. Doğru Parametreler (Senin kopyaladığın linkten çıkardıklarım)
#     querystring = {
#         "departure_id": origin,      # Örn: IST (Artık departure_id oldu)
#         "arrival_id": destination,   # Örn: ADB (Artık arrival_id oldu)
#         "outbound_date": date,       # Örn: 2025-02-01 (API genelde bunu ister)
#         "currency": "TRY",           # Paramızı Türk Lirası yaptık
#         "adults": "1",               # 1 Kişilik
#         "travel_class": "ECONOMY",   # Ekonomi sınıfı
#         "show_hidden": "1"           # Gizli uçuşları da göster
#     }
#
#     # 3. Kimlik Kartı
#     headers = {
#         "X-RapidAPI-Key": GOOGLE_FLIGHTS_API,
#         "X-RapidAPI-Host": "google-flights2.p.rapidapi.com"
#     }
#
#     response = requests.get(url, headers=headers, params=querystring)
#     return response.json()
#
# def filter_flights(raw_data):
#     # Gerekli veriyi buradan alıyoruz. Karbon emisyonu gibi şeylere ihtiyacımız
#     # olmadığı için onları burada salıyoruz.Gereklilerden bir liste hazırlıyoruz.
#     if not raw_data or "data" not in raw_data:
#         return []
#     flights_list=raw_data["data"]["itineraries"].get("topFlights",[])
#     cleaned_results=[]
#     for item in flights_list:
#         try:
#             price=item["price"]
#             segment = item["flights"][0]
#             airline = segment["airline"]
#             logo = item["airline_logo"]
#             duration = item["duration"]["text"]
#             dep_time = segment["departure_airport"]["time"].split(" ")[1]
#             arr_time = segment["arrival_airport"]["time"].split(" ")[1]
#             flight_info = {
#                 "airline": airline,
#                 "price": price,
#                 "logo": logo,
#                 "duration": duration,
#                 "time": f"{dep_time} - {arr_time}"
#             }
#
#             cleaned_results.append(flight_info)
#
#         except Exception as e:
#             # Bir uçuşta hata varsa program çökmesin, o uçuşu atlasın
#             print(f"Hata oluşan uçuş: {e}")
#             continue
#
#     return cleaned_results
#
#
# if __name__ == "__main__":
#     # ... (arama kodu aynı) ...
#     origin="IST"
#     destination="ADB"
#     going_date="2026-09-05"
#     return_date="2026-09-12"
#
#     print(f"🛫 GİDİŞ ARANIYOR: {origin} -> {destination} ({going_date})")
#     raw_going=search_flights(origin, destination, going_date)
#     cleaned_going = filter_flights(raw_going)
#
#     for flight in cleaned_going:
#         print(f"✈️ {flight['airline']} ({flight['duration']}) | {flight['time']} | {flight['price']} TL")
#
#     print(f"\n🛬 DÖNÜŞ ARANIYOR: {destination} -> {origin} ({return_date})")
#     raw_return=search_flights(destination,origin,return_date)
#     cleaned_return=filter_flights(raw_return)
#     for flight in cleaned_return:
#         print(f"✈️ {flight['airline']} | {flight['time']} | {flight['price']} TL")
#

def search_flights(origin, destination, date):
    # API kotası bittiği için burayı 'simülasyon' moduna aldık.
    # Bu veri, API'den gelen verinin temizlenmiş haliyle aynı formatta olmalı.

    print(f"Sistem: {origin} - {destination} arası uçuşlar (Sahte Veri) hazırlanıyor...")

    mock_data = [
        {
            "airline": "Türk Hava Yolları",
            "time": "08:00 - 09:30",
            "price": 1450,
            "flight_number": "TK2026"
        },
        {
            "airline": "Pegasus",
            "time": "13:15 - 14:45",
            "price": 980,
            "flight_number": "PC456"
        },
        {
            "airline": "SunExpress",
            "time": "18:30 - 20:00",
            "price": 1100,
            "flight_number": "SX789"
        },
        {
            "airline": "AJet",
            "time": "21:00 - 22:30",
            "price": 850,
            "flight_number": "AJ101"
        }
    ]

    return mock_data


def filter_flights(raw_data):
    # Zaten temiz veri döndürdüğümüz için filtreyi direkt pas geçebiliriz
    return raw_data
