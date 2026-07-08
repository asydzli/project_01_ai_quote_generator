import streamlit as st
import os
from dotenv import load_dotenv
from google import genai


# Load API Key
load_dotenv()


api_key = os.getenv("GEMINI_API_KEY")


if not api_key:
    st.error("API Key Gemini tidak ditemukan.")
    st.stop()


client = genai.Client(api_key=api_key)


st.set_page_config(
    page_title="AI Quote Generator",
    page_icon="✨",
    layout="centered"
)


st.title("✨ AI Quote Generator")
st.write("Masukkan topik, lalu AI akan membuat quote inspiratif.")


topic = st.text_input("Topik")


style = st.selectbox(
    "Gaya Quote",
    [
        "Motivasi",
        "Inspiratif",
        "Belajar",
        "Bisnis",
        "Kehidupan"
    ]
)


if st.button("Generate Quote"):


    if topic.strip() == "":
        st.warning("Masukkan topik terlebih dahulu.")
        st.stop()


    prompt = f"""
Buat satu quote singkat.


Topik: {topic}


Gaya: {style}


Syarat:
- Maksimal 30 kata
- Bahasa Indonesia
- Inspiratif
- Tidak menggunakan tanda kutip
"""


    with st.spinner("AI sedang membuat quote..."):


        try:


            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt
            )


            st.success("Quote berhasil dibuat!")


            st.markdown("### Hasil")


            st.info(response.text)


        except Exception as e:


            st.error(f"Terjadi error:\n\n{e}")
