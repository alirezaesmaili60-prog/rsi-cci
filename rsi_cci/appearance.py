"""Session-local appearance controls, with an offline Persian font."""

import base64
from functools import lru_cache
from pathlib import Path

import streamlit as st


PALETTES = {
    "بورس | آبی و فیروزه‌ای": dict(accent="#007f96", navy="#034b65", bg="#f3f6fa", tint="#e7f4f8", hero="#eaf4f8"),
    "سرمایه | یاسی و سرمه‌ای": dict(accent="#a92b59", navy="#193647", bg="#f7f7fc", tint="#f3e9f0", hero="#e3e2f3"),
    "آرام | سبز و زمردی": dict(accent="#087f75", navy="#17483f", bg="#f4f8f6", tint="#e7f3ed", hero="#e1efe8"),
}

FONTS = {
    "وزیرمتن": ("Vazirmatn", "Vazirmatn-Regular.woff2"),
    "شبنم": ("Shabnam", "Shabnam.woff2"),
    "ساحل": ("Sahel", "Sahel.woff2"),
    "صمیم": ("Samim", "Samim.woff2"),
    "Tahoma": ("Tahoma", None),
    "Arial": ("Arial", None),
}


@lru_cache(maxsize=None)
def font_data(filename):
    return base64.b64encode((Path(__file__).resolve().parent.parent / "assets/fonts" / filename).read_bytes()).decode("ascii")


def current_style():
    palette = PALETTES.get(st.session_state.get("appearance_palette"), next(iter(PALETTES.values())))
    font = FONTS.get(st.session_state.get("appearance_font", "وزیرمتن"), FONTS["وزیرمتن"])[0]
    return palette, font


def styled_dataframe(data, *, table_id, **kwargs):
    """Remount canvas tables on a font change so their text is redrawn."""
    _, font = current_style()
    with st.container(key=f"font_table_{table_id}_{font}"):
        return st.dataframe(data, key=f"{table_id}_{font}", **kwargs)


