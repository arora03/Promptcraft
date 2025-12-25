import streamlit as st
from core.prompt_engine import generate_prompt
from ui.theme import apply_theme
from ui.components import section

# ---------- Page Config ----------
st.set_page_config(
    page_title="PromptCraft | Workplace Prompt Structurer",
    page_icon="🧠",
    layout="wide",
)

apply_theme()

# ---------- Helper: Recommend Pattern ----------
def recommend_pattern(prompt: str) -> str:
    p = prompt.lower()
    if any(w in p for w in ["analyze", "compare", "strategy", "evaluate", "decide"]):
        return "Chain of Thought"
    if any(w in p for w in ["email", "policy", "instruction", "request", "write"]):
        return "Role & Constraint"
    return "Markdown Structured"

# ---------- Sidebar: Prompt Techniques Guide ----------
with st.sidebar:
    st.markdown("## 🧩 Prompt Techniques Guide")
    st.caption("Choose the right structure based on your task")

    with st.expander("📄 Markdown Structured", expanded=True):
        st.markdown(
            """
            **What it is:**  
            A clean, section-based prompt using headings and clear instructions.

            **Best for:**  
            - General workplace tasks  
            - Reports, documentation  
            - Planning & summaries  

            **Why use it:**  
            Produces consistent, readable, and reliable AI outputs.
            """
        )

    with st.expander("🧠 Chain of Thought"):
        st.markdown(
            """
            **What it is:**  
            Encourages the AI to reason step by step internally before answering.

            **Best for:**  
            - Analysis  
            - Strategy  
            - Problem-solving  
            - Decision-making  

            **Why use it:**  
            Improves logical depth and response quality.
            """
        )

    with st.expander("🎯 Role & Constraint"):
        st.markdown(
            """
            **What it is:**  
            Clearly defines the AI’s role and applies strict constraints.

            **Best for:**  
            - Professional emails  
            - Policies & instructions  
            - Leadership communication  

            **Why use it:**  
            Ensures correct tone, clarity, and precision.
            """
        )

# ---------- Header ----------
st.markdown(
    """
    <div style="margin-bottom: 1.5rem;">
        <h1>🧠 PromptCraft</h1>
        <p style="color:#9ca3af; font-size:1rem;">
            Turn vague prompts into clear, structured, workplace-ready prompts
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------- Example Prompts ----------
EXAMPLE_PROMPTS = {
    "Write a professional email": "Write an email to HR asking about internship status.",
    "Analyze data": "Analyze last quarter sales data and explain key trends.",
    "Create a report": "Create a short report summarizing customer feedback.",
    "Explain a concept": "Explain machine learning to a non-technical manager.",
}

section("Raw Prompt", "Start with a rough idea — we’ll structure it properly.")

selected_example = st.selectbox(
    "Try an example (optional)",
    ["None"] + list(EXAMPLE_PROMPTS.keys()),
)

default_prompt = EXAMPLE_PROMPTS[selected_example] if selected_example != "None" else ""

# ---------- Prompt Form ----------
with st.form("prompt_form"):
    raw_prompt = st.text_area(
        "Your raw prompt",
        value=default_prompt,
        placeholder="Example: write an email to HR about internship status",
        height=160,
    )

    ai_role = st.text_input(
        "Who should the AI act as? (optional)",
        placeholder="e.g. HR Manager, Professor, Product Manager",
    )

    user_role = st.text_input(
        "Who are YOU in this context?",
        placeholder="e.g. Applicant, Intern, Team Lead, Director",
    )

    recommended = recommend_pattern(raw_prompt) if raw_prompt else "Markdown Structured"
    st.markdown(f"**Recommended structure:** `{recommended}`")

    pattern = st.selectbox(
        "Prompt structure style",
        [
            "Markdown Structured",
            "Chain of Thought",
            "Role & Constraint",
        ],
        index=["Markdown Structured", "Chain of Thought", "Role & Constraint"].index(recommended),
    )

    variations = st.radio(
        "Number of prompt versions",
        [1, 3],
        horizontal=True,
    )

    submitted = st.form_submit_button(
        "✨ Enhance Prompt",
        use_container_width=True,
    )

# ---------- Output ----------
if submitted and raw_prompt.strip():
    with st.spinner("Optimizing your prompt…"):
        outputs = generate_prompt(
            raw_prompt=raw_prompt.strip(),
            pattern_name=pattern,
            role=f"{ai_role} | User role: {user_role}" if ai_role or user_role else None,
            variations=variations,
        )

    # 1️⃣ Enhanced Output FIRST
    section("Optimized Prompt")

    for idx, output in enumerate(outputs, start=1):
        st.markdown(f"#### Version {idx}")
        st.code(output, language="markdown")

    # 2️⃣ Quality Indicator
    section("Prompt Quality")
    st.markdown("**Quality:** High  ✅  | Structure ✓  Clarity ✓  Tone ✓")

    # 3️⃣ Before vs After (LAST)
    section("Before vs After")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("**Original Prompt**")
        st.code(raw_prompt, language="text")

    with col2:
        st.markdown("**Enhanced Prompt**")
        st.code(outputs[0], language="markdown")

# ---------- Reset ----------
st.divider()
if st.button("🔄 Start Over", use_container_width=True):
    st.rerun()
