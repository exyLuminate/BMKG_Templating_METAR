import streamlit as st
from PIL import Image, ImageDraw, ImageFont
import io
import os

# --- CONFIGURATION & COORDINATES ---
COORDS = {
    "date": (340, 185), 
    "time": (429, 185),
    "w14": (513, 258), "wmid": (513, 283), "w32": (513, 309),
    "v14": (513, 335), "v32": (513, 360),
    "r14": (513, 387), "r32": (513, 413),
    
    # CLOUD RWY 14
    "c14_1": (513, 461), "c14_2": (602, 461), "c14_3": (662, 461),
    "c14_2_1": (513, 487), "c14_2_2": (602, 487), "c14_2_3": (662, 487),
    "c14_3_1": (513, 513), "c14_3_2": (602, 513), "c14_3_3": (662, 513),
    
    # CLOUD RWY 32
    "c32_1": (513, 539), "c32_2": (602, 539), "c32_3": (662, 539),
    "c32_2_1": (513, 565), "c32_2_2": (602, 565), "c32_2_3": (662, 565),
    "c32_3_1": (513, 591), "c32_3_2": (602, 591), "c32_3_3": (662, 591),
    
    "temp": (430, 626), "dp": (604, 626),
    "qnh14_h": (516, 662), "qnh14_i": (665, 662),
    "qfe14_h": (516, 687), "qfe14_i": (665, 687),
    "qnh32_h": (516, 713), "qnh32_i": (665, 713),
    "qfe32_h": (516, 739), "qfe32_i": (665, 739),
}

def calculate_inch(hpa):
    return round((hpa / 1000) * 29.53, 2)

def generate_report(data):
    try:
        img = Image.open("template_bmkg.png").convert("RGB")
    except FileNotFoundError:
        st.error("File 'template_bmkg.png' tidak ditemukan.")
        return None

    draw = ImageDraw.Draw(img)
    current_dir = os.path.dirname(__file__)
    
    font_file = "arialbd.ttf" 
    font_path = os.path.join(current_dir, font_file)
    
    if not os.path.exists(font_path):
        font_path = os.path.join(current_dir, "ARIALBD.TTF")

    try:
        font = ImageFont.truetype(font_path, 18)
    except:
        st.warning("Font tidak ditemukan. Menggunakan default (posisi teks mungkin melenceng).")
        font = ImageFont.load_default()

    for key, value in data.items():
        if key in COORDS and value != "":
            draw.text(COORDS[key], str(value), fill="black", font=font, anchor="mm")
    
    return img

st.set_page_config(page_title="BMKG MET REPORT", layout="centered")
st.title("✈️ MET REPORT Generator")

tab1, tab2, tab3, tab4 = st.tabs(["Waktu & Angin", "Vis & Cloud", "Temp & Pressure", "Preview & Download"])

with tab1:
    st.subheader("Time of Observation")
    col1, col2 = st.columns(2)
    obs_date = col1.text_input("Date", "6/1/2026")
    obs_time = col2.text_input("Time (Z)", "0730")
    st.divider()
    st.subheader("Surface Wind (KT)")
    w14 = st.text_input("RWY 14 Wind", "33006")
    wmid = st.text_input("MID Wind", "29007")
    w32 = st.text_input("RWY 32 Wind", "32007")

