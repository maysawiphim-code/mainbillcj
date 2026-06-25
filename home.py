import streamlit as st

st.set_page_config(
    page_title="CJ Receipt Tools",
    page_icon="🧾",
    layout="centered",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Sarabun:wght@400;500;600;700&display=swap');
html, body, [class*="css"] { font-family: 'Sarabun', sans-serif !important; }

.stApp { background: #f5f5f7; }
.block-container { padding: 3rem 2rem !important; max-width: 700px; }

.hero {
    text-align: center;
    margin-bottom: 2.5rem;
}
.hero-icon {
    font-size: 3.5rem;
    margin-bottom: 0.5rem;
}
.hero h1 {
    font-size: 2rem;
    font-weight: 700;
    color: #1e1b4b;
    margin-bottom: 0.4rem;
}
.hero p {
    color: #6b7280;
    font-size: 1rem;
    max-width: 480px;
    margin: 0 auto;
}

.tool-card {
    background: white;
    border-radius: 18px;
    padding: 1.8rem 2rem;
    box-shadow: 0 2px 16px rgba(0,0,0,0.07);
    margin-bottom: 1.2rem;
    display: flex;
    gap: 1.4rem;
    align-items: flex-start;
    transition: box-shadow 0.2s;
}
.tool-card:hover { box-shadow: 0 4px 24px rgba(0,0,0,0.12); }

.tool-icon {
    width: 54px;
    height: 54px;
    border-radius: 14px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.6rem;
    flex-shrink: 0;
}
.icon-blue  { background: #e0e7ff; }
.icon-green { background: #dcfce7; }

.tool-body { flex: 1; }
.tool-body h2 { font-size: 1.15rem; font-weight: 700; color: #1e1b4b; margin-bottom: 0.3rem; }
.tool-body p  { font-size: 0.9rem; color: #6b7280; line-height: 1.55; margin-bottom: 0.9rem; }

.tags { margin-bottom: 1rem; }
.tag {
    display: inline-block;
    font-size: 0.72rem;
    font-weight: 600;
    padding: 3px 10px;
    border-radius: 20px;
    margin-right: 5px;
}
.tag-purple { background: #ede9fe; color: #5b21b6; }
.tag-teal   { background: #ccfbf1; color: #0f766e; }
.tag-blue   { background: #dbeafe; color: #1d4ed8; }

.open-btn {
    display: inline-block;
    padding: 0.55rem 1.4rem;
    border-radius: 10px;
    font-size: 0.9rem;
    font-weight: 600;
    text-decoration: none;
    font-family: 'Sarabun', sans-serif;
    transition: opacity 0.2s;
}
.btn-blue  { background: #4f46e5; color: white; }
.btn-green { background: #16a34a; color: white; }
.open-btn:hover { opacity: 0.85; }

.divider {
    border: none;
    border-top: 1.5px solid #e5e7eb;
    margin: 2rem 0;
}

.how-title {
    text-align: center;
    font-size: 0.9rem;
    font-weight: 600;
    color: #9ca3af;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    margin-bottom: 1.2rem;
}
.steps {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 0.8rem;
}
.step-box {
    background: white;
    border-radius: 14px;
    padding: 1.1rem;
    text-align: center;
    box-shadow: 0 1px 6px rgba(0,0,0,0.05);
}
.step-num {
    font-size: 0.68rem;
    font-weight: 700;
    color: #9ca3af;
    letter-spacing: 0.08em;
    margin-bottom: 0.5rem;
}
.step-text {
    font-size: 0.85rem;
    color: #374151;
    line-height: 1.45;
}

.footer {
    text-align: center;
    margin-top: 2.5rem;
    font-size: 0.8rem;
    color: #d1d5db;
}

#MainMenu { visibility: hidden; }
footer    { visibility: hidden; }
</style>

<div class="hero">
    <div class="hero-icon">🧾</div>
    <h1>CJ Receipt Tools</h1>
    <p>เครื่องมือวิเคราะห์ใบเสร็จร้าน CJ Express ด้วย AI — เลือกเครื่องมือที่ต้องการ</p>
</div>

<div class="tool-card">
    <div class="tool-icon icon-blue">📄</div>
    <div class="tool-body">
        <h2>OCR ใบเสร็จ</h2>
        <p>อ่านข้อมูลทุกช่องจากรูปใบเสร็จ — สาขา วันที่ เวลา ยอดรวม เงินสด เงินทอน และรายการสินค้า ส่งออก Excel ได้ทันที</p>
        <div class="tags">
            <span class="tag tag-purple">Vision AI</span>
            <span class="tag tag-blue">Export Excel</span>
            <span class="tag tag-blue">Export JSON</span>
        </div>
        <a class="open-btn btn-blue" href="https://ocrpro.streamlit.app/" target="_blank">
            🔗 เปิด OCR ใบเสร็จ
        </a>
    </div>
</div>

<div class="tool-card">
    <div class="tool-icon icon-green">🛒</div>
    <div class="tool-body">
        <h2>แยกรายการสินค้า</h2>
        <p>แยกสินค้าทุกรายการแล้วจัดหมวดหมู่ 7 ประเภทอัตโนมัติ พร้อมสรุปยอดแต่ละหมวดและกราฟแท่ง</p>
        <div class="tags">
            <span class="tag tag-teal">7 หมวดหมู่</span>
            <span class="tag tag-blue">Export Excel</span>
            <span class="tag tag-blue">Export JSON</span>
        </div>
        <a class="open-btn btn-green" href="https://cjbill.streamlit.app/" target="_blank">
            🔗 เปิดแยกรายการสินค้า
        </a>
    </div>
</div>

<hr class="divider">

<div class="how-title">วิธีใช้งาน</div>
<div class="steps">
    <div class="step-box">
        <div class="step-num">01</div>
        <div class="step-text">เลือกเครื่องมือแล้วกดปุ่มเปิด</div>
    </div>
    <div class="step-box">
        <div class="step-num">02</div>
        <div class="step-text">อัพโหลดรูปใบเสร็จแล้วกดวิเคราะห์</div>
    </div>
    <div class="step-box">
        <div class="step-num">03</div>
        <div class="step-text">ดาวน์โหลดผลลัพธ์เป็น Excel หรือ JSON</div>
    </div>
</div>

<div class="footer">รองรับ JPG · PNG · WEBP · ทุกเครื่องมือใช้ Claude Vision AI</div>
""", unsafe_allow_html=True)
