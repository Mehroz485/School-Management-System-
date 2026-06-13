import json
import streamlit as st
from abc import ABC, abstractmethod
from pathlib import Path

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="ACADEMY",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@300;400;500;600;700&family=DM+Mono:wght@400;500&display=swap');

/* ── Reset & base ── */
*, *::before, *::after { box-sizing: border-box; }

html, body, [data-testid="stAppViewContainer"] {
    background: #0D0F14;
    color: #E8EAF0;
    font-family: 'DM Sans', sans-serif;
}

[data-testid="stAppViewContainer"] > .main {
    background: #0D0F14;
}

[data-testid="stHeader"] { background: transparent; }
[data-testid="stSidebar"] { display: none; }

/* ── Hide Streamlit chrome ── */
#MainMenu, footer, header { visibility: hidden; }

/* ── Hero header ── */
.hero {
    padding: 3rem 0 2rem;
    text-align: center;
}
.hero-badge {
    display: inline-block;
    background: rgba(99, 102, 241, 0.15);
    border: 1px solid rgba(99, 102, 241, 0.4);
    color: #A5B4FC;
    font-size: 0.72rem;
    font-weight: 600;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    padding: 0.35rem 1rem;
    border-radius: 100px;
    margin-bottom: 1.25rem;
}
.hero h1 {
    font-size: clamp(2.2rem, 5vw, 3.6rem);
    font-weight: 700;
    line-height: 1.1;
    margin: 0 0 0.75rem;
    background: linear-gradient(135deg, #E8EAF0 30%, #818CF8);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}
.hero p {
    color: #6B7280;
    font-size: 1.05rem;
    margin: 0;
}

/* ── Stat cards ── */
.stats-row {
    display: flex;
    gap: 1rem;
    justify-content: center;
    margin: 2rem 0 2.5rem;
}
.stat-card {
    background: #13151C;
    border: 1px solid #1F2130;
    border-radius: 14px;
    padding: 1.1rem 1.6rem;
    text-align: center;
    min-width: 130px;
    transition: border-color 0.2s;
}
.stat-card:hover { border-color: #4F46E5; }
.stat-number {
    font-size: 2rem;
    font-weight: 700;
    color: #818CF8;
    font-family: 'DM Mono', monospace;
    line-height: 1;
}
.stat-label {
    font-size: 0.78rem;
    color: #4B5563;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    margin-top: 0.3rem;
}

/* ── Tab nav ── */
.stTabs [data-baseweb="tab-list"] {
    background: #13151C;
    border: 1px solid #1F2130;
    border-radius: 12px;
    padding: 5px;
    gap: 4px;
}
.stTabs [data-baseweb="tab"] {
    border-radius: 8px;
    font-family: 'DM Sans', sans-serif;
    font-weight: 500;
    font-size: 0.9rem;
    color: #6B7280;
    padding: 0.5rem 1.25rem;
    background: transparent;
    border: none;
    transition: all 0.15s;
}
.stTabs [aria-selected="true"] {
    background: #4F46E5 !important;
    color: #fff !important;
}
.stTabs [data-baseweb="tab-panel"] {
    padding-top: 1.5rem;
}

/* ── Cards ── */
.card {
    background: #13151C;
    border: 1px solid #1F2130;
    border-radius: 18px;
    padding: 1.75rem;
    margin-bottom: 1.25rem;
}
.card-title {
    font-size: 0.72rem;
    font-weight: 600;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: #4B5563;
    margin-bottom: 1.25rem;
    display: flex;
    align-items: center;
    gap: 0.5rem;
}
.card-title::before {
    content: '';
    display: inline-block;
    width: 8px;
    height: 8px;
    border-radius: 50%;
    background: #4F46E5;
}

/* ── Inputs ── */
.stTextInput > div > div > input,
.stNumberInput > div > div > input {
    background: #0D0F14 !important;
    border: 1px solid #1F2130 !important;
    border-radius: 10px !important;
    color: #E8EAF0 !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 0.92rem !important;
    padding: 0.6rem 0.9rem !important;
    transition: border-color 0.2s !important;
}
.stTextInput > div > div > input:focus,
.stNumberInput > div > div > input:focus {
    border-color: #4F46E5 !important;
    box-shadow: 0 0 0 3px rgba(79, 70, 229, 0.15) !important;
    outline: none !important;
}
.stTextInput label, .stNumberInput label {
    color: #9CA3AF !important;
    font-size: 0.82rem !important;
    font-weight: 500 !important;
    font-family: 'DM Sans', sans-serif !important;
}

/* ── Buttons ── */
.stButton > button {
    background: #4F46E5 !important;
    color: #fff !important;
    border: none !important;
    border-radius: 10px !important;
    font-family: 'DM Sans', sans-serif !important;
    font-weight: 600 !important;
    font-size: 0.9rem !important;
    padding: 0.65rem 1.5rem !important;
    width: 100% !important;
    transition: all 0.15s !important;
    cursor: pointer !important;
}
.stButton > button:hover {
    background: #4338CA !important;
    transform: translateY(-1px) !important;
    box-shadow: 0 4px 20px rgba(79, 70, 229, 0.4) !important;
}
.stButton > button:active { transform: translateY(0) !important; }

/* ── Alerts / messages ── */
.stSuccess > div {
    background: rgba(16, 185, 129, 0.1) !important;
    border: 1px solid rgba(16, 185, 129, 0.3) !important;
    color: #6EE7B7 !important;
    border-radius: 10px !important;
}
.stError > div {
    background: rgba(239, 68, 68, 0.1) !important;
    border: 1px solid rgba(239, 68, 68, 0.3) !important;
    color: #FCA5A5 !important;
    border-radius: 10px !important;
}
.stWarning > div {
    background: rgba(245, 158, 11, 0.1) !important;
    border: 1px solid rgba(245, 158, 11, 0.3) !important;
    color: #FCD34D !important;
    border-radius: 10px !important;
}
.stInfo > div {
    background: rgba(99, 102, 241, 0.1) !important;
    border: 1px solid rgba(99, 102, 241, 0.3) !important;
    color: #A5B4FC !important;
    border-radius: 10px !important;
}

/* ── Detail display card ── */
.detail-card {
    background: #0D0F14;
    border: 1px solid #1F2130;
    border-radius: 14px;
    padding: 1.5rem;
}
.detail-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 0.65rem 0;
    border-bottom: 1px solid #1A1C24;
}
.detail-row:last-child { border-bottom: none; }
.detail-key {
    color: #4B5563;
    font-size: 0.83rem;
    font-weight: 500;
    text-transform: uppercase;
    letter-spacing: 0.06em;
}
.detail-val {
    color: #E8EAF0;
    font-family: 'DM Mono', monospace;
    font-size: 0.9rem;
}
.grade-chip {
    display: inline-block;
    background: rgba(99, 102, 241, 0.15);
    border: 1px solid rgba(99, 102, 241, 0.3);
    color: #A5B4FC;
    font-family: 'DM Mono', monospace;
    font-size: 0.8rem;
    padding: 0.2rem 0.6rem;
    border-radius: 6px;
    margin: 2px 3px;
}
.avg-badge {
    display: inline-block;
    background: rgba(16, 185, 129, 0.15);
    border: 1px solid rgba(16, 185, 129, 0.3);
    color: #6EE7B7;
    font-family: 'DM Mono', monospace;
    font-size: 1rem;
    font-weight: 600;
    padding: 0.3rem 0.8rem;
    border-radius: 8px;
}

/* ── Divider ── */
hr { border-color: #1F2130; margin: 0.5rem 0 1.25rem; }

/* ── Scrollbar ── */
::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: #0D0F14; }
::-webkit-scrollbar-thumb { background: #1F2130; border-radius: 3px; }
</style>
""", unsafe_allow_html=True)

# ── Data layer ────────────────────────────────────────────────────────────────
DATABASE = "school_data.json"

def load_data():
    p = Path(DATABASE)
    if p.exists():
        content = p.read_text()
        if content:
            return json.loads(content)
    return {"students": [], "teachers": []}

def save_data(data):
    with open(DATABASE, "w") as f:
        json.dump(data, f, indent=4)

def validate_email(email):
    return "@" in email and "." in email

if "data" not in st.session_state:
    st.session_state.data = load_data()

data = st.session_state.data

# ── Hero ──────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
  <div class="hero-badge">School Management</div>
  <h1>ACADEMY</h1>
  <p>Register students & teachers · Manage grades · View profiles</p>
</div>
""", unsafe_allow_html=True)

# Stats
n_students = len(data["students"])
n_teachers = len(data["teachers"])
all_grades = [g for s in data["students"] for g in s.get("grades", {}).values()]
avg_grade = f"{sum(all_grades)/len(all_grades):.1f}" if all_grades else "—"

st.markdown(f"""
<div class="stats-row">
  <div class="stat-card">
    <div class="stat-number">{n_students}</div>
    <div class="stat-label">Students</div>
  </div>
  <div class="stat-card">
    <div class="stat-number">{n_teachers}</div>
    <div class="stat-label">Teachers</div>
  </div>
  <div class="stat-card">
    <div class="stat-number">{avg_grade}</div>
    <div class="stat-label">Avg Grade</div>
  </div>
</div>
""", unsafe_allow_html=True)

# ── Tabs ──────────────────────────────────────────────────────────────────────
tabs = st.tabs([
    "👤 Register Student",
    "🏫 Register Teacher",
    "📝 Add Grade",
    "🔍 Student Profile",
    "🔍 Teacher Profile",
])

# ── Tab 1: Register Student ───────────────────────────────────────────────────
with tabs[0]:
    st.markdown('<div class="card"><div class="card-title">New Student Registration</div>', unsafe_allow_html=True)
    c1, c2 = st.columns(2)
    with c1:
        s_name    = st.text_input("Full Name",     key="s_name",    placeholder="e.g. Ayesha Khan")
        s_age     = st.text_input("Age",           key="s_age",     placeholder="e.g. 17")
        s_contact = st.text_input("Phone Number",  key="s_contact", placeholder="e.g. 03001234567")
    with c2:
        s_roll    = st.text_input("Roll Number",   key="s_roll",    placeholder="e.g. STU-2024-001")
        s_email   = st.text_input("Email Address", key="s_email",   placeholder="e.g. ayesha@school.edu")

    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("Register Student", key="btn_reg_stud"):
        if not all([s_name, s_age, s_contact, s_roll, s_email]):
            st.error("All fields are required.")
        elif not validate_email(s_email):
            st.error("Please enter a valid email address.")
        elif any(s["roll_no"] == s_roll for s in data["students"]):
            st.warning(f"Roll number **{s_roll}** is already registered.")
        else:
            data["students"].append({
                "name": s_name, "age": s_age, "contact": s_contact,
                "roll_no": s_roll, "email": s_email, "grades": {}
            })
            save_data(data)
            st.success(f"✓ {s_name} registered successfully!")
    st.markdown('</div>', unsafe_allow_html=True)

# ── Tab 2: Register Teacher ───────────────────────────────────────────────────
with tabs[1]:
    st.markdown('<div class="card"><div class="card-title">New Teacher Registration</div>', unsafe_allow_html=True)
    c1, c2 = st.columns(2)
    with c1:
        t_name    = st.text_input("Full Name",     key="t_name",    placeholder="e.g. Dr. Imran Ali")
        t_age     = st.text_input("Age",           key="t_age",     placeholder="e.g. 42")
        t_contact = st.text_input("Phone Number",  key="t_contact", placeholder="e.g. 03219876543")
    with c2:
        t_empid   = st.text_input("Employee ID",   key="t_empid",   placeholder="e.g. TCH-2024-007")
        t_email   = st.text_input("Email Address", key="t_email",   placeholder="e.g. imran@school.edu")
        t_subject = st.text_input("Subject",       key="t_subject", placeholder="e.g. Mathematics")

    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("Register Teacher", key="btn_reg_teach"):
        if not all([t_name, t_age, t_contact, t_empid, t_email, t_subject]):
            st.error("All fields are required.")
        elif not validate_email(t_email):
            st.error("Please enter a valid email address.")
        elif any(t["emp_id"] == t_empid for t in data["teachers"]):
            st.warning(f"Employee ID **{t_empid}** is already registered.")
        else:
            data["teachers"].append({
                "name": t_name, "age": t_age, "contact": t_contact,
                "subject": t_subject, "emp_id": t_empid, "email": t_email
            })
            save_data(data)
            st.success(f"✓ {t_name} registered successfully!")
    st.markdown('</div>', unsafe_allow_html=True)

# ── Tab 3: Add Grade ──────────────────────────────────────────────────────────
with tabs[2]:
    st.markdown('<div class="card"><div class="card-title">Add / Update Grade</div>', unsafe_allow_html=True)

    if not data["students"]:
        st.info("No students registered yet. Register a student first.")
    else:
        student_options = {f"{s['name']} ({s['roll_no']})": s["roll_no"] for s in data["students"]}
        selected_label = st.selectbox("Select Student", list(student_options.keys()), key="grade_student")
        g_roll = student_options[selected_label]
        g_subject = st.text_input("Subject", key="g_subject", placeholder="e.g. Physics")
        g_marks = st.number_input("Marks", min_value=0.0, max_value=100.0, step=0.5, key="g_marks")

        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("Save Grade", key="btn_grade"):
            if not g_subject:
                st.error("Subject name is required.")
            else:
                for s in data["students"]:
                    if s["roll_no"] == g_roll:
                        s["grades"][g_subject] = g_marks
                        save_data(data)
                        st.success(f"✓ {g_subject}: {g_marks} saved for {s['name']}.")
                        break
    st.markdown('</div>', unsafe_allow_html=True)

# ── Tab 4: Student Profile ────────────────────────────────────────────────────
with tabs[3]:
    st.markdown('<div class="card"><div class="card-title">Student Profile Lookup</div>', unsafe_allow_html=True)

    if not data["students"]:
        st.info("No students registered yet.")
    else:
        student_options2 = {f"{s['name']} ({s['roll_no']})": s["roll_no"] for s in data["students"]}
        sel2 = st.selectbox("Select Student", list(student_options2.keys()), key="view_student")
        roll_lookup = student_options2[sel2]

        for s in data["students"]:
            if s["roll_no"] == roll_lookup:
                grades = s.get("grades", {})
                avg = sum(grades.values()) / len(grades) if grades else None

                grade_html = "".join(
                    f'<span class="grade-chip">{subj}: {mark}</span>'
                    for subj, mark in grades.items()
                ) if grades else "<span style='color:#4B5563;font-size:0.85rem'>No grades yet</span>"

                avg_html = f'<span class="avg-badge">{avg:.2f}</span>' if avg is not None else \
                           "<span style='color:#4B5563;font-size:0.85rem'>—</span>"

                st.markdown(f"""
                <div class="detail-card">
                  <div class="detail-row">
                    <span class="detail-key">Name</span>
                    <span class="detail-val">{s['name']}</span>
                  </div>
                  <div class="detail-row">
                    <span class="detail-key">Roll No</span>
                    <span class="detail-val">{s['roll_no']}</span>
                  </div>
                  <div class="detail-row">
                    <span class="detail-key">Age</span>
                    <span class="detail-val">{s['age']}</span>
                  </div>
                  <div class="detail-row">
                    <span class="detail-key">Contact</span>
                    <span class="detail-val">{s['contact']}</span>
                  </div>
                  <div class="detail-row">
                    <span class="detail-key">Email</span>
                    <span class="detail-val">{s['email']}</span>
                  </div>
                  <div class="detail-row">
                    <span class="detail-key">Grades</span>
                    <span class="detail-val" style="text-align:right;max-width:60%">{grade_html}</span>
                  </div>
                  <div class="detail-row">
                    <span class="detail-key">Average</span>
                    <span class="detail-val">{avg_html}</span>
                  </div>
                </div>
                """, unsafe_allow_html=True)
                break
    st.markdown('</div>', unsafe_allow_html=True)

# ── Tab 5: Teacher Profile ────────────────────────────────────────────────────
with tabs[4]:
    st.markdown('<div class="card"><div class="card-title">Teacher Profile Lookup</div>', unsafe_allow_html=True)

    if not data["teachers"]:
        st.info("No teachers registered yet.")
    else:
        teacher_options = {f"{t['name']} ({t['emp_id']})": t["emp_id"] for t in data["teachers"]}
        sel_t = st.selectbox("Select Teacher", list(teacher_options.keys()), key="view_teacher")
        emp_lookup = teacher_options[sel_t]

        for t in data["teachers"]:
            if t["emp_id"] == emp_lookup:
                st.markdown(f"""
                <div class="detail-card">
                  <div class="detail-row">
                    <span class="detail-key">Name</span>
                    <span class="detail-val">{t['name']}</span>
                  </div>
                  <div class="detail-row">
                    <span class="detail-key">Employee ID</span>
                    <span class="detail-val">{t['emp_id']}</span>
                  </div>
                  <div class="detail-row">
                    <span class="detail-key">Age</span>
                    <span class="detail-val">{t['age']}</span>
                  </div>
                  <div class="detail-row">
                    <span class="detail-key">Contact</span>
                    <span class="detail-val">{t['contact']}</span>
                  </div>
                  <div class="detail-row">
                    <span class="detail-key">Subject</span>
                    <span class="detail-val">{t['subject']}</span>
                  </div>
                  <div class="detail-row">
                    <span class="detail-key">Email</span>
                    <span class="detail-val">{t['email']}</span>
                  </div>
                </div>
                """, unsafe_allow_html=True)
                break
    st.markdown('</div>', unsafe_allow_html=True)

# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown("""
<div style="text-align:center; color:#1F2130; font-size:0.78rem; padding: 3rem 0 1rem;">
  ACADEMY · School Management System
</div>
""", unsafe_allow_html=True)