with tab2:
    st.subheader("Visibility & RVR")
    col3, col4 = st.columns(2)
    v14 = col3.text_input("VIS RWY 14 (KM)", "10")
    v32 = col4.text_input("VIS RWY 32 (KM)", "10")
    r14 = col3.text_input("RVR RWY 14 (M)", "2000")
    r32 = col4.text_input("RVR RWY 32 (M)", "2000")
    
    st.divider()
    st.subheader("Cloud Layers")
    
    st.markdown("**RWY 14**")
    c1_1, c1_2, c1_3 = st.columns(3)
    c14_1 = c1_1.text_input("Amt L1 (14)", "SCT")
    c14_2 = c1_2.text_input("Hgt L1 (14)", "2000")
    c14_3 = c1_3.text_input("Unt L1 (14)", "FT")
    
    with st.expander("Add more layers for RWY 14"):
        c2_1, c2_2, c2_3 = st.columns(3)
        c14_2_1 = c2_1.text_input("Amt L2 (14)", value="", key="c1421")
        c14_2_2 = c2_2.text_input("Hgt L2 (14)", value="", key="c1422")
        c14_2_3 = c2_3.text_input("Unt L2 (14)", value="", key="c1423")
        c3_1, c3_2, c3_3 = st.columns(3)
        c14_3_1 = c3_1.text_input("Amt L3 (14)", value="", key="c1431")
        c14_3_2 = c3_2.text_input("Hgt L3 (14)", value="", key="c1432")
        c14_3_3 = c3_3.text_input("Unt L3 (14)", value="", key="c1433")

    st.divider()
    st.markdown("**RWY 32**")
    c4_1, c4_2, c4_3 = st.columns(3)
    c32_1 = c4_1.text_input("Amt L1 (32)", "SCT")
    c32_2 = c4_2.text_input("Hgt L1 (32)", "2000")
    c32_3 = c4_3.text_input("Unt L1 (32)", "FT")
    
    with st.expander("Add more layers for RWY 32"):
        c5_1, c5_2, c5_3 = st.columns(3)
        c32_2_1 = c5_1.text_input("Amt L2 (32)", value="", key="c3221")
        c32_2_2 = c5_2.text_input("Hgt L2 (32)", value="", key="c3222")
        c32_2_3 = c5_3.text_input("Unt L2 (32)", value="", key="c3223")
        c6_1, c6_2, c6_3 = st.columns(3)
        c32_3_1 = c6_1.text_input("Amt L3 (32)", value="", key="c3231")
        c32_3_2 = c6_2.text_input("Hgt L3 (32)", value="", key="c3232")
        c32_3_3 = c6_3.text_input("Unt L3 (32)", value="", key="c3233")

with tab3:
    st.subheader("Temperature")
    col5, col6 = st.columns(2)
    temp = col5.text_input("Air Temp (T)", "31")
    dp = col6.text_input("Dew Point (DP)", "23")
    st.divider()
    st.subheader("Pressure (Input HPA)")
    col7, col8 = st.columns(2)
    with col7:
        st.markdown("**RWY 14**")
        qnh14_h = st.number_input("QNH 14", value=1010.0, step=0.1)
        qfe14_h = st.number_input("QFE 14", value=1000.0, step=0.1)
    with col8:
        st.markdown("**RWY 32**")
        qnh32_h = st.number_input("QNH 32", value=1010.0, step=0.1)
        qfe32_h = st.number_input("QFE 32", value=1000.0, step=0.1)

final_payload = {
    "date": obs_date, "time": obs_time,
    "w14": w14, "wmid": wmid, "w32": w32,
    "v14": v14, "v32": v32, "r14": r14, "r32": r32,
    "c14_1": c14_1, "c14_2": c14_2, "c14_3": c14_3,
    "c32_1": c32_1, "c32_2": c32_2, "c32_3": c32_3,
    "c14_2_1": c14_2_1, "c14_2_2": c14_2_2, "c14_2_3": c14_2_3,
    "c14_3_1": c14_3_1, "c14_3_2": c14_3_2, "c14_3_3": c14_3_3,
    "c32_2_1": c32_2_1, "c32_2_2": c32_2_2, "c32_2_3": c32_2_3,
    "c32_3_1": c32_3_1, "c32_3_2": c32_3_2, "c32_3_3": c32_3_3,
    "temp": temp, "dp": dp,
    "qnh14_h": f"{qnh14_h:.0f}", "qnh14_i": f"{calculate_inch(qnh14_h):.2f}",
    "qfe14_h": f"{qfe14_h:.0f}", "qfe14_i": f"{calculate_inch(qfe14_h):.2f}",
    "qnh32_h": f"{qnh32_h:.0f}", "qnh32_i": f"{calculate_inch(qnh32_h):.2f}",
    "qfe32_h": f"{qfe32_h:.0f}", "qfe32_i": f"{calculate_inch(qfe32_h):.2f}",
}

with tab4:
    if st.button("🚀 Generate MET REPORT"):
        with st.spinner("Memproses..."):
            result_img = generate_report(final_payload)
            if result_img:
                st.image(result_img, width='stretch')
                buf = io.BytesIO()
                result_img.save(buf, format='PNG')
                st.download_button("📥 Download PNG", buf.getvalue(), f"MET_REPORT_{obs_time}Z.png", "image/png")