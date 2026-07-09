import os

import streamlit as st
from dotenv import load_dotenv
from google import genai


MODEL_NAME = "gemini-2.5-flash"


def load_api_key() -> str | None:
    """Membaca API key Gemini dari file .env atau environment variable."""
    load_dotenv()
    return os.getenv("GEMINI_API_KEY")


def build_prompt(topic: str, style: str, language: str) -> str:
    """Menyusun prompt yang jelas agar output Gemini konsisten."""
    return f"""
Anda adalah penulis quote inspiratif untuk pembaca pemula.

Buat 5 quote singkat berdasarkan detail berikut:
- Topik: {topic}
- Gaya: {style}
- Bahasa: {language}

Aturan output:
- Setiap quote maksimal 25 kata.
- Gunakan nomor 1 sampai 5.
- Jangan memakai tanda kutip.
- Buat kalimat terasa natural, positif, dan mudah dipahami.
"""


def generate_quote(api_key: str, prompt: str) -> str:
    """Mengirim prompt ke Gemini dan mengembalikan teks hasilnya."""
    client = genai.Client(api_key=api_key)
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt,
    )
    return response.text or ""


def main() -> None:
    st.set_page_config(
        page_title="AI Quote Generator",
        page_icon="AI",
        layout="centered",
    )

    st.title("AI Quote Generator")
    st.caption("Buat quote singkat dan inspiratif dengan Google Gemini.")

    api_key = load_api_key()
    if not api_key:
        st.error("GEMINI_API_KEY belum ditemukan. Buat file .env dari .env.example.")
        st.stop()

    with st.sidebar:
        st.header("Pengaturan")
        language = st.selectbox("Bahasa output", ["Indonesia", "English"])
        style = st.selectbox(
            "Gaya quote",
            ["Motivasi", "Inspiratif", "Produktif", "Belajar", "Karier"],
        )
        st.info("Model: gemini-2.5-flash")

    with st.form("quote_form"):
        topic = st.text_input(
            "Topik quote",
            placeholder="Contoh: belajar Python, konsistensi, karier programmer",
        )
        submitted = st.form_submit_button("Generate Quote")

    if submitted:
        clean_topic = topic.strip()

        if not clean_topic:
            st.warning("Masukkan topik terlebih dahulu.")
            st.stop()

        if len(clean_topic) < 3:
            st.warning("Topik terlalu pendek. Gunakan minimal 3 karakter.")
            st.stop()

        prompt = build_prompt(clean_topic, style, language)

        with st.spinner("Gemini sedang membuat quote..."):
            try:
                result = generate_quote(api_key, prompt)
            except Exception as error:
                st.error(f"Terjadi error saat menghubungi Gemini: {error}")
                st.stop()

        if not result.strip():
            st.warning("Gemini tidak mengembalikan hasil. Coba lagi dengan topik lain.")
            st.stop()

        st.subheader("Hasil Quote")
        st.markdown(result)


if __name__ == "__main__":
    main()
