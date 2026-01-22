import streamlit as st
import os
import datetime
from dotenv import load_dotenv
from streamlit import button
import flight_service as fs
import hotel_service as hs
import google.generativeai as genai
load_dotenv()
GEMINI_API = os.getenv("GEMINI_API")

# Gemini'yi bu anahtarla yapılandır (Hatanın çözümü burası!)
if GEMINI_API:
    genai.configure(api_key=GEMINI_API)
else:
    st.error("⚠️ GEMINI_API anahtarı bulunamadı! .env dosyanı kontrol et.")
ROOT = st.empty()

if "page" not in st.session_state:
    st.session_state.page = "home"

def home():
    st.title("Uçuş Bilgileri")

    origin = st.text_input("Nereden", "IST")
    destination = st.text_input("Nereye", "ADB")
    going_date = st.date_input("Gidiş", datetime.date.today())
    returning_date=st.date_input("Dönüş",datetime.date.today())

    if st.button("Onayla"):
        st.session_state.origin = origin
        st.session_state.destination = destination
        st.session_state.going_date = going_date
        st.session_state.returning_date=returning_date
        ROOT.empty()                 # 💣 HER ŞEY SİLİNİR
        st.session_state.page = "results"
        st.rerun()

def results():
    st.title("✈️ Uçuş Seçenekleri")

    # 1. ADIM: Hafıza Kontrolü (Arama bir kez yapılsın diye)
    if "gidis_uclari" not in st.session_state:
        with st.spinner("Uçuşlar aranıyor, lütfen bekleyin..."):
            # Gidiş Uçuşları (Origin -> Destination)
            g_raw = fs.search_flights(
                st.session_state.origin.upper(),
                st.session_state.destination.upper(),
                str(st.session_state.going_date)
            )

            st.session_state.gidis_uclari = fs.filter_flights(g_raw)

            # Dönüş Uçuşları (Destination -> Origin ve Dönüş Tarihi)
            d_raw = fs.search_flights(
                st.session_state.destination.upper(),
                st.session_state.origin.upper(),
                str(st.session_state.returning_date)
            )
            st.session_state.donus_uclari = fs.filter_flights(d_raw)

    # 2. ADIM: Veri Geldi mi Kontrolü
    if not st.session_state.gidis_uclari or not st.session_state.donus_uclari:
        st.error("❌ Aradığınız kriterlerde uçuş bulunamadı!")
        st.info(f"Aranan: {st.session_state.origin} ➔ {st.session_state.destination}")
        if st.button("Geri Dön ve Bilgileri Düzenle"):
            # Hafızayı temizleyip geri dönelim
            if "gidis_uclari" in st.session_state: del st.session_state.gidis_uclari
            st.session_state.page = "home"
            st.rerun()
    else:
        # 3. ADIM: Seçim Kutuları
        st.subheader("Gidiş Uçuşunu Seç")
        going_option = st.selectbox(
            "Uygun gidiş uçuşları:",
            options=st.session_state.gidis_uclari,
            format_func=lambda u: f"{u['airline']} | 🕒 {u['time']} | 💰 {u['price']} TL",
            key="going_select"
        )

        st.subheader("Dönüş Uçuşunu Seç")
        returning_option = st.selectbox(
            "Uygun dönüş uçuşları:",
            options=st.session_state.donus_uclari,
            format_func=lambda u: f"{u['airline']} | 🕒 {u['time']} | 💰 {u['price']} TL",
            key="returning_select"
        )

        # 4. ADIM: Onay ve Geçiş
        st.divider()
        if st.button("Uçuşları Onayla ve Otel Seçimine Geç 🏨", type="primary"):
            st.session_state.going_option = going_option
            st.session_state.returning_option = returning_option
            ROOT.empty()
            st.session_state.page = "hotel"
            st.rerun()


