import os
from dotenv import load_dotenv
import requests
load_dotenv()


BOOKING_API=os.getenv("BOOKING_API")

def get_city_id(city):
    url="https://apidojo-booking-v1.p.rapidapi.com/locations/auto-complete?"
    querystring={"languagecode":"tr",
                 "text":city}
    headers={"x-rapidapi-host": "apidojo-booking-v1.p.rapidapi.com",
             "x-rapidapi-key": BOOKING_API  }
    response=requests.get(url=url,headers=headers,params=querystring)
    city_data=response.json()
    for item in city_data:
        if item.get("dest_type") == "city":
            return item.get("dest_id")  # Bingo! Numarayı bulduk, dön ve çık.
    return None


def find_hotels(dest_id,room_qty,arrival_date,departure_date,guest_qty):
    url="https://apidojo-booking-v1.p.rapidapi.com/properties/v2/list"

    querystring={
        "dest_ids":dest_id,
        "search_type":"city",
        "offset":0,
        "arrival_date":arrival_date,
        "departure_date":departure_date,
        "guest_qty":guest_qty,
        "room_qty": room_qty,
        "price_filter_currencycode": "TRY",
        "languagecode": "tr",
    }

    headers={"x-rapidapi-host": "apidojo-booking-v1.p.rapidapi.com",
             "x-rapidapi-key": BOOKING_API}

    response=requests.get(url=url,headers=headers,params=querystring)


    print("STATUS CODE:", response.status_code)
    print("RESPONSE TEXT:")
    print(response.text)

    return response.json()


def filter_hotels(raw_data):
    if not raw_data or "result" not in raw_data:
        print("⚠️ Hata: Otel verisi alınamadı veya liste boş.")
        return []

    clean_list=[]

    for hotel in raw_data["result"]:
        if hotel.get("type") != "property_card":
            continue
        try:
            name=hotel.get("hotel_name","İsimsiz ")
            point=hotel.get("review_score",0)
            photo=hotel.get("main_photo_url","")
            price_info = hotel.get("composite_price_breakdown", {}).get("gross_amount", {})
            price = price_info.get("amount_rounded", "Fiyat Yok")
            hotel_package = {
                "name": name,
                "score": point,
                "price": price,
                "image": photo
            }
            clean_list.append(hotel_package)


        except Exception as e:
            # Sessizce geçme, hatayı bağır!
            print(f"⚠️ Hata oluştu (Otel: {otel.get('hotel_name', 'Bilinmiyor')}): {e}")

            continue

    return clean_list


if __name__ == "__main__":
    print("📍 Şehir ID aranıyor...")
    city_id = get_city_id("Istanbul")

    if city_id:
        print(f"✅ Şehir Bulundu (ID: {city_id})")

        print("🏨 Oteller API'den çekiliyor...")
        # Ham veriyi al
        raw_data = find_hotels(
            dest_id=city_id,
            room_qty=1,
            arrival_date="2026-07-01",
            departure_date="2026-07-05",
            guest_qty=1
        )
        print(f"📦 API'den gelen ham veri sayısı: {len(raw_data.get('result', []))}")
        # Temizle
        print("🧹 Veriler ayıklanıyor...")
        vitrin = filter_hotels(raw_data)

        # Sonucu güzelce yazdır
        print(f"\n🎉 Toplam {len(vitrin)} otel bulundu!\n")

        # İlk 5 oteli örnek olarak gösterelim
        for otel in vitrin[:5]:
            print(f"🏨 {otel['name']}")
            print(f"⭐ Puan: {otel['score']}")
            print(f"💰 Fiyat: {otel['price']}")
            print("-" * 30)
