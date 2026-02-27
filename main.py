import os
from PIL import Image
import streamlit as st
import pandas as pd
import numpy as np
import subprocess
import main1
import main2
import main3   

def main():
    # Add a title and border to the page
    st.title("AGRICULTURE APP")
    st.markdown("---")
#Add a border around the whole page
    st.markdown(
        """
        <style>
        .stButton > button {
            border: 2px solid black !important;
            border-radius: 5px !important;
            margin: 5px; /* Add margin to separate buttons */
        }
        </style>
        """,
        unsafe_allow_html=True
    )
    # Display app selection buttons
    if st.button('Crop Recommendation App'):
        subprocess.run(["streamlit", "run", "main1.py"])

    if st.button('Fertilizer Prediction App'):
        subprocess.run(["streamlit", "run", "main2.py"])

    if st.button('Plant Disease Prediction App'):
        subprocess.run(["streamlit", "run", "main3.py"])

if __name__ == "__main__":
    main()


