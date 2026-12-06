import streamlit as st
import pandas as pd
from evaluator import evaluate_answer

# PAGE CONFIGURATION
st.set_page_config(
    page_title="EvalGenius AI",
    page_icon="🤖",
    layout="wide"
)

# SESSION STATE INITIALIZATION
defaults = {
    "question_saved": "",
    "reference_saved": "",
    "answer_a_saved": "",
    "answer_b_saved": "",
    "answer_c_saved": "",
    "results": None,
    "notice": ""
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# SAVE ALL INPUTS BEFORE NAVIGATION
def save_all_inputs():
    input_mapping = {
        "question_input": "question_saved",
        "reference_input": "reference_saved",
        "answer_a_input": "answer_a_saved",
        "answer_b_input": "answer_b_saved",
        "answer_c_input": "answer_c_saved"
    }

    for widget_key, saved_key in input_mapping.items():
        if widget_key in st.session_state:
            st.session_state[saved_key] = st.session_state[widget_key]


# SAVE INDIVIDUAL INPUT
def save_input(widget_key, saved_key):
    st.session_state[saved_key] = st.session_state[widget_key]


# RESTORE INPUT VALUES
widget_defaults = {
    "question_input": "question_saved",
    "reference_input": "reference_saved",
    "answer_a_input": "answer_a_saved",
    "answer_b_input": "answer_b_saved",
    "answer_c_input": "answer_c_saved"
}

for widget_key, saved_key in widget_defaults.items():
    st.session_state[widget_key] = st.session_state[saved_key]


# CUSTOM CSS
st.markdown("""
<style>

.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"] {
    background: linear-gradient(
        135deg, #080d1c, #111a32, #17132d
    ) !important;
    color: #ffffff !important;
}

[data-testid="stMainBlockContainer"] {
    background: transparent !important;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1200px;
}

.stApp h1,
.stApp h2,
.stApp h3,
.stApp p,
.stApp label,
[data-testid="stMarkdownContainer"] {
    color: #F1F5F9 !important;
}

[data-testid="stHeader"] {
    background: transparent !important;
}

.hero {
    background: linear-gradient(120deg, #172554, #4c1d95);
    padding: 35px;
    border-radius: 18px;
    text-align: center;
    margin-bottom: 25px;
    border: 1px solid #475569;
}

.hero h1 {
    color: #ffffff !important;
    font-size: 42px;
    font-weight: bold;
    margin: 0;
}

.hero p {
    color: #dbeafe !important;
    font-size: 16px;
    margin-top: 10px;
}

section[data-testid="stSidebar"],
section[data-testid="stSidebar"] > div {
    background: #111827 !important;
}

section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] span,
section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3 {
    color: #e2e8f0 !important;
}

section[data-testid="stSidebar"] .stRadio label,
section[data-testid="stSidebar"] .stRadio label p {
    color: #e2e8f0 !important;
}

.section-title {
    color: #a5b4fc !important;
    font-size: 24px;
    font-weight: bold;
    margin-top: 25px;
    margin-bottom: 15px;
}

[data-testid="stMetric"] {
    background: linear-gradient(
        135deg, #1e293b, #312e81
    ) !important;
    border: 1px solid #475569;
    padding: 20px;
    border-radius: 15px;
}

[data-testid="stMetricLabel"],
[data-testid="stMetricLabel"] p {
    color: #cbd5e1 !important;
}

[data-testid="stMetricValue"] {
    color: #ffffff !important;
}

.stTextArea label,
[data-testid="stWidgetLabel"],
[data-testid="stWidgetLabel"] p {
    color: #c7d2fe !important;
    font-weight: 600 !important;
}

.stTextArea textarea {
    background-color: #111827 !important;
    color: #ffffff !important;
    border: 1px solid #475569 !important;
    border-radius: 10px !important;
}

.stTextArea textarea::placeholder {
    color: #94a3b8 !important;
}

.stButton > button,
.stDownloadButton > button {
    background: linear-gradient(
        90deg, #4f46e5, #9333ea
    ) !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 12px 25px;
    font-weight: bold;
    width: 100%;
}

.stButton > button:hover,
.stDownloadButton > button:hover {
    background: linear-gradient(
        90deg, #6366f1, #a855f7
    ) !important;
    border: 1px solid #c4b5fd !important;
}

.custom-message {
    background: linear-gradient(
        135deg, #1e293b, #312e81
    ) !important;
    color: #ffffff !important;
    padding: 16px 20px;
    border: 1px solid #6366f1;
    border-radius: 12px;
    margin: 12px 0;
    font-size: 15px;
    font-weight: 500;
}

.custom-message p {
    color: #ffffff !important;
    margin: 0;
}

[data-testid="stExpander"] {
    background: #172033 !important;
    border: 1px solid #475569;
    border-radius: 10px;
}

[data-testid="stDataFrame"] {
    border: 1px solid #475569;
    border-radius: 10px;
}

.footer {
    text-align: center;
    color: #94a3b8 !important;
    padding: 25px;
    margin-top: 35px;
}

.footer p {
    color: #94a3b8 !important;
}

</style>
""", unsafe_allow_html=True)


# SIDEBAR NAVIGATION
with st.sidebar:

    st.markdown("## 🤖 EvalGenius AI")
    st.markdown("---")
    st.markdown("### Navigation")

    page = st.radio(
        "Go to",
        [
            "🏠 Dashboard",
            "📝 Answer Evaluation",
            "📊 Performance Analysis"
        ],
        key="navigation",
        on_change=save_all_inputs,
        label_visibility="collapsed"
    )

    st.markdown("---")

    st.markdown("""
    <div style="
        background: linear-gradient(135deg, #312e81, #4c1d95);
        color: white;
        padding: 15px;
        border-radius: 12px;
        border: 1px solid #6366f1;
        font-size: 14px;
        text-align: center;
    ">
        🤖 AI-Powered Answer Evaluation System
    </div>
    """, unsafe_allow_html=True)


# COMMON HEADER
st.markdown("""
<div class="hero">
    <h1>EvalGenius AI</h1>
    <p>AI-Powered Answer Evaluation Platform</p>
</div>
""", unsafe_allow_html=True)


# PAGE 1: DASHBOARD
if page == "🏠 Dashboard":

    st.markdown(
        '<div class="section-title">Dashboard Overview</div>',
        unsafe_allow_html=True
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Total Models", "3", "Ready")

    with col2:
        st.metric("Evaluation Metrics", "5", "Active")

    with col3:
        st.metric("Evaluation Status", "Ready", "System Online")

    st.markdown("---")

    st.subheader("Welcome to EvalGenius AI!")

    st.write(
        "Evaluate and compare answers from three AI models "
        "using reference alignment, relevance, clarity "
        "and instruction following."
    )

    st.markdown("""
    <div class="custom-message">
        Go to Answer Evaluation from the sidebar to begin.
    </div>
    """, unsafe_allow_html=True)


# PAGE 2: ANSWER EVALUATION
elif page == "📝 Answer Evaluation":

    st.markdown(
        '<div class="section-title">📝 Evaluation Setup</div>',
        unsafe_allow_html=True
    )

    # NEW EVALUATION BUTTON
    if st.button("➕ New Evaluation", key="new_evaluation"):

        # CLEAR SAVED INPUTS
        st.session_state.question_saved = ""
        st.session_state.reference_saved = ""
        st.session_state.answer_a_saved = ""
        st.session_state.answer_b_saved = ""
        st.session_state.answer_c_saved = ""

        # CLEAR WIDGET INPUTS
        st.session_state.question_input = ""
        st.session_state.reference_input = ""
        st.session_state.answer_a_input = ""
        st.session_state.answer_b_input = ""
        st.session_state.answer_c_input = ""

        # CLEAR OLD RESULTS AND MESSAGE
        st.session_state.results = None
        st.session_state.notice = ""

        st.rerun()

    st.caption(
        "Click New Evaluation to clear previous answers "
        "and start a fresh evaluation."
    )

    question = st.text_area(
        "Enter Question",
        placeholder="Enter the question here...",
        height=100,
        key="question_input",
        on_change=save_input,
        args=("question_input", "question_saved")
    )

    reference = st.text_area(
        "Enter Reference Answer",
        placeholder="Enter the correct reference answer...",
        height=130,
        key="reference_input",
        on_change=save_input,
        args=("reference_input", "reference_saved")
    )

    st.markdown(
        '<div class="section-title">🤖 Model Responses</div>',
        unsafe_allow_html=True
    )

    col1, col2, col3 = st.columns(3)

    with col1:

        st.markdown("### 🔵 Model A")

        answer_a = st.text_area(
            "Model A Answer",
            placeholder="Enter Model A response...",
            height=180,
            key="answer_a_input",
            on_change=save_input,
            args=("answer_a_input", "answer_a_saved")
        )

    with col2:

        st.markdown("### 🟣 Model B")

        answer_b = st.text_area(
            "Model B Answer",
            placeholder="Enter Model B response...",
            height=180,
            key="answer_b_input",
            on_change=save_input,
            args=("answer_b_input", "answer_b_saved")
        )

    with col3:

        st.markdown("### 🟢 Model C")

        answer_c = st.text_area(
            "Model C Answer",
            placeholder="Enter Model C response...",
            height=180,
            key="answer_c_input",
            on_change=save_input,
            args=("answer_c_input", "answer_c_saved")
        )

    st.markdown("---")

    if st.button("🚀 Evaluate All Models"):

        # GET LATEST INPUT VALUES
        question = st.session_state.question_input
        reference = st.session_state.reference_input
        answer_a = st.session_state.answer_a_input
        answer_b = st.session_state.answer_b_input
        answer_c = st.session_state.answer_c_input

        # SAVE ALL INPUTS
        save_all_inputs()

        if not question.strip() or not reference.strip():

            st.session_state.notice = (
                "Please enter both the question and reference answer."
            )

        elif (
            not answer_a.strip()
            or not answer_b.strip()
            or not answer_c.strip()
        ):

            st.session_state.notice = (
                "Please enter responses for all three models."
            )

        else:

            try:

                st.session_state.results = {
                    "Model A": evaluate_answer(
                        question, reference, answer_a
                    ),
                    "Model B": evaluate_answer(
                        question, reference, answer_b
                    ),
                    "Model C": evaluate_answer(
                        question, reference, answer_c
                    )
                }

                st.session_state.notice = (
                    "Evaluation completed successfully! "
                    "Go to Performance Analysis to view your results."
                )

            except Exception as e:

                st.session_state.notice = (
                    f"Evaluation error: {str(e)}"
                )

    # DISPLAY ONE MESSAGE ONLY
    if st.session_state.notice:

        st.markdown(
            f"""
            <div class="custom-message">
                {st.session_state.notice}
            </div>
            """,
            unsafe_allow_html=True
        )


# PAGE 3: PERFORMANCE ANALYSIS
elif page == "📊 Performance Analysis":

    st.markdown(
        '<div class="section-title">📊 Performance Analysis</div>',
        unsafe_allow_html=True
    )

    if st.session_state.results is None:

        st.markdown("""
        <div class="custom-message">
            No evaluation results available yet.<br><br>
            First go to Answer Evaluation and evaluate all three models.
        </div>
        """, unsafe_allow_html=True)

    else:

        results = st.session_state.results

        scores = {
            model: data["Overall Score"]
            for model, data in results.items()
        }

        best_model = max(scores, key=scores.get)

        st.markdown("### Overall Model Scores")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Model A Score",
                f"{scores['Model A']}%"
            )

        with col2:
            st.metric(
                "Model B Score",
                f"{scores['Model B']}%"
            )

        with col3:
            st.metric(
                "Model C Score",
                f"{scores['Model C']}%"
            )

        st.markdown(f"""
        <div class="custom-message">
            🏆 Best Performing Model: {best_model}
        </div>
        """, unsafe_allow_html=True)

        # DETAILED METRICS
        st.markdown(
            '<div class="section-title">Detailed Evaluation Metrics</div>',
            unsafe_allow_html=True
        )

        df = pd.DataFrame(results).T

        st.dataframe(
            df,
            use_container_width=True
        )

        # DOWNLOAD EVALUATION REPORT
        st.markdown("### 📥 Download Evaluation Report")

        csv_data = df.to_csv().encode("utf-8")

        st.download_button(
            label="⬇️ Download Report (CSV)",
            data=csv_data,
            file_name="EvalGenius_Evaluation_Report.csv",
            mime="text/csv",
            key="download_report"
        )

        # BAR CHART
        st.markdown(
            '<div class="section-title">Model Performance Comparison</div>',
            unsafe_allow_html=True
        )

        chart_data = pd.DataFrame({
            "Model": list(scores.keys()),
            "Overall Score": list(scores.values())
        })

        st.bar_chart(
            chart_data.set_index("Model"),
            y="Overall Score"
        )

        # MODEL-WISE ANALYSIS
        st.markdown(
            '<div class="section-title">Model-wise Analysis</div>',
            unsafe_allow_html=True
        )

        for model, metrics in results.items():

            with st.expander(
                f"📌 {model} - Detailed Analysis"
            ):

                for metric, score in metrics.items():

                    st.write(f"**{metric}:** {score}")

                    if metric != "Overall Score":

                        st.progress(
                            min(max(float(score), 0), 100) / 100
                        )

        st.caption(
            "Note: Scores are based on simple text-based evaluation "
            "heuristics and are not verified factual accuracy."
        )


# FOOTER
st.markdown("""
<div class="footer">
    <p>EvalGenius AI | Intelligent Answer Evaluation System</p>
    <p>Built for AI-powered academic assessment</p>
</div>
""", unsafe_allow_html=True)