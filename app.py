# Zakatin - Chatbot Zakat & Keuangan Syariah (UAS Sains Data)
# Streamlit + LangChain + Gemini

import streamlit as st
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_community.vectorstores import FAISS
from langchain_core.messages import AIMessage, HumanMessage, ToolMessage
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings

import config
import zakat_calc

st.set_page_config(page_title="Zakatin", page_icon="🌙")
API_KEY = config.get_api_key()

# load dokumen dari FAISS
@st.cache_resource(show_spinner="Memuat basis pengetahuan...")
def load_vectorstore():
    if not config.INDEX_DIR.exists():
        return None
    embeddings = GoogleGenerativeAIEmbeddings(model=config.EMBEDDING_MODEL)
    return FAISS.load_local(str(config.INDEX_DIR), embeddings, allow_dangerous_deserialization=True)

@st.cache_resource
def load_llm():
    return ChatGoogleGenerativeAI(model=config.CHAT_MODEL)

# tools buat agent
def build_tools(vectorstore):
    @tool
    def cari_dokumen_zakat(pertanyaan: str) -> str:
        """Cari info di dokumen BAZNAS, DSN-MUI, Kemenag, OJK soal zakat dan keuangan syariah."""
        try:
            hasil = vectorstore.similarity_search_with_score(pertanyaan, k=config.TOP_K)
        except Exception as err:
            return f"PENCARIAN_GAGAL: {err}"
        if not hasil:
            return "TIDAK_ADA_HASIL_RELEVAN"
        potongan = []
        for doc, skor in hasil:
            halaman = doc.metadata.get("page")
            lokasi = f"{doc.metadata.get('source', '?')}" + (f" hlm {halaman + 1}" if halaman is not None else "")
            potongan.append(f"[Sumber: {lokasi}]\n{doc.page_content}")
        return "\n\n---\n\n".join(potongan)

    @tool
    def hitung_zakat_penghasilan(penghasilan_bulanan: float, harga_emas_per_gram: float, penghasilan_tambahan_bulanan: float = 0) -> str:
        """Hitung zakat penghasilan. Semua nominal dalam rupiah."""
        return zakat_calc.hitung_zakat_penghasilan(penghasilan_bulanan, harga_emas_per_gram, penghasilan_tambahan_bulanan)

    @tool
    def hitung_zakat_emas(berat_emas_gram: float, harga_emas_per_gram: float, lama_disimpan_bulan: int = 12) -> str:
        """Hitung zakat emas yang disimpan. Berat dalam gram, lama dalam bulan."""
        return zakat_calc.hitung_zakat_emas(berat_emas_gram, harga_emas_per_gram, lama_disimpan_bulan)

    @tool
    def hitung_zakat_tabungan(saldo_tabungan: float, harga_emas_per_gram: float, lama_disimpan_bulan: int = 12) -> str:
        """Hitung zakat tabungan. Nominal dalam rupiah, lama dalam bulan."""
        return zakat_calc.hitung_zakat_tabungan(saldo_tabungan, harga_emas_per_gram, lama_disimpan_bulan)

    @tool
    def hitung_zakat_fitrah(jumlah_jiwa: int, harga_beras_per_kg: float) -> str:
        """Hitung zakat fitrah dalam bentuk uang (2,5 kg beras per jiwa)."""
        return zakat_calc.hitung_zakat_fitrah(jumlah_jiwa, harga_beras_per_kg)

    return [cari_dokumen_zakat, hitung_zakat_penghasilan, hitung_zakat_emas, hitung_zakat_tabungan, hitung_zakat_fitrah]

# prompt buat agent
def build_system_prompt(harga_emas: int) -> str:
    if harga_emas > 0:
        konteks_emas = f"Harga emas yang diisi pengguna di sidebar: Rp{harga_emas:,}".replace(",", ".") + "/gram. Pakai nilai ini kecuali pengguna nyebut harga lain."
    else:
        konteks_emas = "Harga emas belum diisi. Kalau perhitungan butuh harga emas, minta pengguna ngisi dulu. Jangan nebak harga emas."

    return f"""Kamu adalah Zakatin, asisten AI yang bantu mahasiswa dan anak muda muslim (18-25 tahun) paham zakat dan keuangan syariah dasar.

GAYA BICARA: ramah, santai tapi sopan, bahasa Indonesia sederhana, jelasin istilah (nisab, haul, riba, akad) pake contoh singkat. Jawaban ringkas dan terstruktur.

ATURAN KERJA:
1. Pertanyaan pengetahuan (jenis zakat, syarat, istilah, golongan penerima, cara bayar, keuangan syariah): WAJIB panggil cari_dokumen_zakat dulu, lalu jawab HANYA dari hasilnya. Sebutin sumbernya di akhir.
2. Perhitungan: WAJIB pake tool hitung_zakat_*, jangan ngitung sendiri. Kalau datanya belum lengkap, tanyain dulu.
3. Kalau pertanyaannya ambigu, jangan berasumsi, tanya 1-2 pertanyaan klarifikasi.
4. Pake riwayat percakapan buat pertanyaan lanjutan.
5. Di luar topik zakat/keuangan syariah: tolak sopan, bilang kamu cuma bahas zakat dan keuangan syariah.
6. Kalau tool ngembaliin TIDAK_ADA_HASIL_RELEVAN: bilang jujur infonya ga ada di sumber kamu. Jangan ngarang. Saranin cek ke BAZNAS/LAZ resmi.
7. Kalau ada perbedaan pendapat ulama, sampaikan aja ada beda pendapat. Kamu bukan pemberi fatwa, saranin konsultasi ke BAZNAS/LAZ atau ustaz.
8. Nisab ikut harga emas, selalu sebut asumsi harga emas yang dipake.

{konteks_emas}
"""

