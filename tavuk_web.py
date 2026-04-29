import streamlit as st
import google.generativeai as genai

# --- Merthan Tech: TavukAI Web V4 Final ---
st.set_page_config(page_title="TavukAI Web", page_icon="🐔")

st.markdown("<style>.stApp {background-color: #0e1117;}</style>", unsafe_allow_html=True)
st.title("🐔 TavukAI - Merthan Tech")
st.write("Google ile kapıştık ama biz kazandık patron!")

# --- GÜVENLİ API AYARI ---
try:
    genai.configure(api_key=st.secrets["GOOGLE_API_KEY"])
except Exception as e:
    st.error("Secrets kutusuna GOOGLE_API_KEY eklemeyi unutma patron!")

# AKILLI MODEL BULUCU (404 SAVAR)
@st.cache_resource
def model_hazırla():
    try:
        # Mevcut modelleri listele ve en iyisini seç
        models = [m.name for m in genai.list_models() if 'generateContent' in m.supported_generation_methods]
        # Eğer gemini-1.5-flash varsa onu seç, yoksa listedeki ilk çalışanı al
        secilen = next((m for m in models if 'gemini-1.5-flash' in m), models[0])
        return genai.GenerativeModel(secilen)
    except Exception as e:
        # Hiçbir şey bulamazsa manuel olarak en garanti olanı dene
        return genai.GenerativeModel('gemini-pro')

model = model_hazırla()

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Gıdaklat patron..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        try:
            # TavukAI kişiliği
            response = model.generate_content(f"Sen TavukAI'sın, Merthan Tech yapımı bir yapay zekasın. Kısa cevap ver. Sonuna 'guk guk!' ekle. Soru: {prompt}")
            st.markdown(response.text)
            st.session_state.messages.append({"role": "assistant", "content": response.text})
        except Exception as e:
            st.error(f"Sistem ısındı, tekrar dene patron. Hata: {e}")
