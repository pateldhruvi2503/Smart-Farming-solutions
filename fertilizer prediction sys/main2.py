import os
from model2 import *
from PIL import Image
import streamlit as st
import subprocess

data_path2="/Users/dhruvi/Downloads/Projects/winter_internship_amnex/crop_yield/Fertilizer Prediction.csv"
df2=load_dataset2(data_path2)

model_path2 = "/Users/dhruvi/Downloads/Projects/winter_internship_amnex/crop_yield/RF.pkl"
model2 = load_model2(model_path2)

LE, OHE, df2 = preprocess_dataset2(df2)

 
def main():
    

    custom_style = (
    "<style>"
    "h1 {"
    "    font-size: 38px;"
    "    color: purple;"
    "    font-family: 'Times New Roman', Times, serif;"
    "}"
    "</style>"
)

    # Render the custom style
    st.markdown(custom_style, unsafe_allow_html=True)

    if st.button("Go back to Home Page"):
        subprocess.run(["streamlit", "run", "main.py"])
        
    # Display the title
    st.title("Fertilizer Recommendation App")

    # Upload image through Streamlit
    
    
    number1 = st.number_input('Temparature')
    number2 = st.number_input('Humidity')
    number3 = st.number_input('Moisture')
    number4 = st.number_input('Nitrogen')
    number5 = st.number_input('Potassium')
    number6 = st.number_input('Phosphorous')
   
    

    soil_options = ('Clayey', 'Loamy', 'Red', 'Sandy')

    # Create a selectbox for the user to choose a soil type
    selected_soil = st.selectbox('Soil Type', soil_options)

    # Create a list of binary values (0 or 1) based on the selected option
    binary_values1 = [1 if option == selected_soil else 0 for option in soil_options]


    crop_names=('Cotton', 'Ground Nuts',
       'Maize', 'Millets', 'Oil seeds',
       'Paddy', 'Pulses', 'Sugarcane',
       'Tobacco', 'Wheat')
    

    # Create a selectbox for the user to choose a soil type
    selected_crop = st.selectbox('Crop Type', crop_names)

    # Create a list of binary values (0 or 1) based on the selected option
    binary_values2 = [1 if option == selected_crop else 0 for option in crop_names]

    
    data2 = np.array([[number1, number2, number3, number4, number5, number6, *binary_values1, *binary_values2 ]])

    if st.button("Predict"):
        # Check if any field is empty
        if None in data2:
            st.warning("Please fill in all values.")
        else:
            predictions2 = predict2(LE, data2, model2)
            st.success(predictions2)
   

if __name__ == "__main__":
    main()