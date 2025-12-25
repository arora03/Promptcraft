import streamlit as st

def apply_theme():
    st.markdown(
        """
        <style>
        /* App background */
        .stApp {
            background-color: #0f172a;
            color: #e5e7eb;
        }

        /* Headings */
        h1, h2, h3 {
            color: #f8fafc;
        }

        /* Text inputs & text areas */
        textarea, input {
            background-color: #020617 !important;
            color: #e5e7eb !important;
            border-radius: 10px !important;
            border: 1px solid #1e293b !important;
        }

        /* Select & radio */
        div[data-baseweb="select"],
        div[data-baseweb="radio"] {
            background-color: #020617 !important;
            border-radius: 10px;
        }

        /* Buttons */
        .stButton > button {
            background-color: #3b82f6;
            color: white;
            border-radius: 10px;
            padding: 0.6rem 1rem;
            font-weight: 600;
        }

        .stButton > button:hover {
            background-color: #2563eb;
        }

        /* Output containers */
        div[data-testid="stContainer"] {
            background-color: #020617;
            border: 1px solid #1e293b;
            border-radius: 14px;
            padding: 1rem;
        }

        /* Remove Streamlit footer */
        footer {
            visibility: hidden;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )
