import streamlit as st


def style_background_home():
    st.markdown("""
        <style>
            .stApp {
                background: #5865F2 !important;
            }

            .stApp div[data-testid="stColumn"] {
                background-color: #E0E3FF !important;
                padding: 2.5rem !important;
                border-radius: 5rem !important;
            }
        </style>
    """, unsafe_allow_html=True)


def style_background_dashboard():
    st.markdown("""
        <style>
            .stApp {
                background: #E0E3FF !important;
            }
        </style>
    """, unsafe_allow_html=True)


def style_base_layout():
    st.markdown("""
        <style>

        @import url('https://fonts.googleapis.com/css2?family=Climate+Crisis&display=swap');
        @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@100..900&display=swap');

        /* Hide Streamlit Header */
        #MainMenu,
        footer,
        header {
            visibility: hidden;
            height: 0 !important;
        }

        [data-testid="stHeader"] {
            display: none !important;
        }

        /* Top Padding */
        .block-container {
            padding-top: 0.5rem;
        }

        /* ---------- HEADINGS ---------- */

        h1 {
          font-family: 'Climate Crisis', sans-serif !important;
          font-size: 3rem !important;
         line-height: 1.1 !important;
         margin-bottom: 0rem !important;
        }

        h2 {
            font-family: 'Outfit', sans-serif !important;
            font-size: 2rem !important;
            font-weight: 700 !important;
            line-height: 1.1 !important;
            margin-bottom: 0rem !important;
            color: #000000 !important;
        }

        h3,
        h4,
        h5,
        h6 {
            font-family: 'Outfit', sans-serif !important;
            color: #000000 !important;
            font-weight: 600 !important;
        }

        p {
            font-family: 'Outfit', sans-serif !important;
        }

        /* Fix Button Text */
        .stButton button p {
            color: inherit !important;
            font-family: 'Outfit', sans-serif !important;
            margin: 0 !important;
        }

        /* ---------- PRIMARY BUTTON ---------- */

        button[kind="primary"] {
            border-radius: 1.5rem !important;
            background-color: #5855F2 !important;
            color: white !important;
            border: none !important;
            padding: 10px 20px !important;
            transition: transform 0.25s ease-in-out !important;
        }

        /* ---------- SECONDARY BUTTON ---------- */

        button[kind="secondary"] {
            border-radius: 1.5rem !important;
            background-color: #EB459E !important;
            color: white !important;
            border: none !important;
            padding: 10px 20px !important;
            transition: transform 0.25s ease-in-out !important;
        }

        /* ---------- TERTIARY BUTTON ---------- */

        button[kind="tertiary"] {
            border-radius: 1.5rem !important;
            background-color: black !important;
            color: white !important;
            border: none !important;
            padding: 10px 20px !important;
            transition: transform 0.25s ease-in-out !important;
        }

        /* Keep button labels white */
        button[kind="primary"] p,
        button[kind="secondary"] p,
        button[kind="tertiary"] p {
            color: inherit !important;
        }

        /* Hover Effect */
        button:hover {
            transform: scale(1.05);
        }

        </style>
    """, unsafe_allow_html=True)