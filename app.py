import streamlit as st
import fitz

st.set_page_config(page_title="بوصلة القرار", layout="wide")
st.title("بوصلة القرار")
st.caption("مثال: أثر تغير سعر النفط على الموازنة")

c1, c2, c3 = st.columns(3)
c1.metric("خام برنت 2026 (توقع)", "91.0 $/bbl", "+5.0 عن توقع أبريل (86.0)")
c2.metric("مؤشر الطاقة 2026 (توقع)", "118.8", "+32.0%")
c3.metric("مؤشر السلع الكلي 2026", "121.1", "+23.1%")
st.caption("المصدر: World Bank CMO أكتوبر 2026، جدول 1، صفحة 20")

f = st.file_uploader("ارفع تقرير PDF", type="pdf")
q = st.text_input("ابحث في التقرير", "Brent")

if f and q:
    doc = fitz.open(stream=f.read(), filetype="pdf")
    hits = []
    for i, p in enumerate(doc, start=1):
        t = p.get_text(sort=True)
        k = t.lower().find(q.lower())
        if k >= 0:
            hits.append((i, t[max(0, k - 200):k + 400].replace("\n", " ")))
    st.write(f"لقيت {len(hits)} صفحة")
    for i, s in hits[:5]:
        st.markdown(f"*{f.name} | صفحة {i}*")
        st.info(s)