def render_appearance():
    with st.sidebar:
        st.markdown("### ظاهر برنامه")
        st.selectbox("پوسته و رنگ‌بندی", list(PALETTES), key="appearance_palette")
        st.selectbox("فونت فارسی", list(FONTS), key="appearance_font")
        st.caption("انتخاب ظاهر در همین نشست حفظ می‌شود.")
        st.divider()
    p, font = current_style()
    css = """
    :root {--desk-accent:ACCENT;--desk-navy:NAVY;--desk-bg:BG;--desk-tint:TINT;}
    .stApp {background:var(--desk-bg);color:#193647;}
    [data-testid="stAppViewContainer"] {direction:rtl;}
    [data-testid="stMain"], [data-testid="stSidebar"] {direction:rtl;text-align:right;}
    .stApp, .stApp :is(div,p,label,input,textarea,button,h1,h2,h3,h4,h5,h6,small,b,strong,a,li,code,pre),
    .stApp span:not([data-testid="stIconMaterial"]):not([class*="material-symbols"]),
    [data-baseweb="popover"], [data-baseweb="popover"] :is(div,li,p,input),
    [role="tooltip"], [role="menu"] :is(div,p,li) {font-family:AppPersian,FONTNAME,Tahoma,Arial,sans-serif !important;}
    .stApp h1, .stApp h2, .stApp h3, .stApp h4 {text-align:right;}
    [data-testid="stMainBlockContainer"] {max-width:1550px;padding-top:2rem;padding-bottom:3rem;}
    [data-testid="stSidebar"] {background:white;border-left:1px solid #e1e7ef;border-right:0;}
    [data-testid="stSidebarCollapsedControl"] {left:auto;right:0;}
    [data-testid="stTextInput"] input, [data-testid="stTextArea"] textarea {direction:rtl;text-align:right;}
    [data-testid="stNumberInput"] input {direction:ltr;text-align:right;}
    [data-testid="stSidebar"] h2 {font-size:1.15rem;color:var(--desk-navy);}
    .desk-top {display:flex;justify-content:space-between;align-items:center;gap:16px;background:var(--desk-navy);color:white;padding:15px 24px;border-radius:15px;margin-bottom:16px;}
    .desk-brand {font-size:1.1rem;font-weight:bold;}
    .desk-top small {color:#e0edf2;}
    .desk-hero {background:HERO;border:1px solid #dce3ed;padding:30px;border-radius:20px;margin-bottom:20px;direction:rtl;text-align:right;}
    .desk-eyebrow {color:var(--desk-accent);font-size:.85rem;margin-bottom:8px;}
    .desk-hero h1 {font-size:2rem;line-height:1.7;color:var(--desk-navy);margin:0;padding:0;text-align:right;}
    .desk-hero p {font-size:.98rem;line-height:2;color:#405a6e;margin:8px 0 20px;}
    .desk-tags {display:flex;flex-wrap:wrap;gap:8px;}
    .desk-tags span {background:#ffffffbf;color:var(--desk-navy);border:1px solid #ffffff;padding:5px 14px;border-radius:30px;font-size:.82rem;}
    [data-testid="stTabs"] [role="tablist"] {gap:8px;background:white;padding:8px;border:1px solid #e1e7ef;border-radius:14px;}
    [data-testid="stTabs"] [role="tab"] {height:44px;padding:0 18px;border-radius:9px;color:#486176;}
    [data-testid="stTabs"] [role="tab"][aria-selected="true"] {background:var(--desk-tint);color:var(--desk-accent);font-weight:bold;}
    [data-testid="stTabs"] [data-baseweb="tab-highlight"] {background:var(--desk-accent);}
    [data-testid="stForm"] {background:white;border:1px solid #e1e7ef;border-radius:16px;padding:22px;box-shadow:0 4px 20px #19364704;}
    [data-testid="stMetric"] {background:white;border:1px solid #e1e7ef;border-top:3px solid var(--desk-accent);padding:18px;border-radius:13px;}
    [data-testid="stMetricValue"] {font-size:1.6rem;color:var(--desk-navy);}
    [data-testid="stMetricValue"] > div {direction:ltr;text-align:right;white-space:normal;}
    [data-testid="stBaseButton-primary"], [data-testid="stBaseButton-primaryFormSubmit"] {background:var(--desk-accent);border-color:var(--desk-accent);color:white;border-radius:10px;}
    [data-testid="stBaseButton-secondary"], [data-testid="stBaseButton-secondaryFormSubmit"] {border-radius:10px;border-color:#cfdbe5;color:var(--desk-navy);}
    [data-baseweb="tag"] {background:var(--desk-accent);color:white;}
    [data-testid="stExpander"] {background:white;border-radius:12px;}
    [data-testid="stAlert"] {border-radius:12px;}
    [data-testid="stDataFrame"], [data-testid="stPlotlyChart"] {border:1px solid #e1e7ef;border-radius:14px;overflow:hidden;}
    [data-testid="stCode"], .js-plotly-plot {direction:ltr;}
    @media(max-width:700px) {
      [data-testid="stSidebar"] {left:auto;right:0;}
      [data-testid="stSidebar"][data-collapsed="true"] {width:0!important;min-width:0;border:0;overflow:hidden;}
      [data-testid="stSidebar"][data-collapsed="true"] [data-testid="stSidebarContent"] {visibility:hidden;}
      [data-testid="stMainBlockContainer"] {padding:4.5rem 1rem 2rem;}
      .desk-hero {padding:20px;} .desk-hero h1 {font-size:1.5rem;}
      .desk-top {padding:12px 16px;flex-wrap:wrap;}
      [data-testid="stTabs"] [role="tab"] {padding:0 10px;font-size:.82rem;}
    }
    """
    for old, value in {"FONTNAME":font, "ACCENT":p["accent"], "NAVY":p["navy"], "BG":p["bg"], "TINT":p["tint"], "HERO":p["hero"]}.items():
        css = css.replace(old, value)
    # Streamlit's native theme uses the same alias for canvas tables and menus.
    # The face is defined in each browser, so visitors can choose independently.
    faces = []
    for family, filename in FONTS.values():
        if filename:
            source = f"url(data:font/woff2;base64,{font_data(filename)}) format('woff2')"
            faces.append(f"@font-face{{font-family:{family};src:{source};font-weight:400;font-display:swap;}}")
            if family == font:
                faces.append(f"@font-face{{font-family:AppPersian;src:{source};font-weight:400;font-display:swap;}}")
        elif family == font:
            faces.append(f"@font-face{{font-family:AppPersian;src:local('{family}');font-weight:400;font-display:swap;}}")
    st.markdown(f"<style>{''.join(faces)}{css}</style>", unsafe_allow_html=True)
    st.markdown('''<div class="desk-top"><div class="desk-brand">دیده‌بان <b dir="ltr">RSI / CCI</b></div><small>بورس تهران · داده‌های TSETMC</small></div>
    <div class="desk-hero"><div class="desk-eyebrow">دید روشن‌تر به فرصت‌های بازار</div>
    <h1>بازار را یک‌جا ببینید.</h1><p>جمع‌آوری داده، بررسی شروط راهبرد و دنبال‌کردن سیگنال‌ها در یک فضای منظم.</p>
    <div class="desk-tags"><span>اسکن کل بازار</span><span>تحلیل تک‌سهم</span><span>روزانه · هفتگی · ۲ساعته</span></div></div>''', unsafe_allow_html=True)
