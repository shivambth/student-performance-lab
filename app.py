import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(page_title="Student Performance Lab", page_icon="📊", layout="wide")

# A small CSS layer gives the dashboard a soft 3D / glass-card appearance.
st.markdown("""
<style>
.stApp {
    background: radial-gradient(circle at 12% 8%, #202b55 0, #10172d 34%, #090e1d 78%);
    color: #eef2ff;
}
[data-testid="stHeader"] { background: transparent; }
.block-container { padding-top: 2rem; padding-bottom: 3rem; }
.hero {
    padding: 28px 30px; border-radius: 22px;
    background: linear-gradient(125deg, rgba(69,91,180,.42), rgba(112,62,160,.22));
    border: 1px solid rgba(255,255,255,.16);
    box-shadow: 0 18px 40px rgba(0,0,0,.28), inset 0 1px 0 rgba(255,255,255,.12);
    margin-bottom: 22px;
}
.hero h1 { margin: 0; color: #ffffff; font-size: 2.2rem; }
.hero p { color: #cbd5ff; margin: 8px 0 0 0; }
div[data-testid="stMetric"] {
    background: linear-gradient(145deg, rgba(39,54,97,.88), rgba(22,31,58,.88));
    padding: 18px 20px; border-radius: 18px;
    border: 1px solid rgba(255,255,255,.13);
    box-shadow: 0 12px 24px rgba(0,0,0,.22), inset 0 1px 0 rgba(255,255,255,.1);
}
div[data-testid="stMetric"] label { color: #bdc9f5 !important; }
div[data-testid="stMetric"] [data-testid="stMetricValue"] { color: #ffffff; }
h2, h3 { color: #f2f5ff; }
div[data-testid="stDataFrame"] { border-radius: 14px; overflow: hidden; }
.note {
    color: #bdc9e8; font-size: .9rem; padding: 12px 15px;
    border-left: 3px solid #8b9cff; background: rgba(91,112,190,.12);
    border-radius: 8px;
}
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_sample():
    return pd.read_csv(Path(__file__).with_name("student_data.csv"))

st.markdown("""
<div class="hero">
  <h1>📊 Student Performance Lab</h1>
  <p>Explore how study habits, attendance and sleep relate to student scores.</p>
</div>
""", unsafe_allow_html=True)

st.sidebar.title("⚙️ Dashboard controls")
st.sidebar.caption("Filter the sample dataset below.")
uploaded = st.sidebar.file_uploader("Upload your own CSV (optional)", type=["csv"])

if uploaded is not None:
    data = pd.read_csv(uploaded)
    source_label = "Uploaded CSV"
else:
    data = load_sample()
    source_label = "Included sample dataset"

required = ["student_id", "study_hours_per_day", "attendance_percent",
            "sleep_hours", "participation", "final_score"]
missing = [col for col in required if col not in data.columns]
if missing:
    st.error("Your CSV is missing these required columns: " + ", ".join(missing))
    st.stop()

for col in ["study_hours_per_day", "attendance_percent", "sleep_hours", "final_score"]:
    data[col] = pd.to_numeric(data[col], errors="coerce")
data = data.dropna(subset=["study_hours_per_day", "attendance_percent", "sleep_hours", "final_score"])
data = data[(data["final_score"] >= 0) & (data["final_score"] <= 100)]
data = data[(data["attendance_percent"] >= 0) & (data["attendance_percent"] <= 100)]

st.sidebar.markdown("---")
min_score, max_score = st.sidebar.slider("Final score range", 0, 100, (0, 100))
groups = ["Low", "Medium", "High"]
available_groups = [g for g in groups if g in data["participation"].astype(str).unique()]
selected_groups = st.sidebar.multiselect("Participation level", available_groups, default=available_groups)

filtered = data[
    data["final_score"].between(min_score, max_score) &
    data["participation"].astype(str).isin(selected_groups)
]

if filtered.empty:
    st.warning("No students match these filters. Try widening the score range.")
    st.stop()

avg_score = filtered["final_score"].mean()
avg_att = filtered["attendance_percent"].mean()
avg_study = filtered["study_hours_per_day"].mean()
pass_rate = (filtered["final_score"] >= 40).mean() * 100

m1, m2, m3, m4 = st.columns(4)
m1.metric("Students", f"{len(filtered):,}")
m2.metric("Average score", f"{avg_score:.1f}/100")
m3.metric("Average attendance", f"{avg_att:.1f}%")
m4.metric("Pass rate", f"{pass_rate:.1f}%")

st.markdown("## 🔎 Explore the patterns")
left, right = st.columns(2)
with left:
    fig1 = px.scatter(
        filtered, x="study_hours_per_day", y="final_score",
        color="participation", size="attendance_percent",
        hover_name="student_id",
        labels={"study_hours_per_day": "Study hours per day", "final_score": "Final score"},
        title="Study time vs final score",
        color_discrete_sequence=["#8ea0ff", "#c39bff", "#65d6d1"]
    )
    fig1.update_layout(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)",
                       plot_bgcolor="rgba(0,0,0,0)", legend_title_text="Participation")
    st.plotly_chart(fig1, use_container_width=True)

with right:
    fig2 = px.histogram(
        filtered, x="final_score", nbins=15,
        title="Distribution of final scores",
        labels={"final_score": "Final score"},
        color_discrete_sequence=["#9b8cff"]
    )
    fig2.update_layout(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)",
                       plot_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig2, use_container_width=True)

left2, right2 = st.columns(2)
with left2:
    grouped = filtered.groupby("participation", as_index=False)["final_score"].mean()
    fig3 = px.bar(grouped, x="participation", y="final_score",
                  title="Average score by participation",
                  labels={"participation": "Participation", "final_score": "Average score"},
                  color="participation",
                  color_discrete_sequence=["#8ea0ff", "#c39bff", "#65d6d1"])
    fig3.update_layout(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)",
                       plot_bgcolor="rgba(0,0,0,0)", showlegend=False)
    st.plotly_chart(fig3, use_container_width=True)

with right2:
    fig4 = px.scatter(
        filtered, x="attendance_percent", y="final_score",
        color="sleep_hours", hover_name="student_id",
        title="Attendance vs final score",
        labels={"attendance_percent": "Attendance (%)", "final_score": "Final score",
                "sleep_hours": "Sleep hours"},
        color_continuous_scale="Purples"
    )
    fig4.update_layout(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)",
                       plot_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig4, use_container_width=True)

st.markdown("## 🧠 Quick observations")
best_group = grouped.sort_values("final_score", ascending=False).iloc[0]
st.markdown(
    f'<div class="note">In the currently filtered data, the <b>{best_group["participation"]}</b> '
    f'participation group has the highest average score ({best_group["final_score"]:.1f}). '
    f'This is an observed pattern in this dataset, not proof that participation alone causes higher marks.</div>',
    unsafe_allow_html=True
)

st.markdown("## 📋 Student records")
st.dataframe(filtered, use_container_width=True, hide_index=True)
csv_bytes = filtered.to_csv(index=False).encode("utf-8")
st.download_button("⬇️ Download filtered data", data=csv_bytes,
                   file_name="filtered_student_performance.csv", mime="text/csv")

st.caption(f"Data source: {source_label}. The included 120-row dataset is synthetic and created for practice; it is not real student data.")
