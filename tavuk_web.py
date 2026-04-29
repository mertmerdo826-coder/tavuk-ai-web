import streamlit as st
import google.generativeai as genai

# --- Merthan Tech: TavukAI Web V3 Sarsılmaz ---
st.set_page_config(page_title="TavukAI Web", page_icon="🐔")

st.markdown("<style>.stApp {background-color: #0e1117;}</style>", unsafe_allow_html=True)
st.title("🐔 TavukAI - Merthan Tech")
st.write("Sistem çevrimiçi, patron emrinde!")

# --- GÜVENLİ API AYARI (SECRETS) ---
try:
    # Anahtarı gizli kasadan alıyoruz
    genai.configure(api_key=st.secrets["GOOGLE_API_KEY"])
except Exception as e:
    st.error("Hata: API Anahtarı bulunamadı! Lütfen Streamlit Secrets kısmına GOOGLE_API_KEY ekle.")

# OTOMATİK MODEL BULUCU (404 SAVAR)
@st.cache_resource
def model_getir():
    try:
        # Önce sistemdeki modelleri tara
        for m in genai.list_models():
            if 'generateContent' in m.supported_generation_methods:
                if 'flash' in m.name:
                    return genai.GenerativeModel(m.name)
        return genai.GenerativeModel('gemini-pro')
    except:
        return genai.GenerativeModel('gemini-pro')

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
            # TavukAI kişiliği
            full_prompt = f"Sen TavukAI'sın. Merthan Tech yapımıdır. Tavuk gibi davranma ama her cevabın sonuna guk guk ekle. Kısa cevap ver. Soru: {prompt}"
            response = model.generate_content(full_prompt)
            st.markdown(response.text)
            st.session_state.messages.append({"role": "assistant", "content": response.text})
        except Exception as e:
            st.error(f"Bir sorun çıktı patron. Hata: {e}")