def hotel():
    st.title("🏨 Konaklama Seçimi")
    city = st.text_input("Hangi şehirde kalacaksın?", value="Istanbul")
    room = st.number_input("Kaç oda?", min_value=1, value=1, step=1)
    quest = st.number_input("Kaç kişi?", min_value=1, value=1, step=1)

    st.info("🔍 Sistem Kontrolü Yapılıyor...")

    if st.button("Otelleri Ara 🔍"):
        with st.spinner("Oteller taranıyor..."):
            st.session_state.city=city
            city_id = hs.get_city_id(city)
            raw_hotel_data = hs.find_hotels(
                dest_id=city_id,
                arrival_date=str(st.session_state.going_date),
                departure_date=str(st.session_state.returning_date),
                room_qty=room,
                guest_qty=quest
            )

            # 3. Listeyi temizle ve HAFIZAYA (Session State) kaydet
            # Bu adım çok kritik; otel listesi artık sayfa yenilense de kaybolmaz
            st.session_state.temp_hotel_list = hs.filter_hotels(raw_hotel_data)

    st.divider()

    if "temp_hotel_list" in st.session_state and st.session_state.temp_hotel_list:
        hotel_option = st.selectbox(
            "Lütfen bir otel seçin:",
            options=st.session_state.temp_hotel_list,
            format_func=lambda x: f"{x['name']} | ⭐ {x['score']} | 💰 {x['price']} TL"
        )

        if st.button("Gezilecek Yerlere Bakalım! 🚀"):
            st.session_state.hotel_option = hotel_option
            # Temizlik: Bir sonraki arama için eski listeyi istersen silebilirsin
            # del st.session_state.temp_hotel_list
            ROOT.empty()
            st.session_state.page = "ai"
            st.rerun()
    elif "temp_hotel_list" in st.session_state:
        st.warning("⚠️ Aranan kriterlerde otel bulunamadı.")


def ai():
    st.header("🏛️ Görülecek Yerler")

    # KOTA DOSTU KONTROL: Eğer hafızada zaten yerler varsa Gemini'yi bir daha çağırma!
    if "ai_raw_locations" not in st.session_state:
        with st.spinner("Rehber en iyi yerleri seçiyor..."):
            model = genai.GenerativeModel("gemini-2.5-flash-lite")
            prompt_yerler = f"""
            Sen {st.session_state.city} şehrini çok iyi bilen bir rehbersin.
            Mutlaka görülmesi gereken en az 10 yeri listele. Çok derin bir kültüre ve geçmişe sahipse gezilecek yerleri insiyatif alarak artırabilirsin.(Maximum 20 olacak şekilde.)
            KURAL: Yerlerin arasına sadece NOKTALI VİRGÜL (;) koy. Yerler dışında herhangi bir yazı veya herhangi bir cevap yazma.
            Sadece yerler ve ; istiyoruz.
            """
            response = model.generate_content(prompt_yerler)
            # Ham metni hafızaya kaydet
            st.session_state.ai_raw_locations = response.text

    # Hafızadaki metni parçalayıp listeye çeviriyoruz
    yerler_listesi = [y.strip() for y in st.session_state.ai_raw_locations.split(";") if y.strip()]

    selected_locations = st.multiselect(
        "Gezmek istediğiniz yerleri seçin:",
        options=yerler_listesi
    )

    # ÖNEMLİ: Burada response_yerler'i değil, kullanıcının SEÇTİĞİ listeyi kaydetmelisin
    if st.button("Seçimleri Onayla 🚀", key="ai_confirm"):
        if selected_locations:
            st.session_state.gezilecek_yerler = selected_locations
            st.session_state.page = "final"
            st.rerun()
        else:
            st.warning("Lütfen en az bir yer seçin!")


def final():
    st.title("✨ Tatil Planın Hazır!")

    # Gemini'nin rotayı çizmesi zaman alır, spinner burada şart
    with st.spinner("🤖 Rehberimiz seçtiğin yerleri ve uçuş saatlerini plana işliyor..."):
        model = genai.GenerativeModel("gemini-2.5-flash-lite")

        # Seçilen yerleri virgülle birleştirerek prompta ekliyoruz
        secilen_yerler_str = ", ".join(st.session_state.gezilecek_yerler)

        prompt_rota = f"""
        Şehir: {st.session_state.city}
        Otel: {st.session_state.hotel_option['name']}
        Seçilen Yerler: {secilen_yerler_str}
        Uçuşlar: {st.session_state.going_date} (Gidiş), {st.session_state.returning_date} (Dönüş), 

        GÖREV: Bu bilgilere dayanarak saat saat, ulaşım ve yemek önerili bir rota oluştur. Kalınacak süre de gidiş ile dönüş arasında kalan vakit.
        """

        response_rota = model.generate_content(prompt_rota)

    # Sonucu ekrana bas
    st.markdown(response_rota.text)

    if st.button("Ana Sayfaya Dön 🏠"):
        # Yeni bir arama için temizlik yapıp dönüyoruz
        for key in ["ai_raw_locations", "search_results", "temp_hotel_list"]:
            if key in st.session_state: del st.session_state[key]
        st.session_state.page = "home"
        st.rerun()

with ROOT.container():
    if st.session_state.page == "home":
        home()
    elif st.session_state.page=="results":
        results()
    elif st.session_state.page=="hotel":
        hotel()
    elif st.session_state.page=="ai":
        ai()
    elif st.session_state.page=="final":
        final()



