import streamlit as st
import google.generativeai as genai

# --- Merthan Tech: TavukAI Web V3.1 ---
st.set_page_config(page_title="TavukAI Web", page_icon="🐔")

st.markdown("<style>.stApp {background-color: #0e1117;}</style>", unsafe_allow_html=True)
st.title("🐔 TavukAI - Merthan Tech")
st.write("Sistem güncellendi, gıdaklamaya hazır!")

# --- GÜVENLİ API AYARI ---
try:
    genai.configure(api_key=st.secrets["GOOGLE_API_KEY"])
except Exception as e:
    st.error("Secrets kutusuna GOOGLE_API_KEY eklemeyi unutma patron!")

# YENİ MODEL AYARI (404 HATASINI ÇÖZEN KISIM)
@st.cache_resource
def model_getir():
    # Direkt en güncel ve hızlı modeli seçiyoruz
    return genai.GenerativeModel('gemini-1.5-flash')

model = model_getir()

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
            # TavukAI kişiliği ve guk guk kuralı
            response = model.generate_content(f"Sen TavukAI'sın, Merthan Tech yapımı bir yapay zekasın. Kısa ve öz cevap ver. Her cevabın sonuna 'guk guk!' ekle. Soru: {prompt}")
            st.markdown(response.text)
            st.session_state.messages.append({"role": "assistant", "content": response.text})
        except Exception as e:
            st.error(f"Google tarafında bir sıkıntı var ama hallederiz. Hata: {e}")