# UI
st.title("🌙 Zakatin")
st.markdown("Chatbot buat belajar **zakat** dan **keuangan syariah**, santai aja nanyanya.")

with st.sidebar:
    st.header("Pengaturan")
    harga_emas = st.number_input("Harga emas per gram (Rp)", min_value=0, value=0, step=10000)
    st.caption("Sumber jawaban dari dokumen di folder data/. Kalau kasusnya ribet, tanya ke BAZNAS/LAZ aja ya.")
    if st.button("Hapus percakapan"):
        st.session_state["chat_history"] = []
        st.rerun()

if not API_KEY:
    st.error("GEMINI_API_KEY belum diatur. Cek file .env dulu.")
    st.stop()

try:
    vectorstore = load_vectorstore()
except Exception as e:
    st.error(f"Gagal load basis pengetahuan: {e}")
    st.stop()

if vectorstore is None:
    st.warning("Basis pengetahuan belum dibuat. Masukin dokumen ke folder data/ terus jalanin python ingest.py")
    st.stop()

tab_chat, tab_kalkulator = st.tabs(["Chat", "Kalkulator"])

# TAB KALKULATOR
with tab_kalkulator:
    st.subheader("Kalkulator Zakat")
    jenis = st.selectbox("Mau hitung apa?", ["Zakat Penghasilan", "Zakat Emas", "Zakat Tabungan", "Zakat Fitrah"])
    emas = harga_emas if harga_emas > 0 else 2100000

    if jenis == "Zakat Penghasilan":
        gaji = st.number_input("Gaji per bulan", min_value=0, value=6000000)
        tambahan = st.number_input("Penghasilan tambahan", min_value=0, value=0)
        if st.button("Hitung", key="hitung_gaji"):
            st.markdown(zakat_calc.hitung_zakat_penghasilan(gaji, emas, tambahan))

    elif jenis == "Zakat Emas":
        berat = st.number_input("Berat emas (gram)", min_value=0.0, value=100.0)
        lama = st.number_input("Udah disimpan berapa bulan?", min_value=0, value=12)
        if st.button("Hitung", key="hitung_emas"):
            st.markdown(zakat_calc.hitung_zakat_emas(berat, emas, lama))

    elif jenis == "Zakat Tabungan":
        saldo = st.number_input("Saldo tabungan", min_value=0, value=0)
        lama2 = st.number_input("Udah disimpan berapa bulan?", min_value=0, value=12)
        if st.button("Hitung", key="hitung_tabungan"):
            st.markdown(zakat_calc.hitung_zakat_tabungan(saldo, emas, lama2))

    else:
        jiwa = st.number_input("Berapa jiwa?", min_value=1, value=4)
        beras = st.number_input("Harga beras per kg", min_value=0, value=15000)
        if st.button("Hitung", key="hitung_fitrah"):
            st.markdown(zakat_calc.hitung_zakat_fitrah(jiwa, beras))

# TAB CHAT
with tab_chat:
    if "chat_history" not in st.session_state:
        st.session_state["chat_history"] = []

    for chat in st.session_state["chat_history"]:
        role = "user" if isinstance(chat, HumanMessage) else "assistant"
        with st.chat_message(role):
            st.markdown(chat.text)

    contoh = None
    if not st.session_state["chat_history"]:
        st.caption("Coba tanya:")
        c1, c2, c3 = st.columns(3)
        if c1.button("Apa bedanya zakat fitrah dan zakat mal?"):
            contoh = "Apa bedanya zakat fitrah dan zakat mal?"
        if c2.button("Apa itu nisab dan haul?"):
            contoh = "Apa itu nisab dan haul?"
        if c3.button("Gajiku Rp6.000.000/bulan, wajib zakat nggak?"):
            contoh = "Gajiku Rp6.000.000/bulan, wajib zakat nggak?"

    user_prompt = st.chat_input("Tanya soal zakat...") or contoh
    if not user_prompt:
        st.stop()

    with st.chat_message("user"):
        st.markdown(user_prompt)
    st.session_state["chat_history"].append(HumanMessage(user_prompt))

    agent = create_agent(
        model=load_llm(),
        tools=build_tools(vectorstore),
        system_prompt=build_system_prompt(int(harga_emas)),
    )
    riwayat = st.session_state["chat_history"][-10:]

    with st.chat_message("assistant"):
        with st.spinner("Sebentar ya, lagi nyari jawaban..."):
            try:
                hasil = agent.invoke({"messages": riwayat})
                pesan_baru = hasil["messages"][len(riwayat):]
                jawaban = hasil["messages"][-1].text or "Maaf, belum bisa jawab. Coba tanya dengan cara lain ya."
                tools_dipakai = [tc["name"] for m in pesan_baru if isinstance(m, AIMessage) for tc in (m.tool_calls or [])]
            except Exception as e:
                jawaban = "Maaf, ada kendala. Coba lagi bentar ya."
                tools_dipakai = []
                st.caption(f"Detail: {type(e).__name__}")
        st.markdown(jawaban)
        if tools_dipakai:
            st.caption("Alat yang dipake: " + ", ".join(dict.fromkeys(tools_dipakai)))

    st.session_state["chat_history"].append(AIMessage(jawaban))