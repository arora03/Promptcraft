import streamlit as st

def section(title: str, description: str | None = None):
    st.markdown(f"### {title}")
    if description:
        st.markdown(
            f"<p style='color:#9ca3af; margin-top:-8px'>{description}</p>",
            unsafe_allow_html=True,
        )

def output_box(content: str):
    with st.container():
        st.markdown(content)
