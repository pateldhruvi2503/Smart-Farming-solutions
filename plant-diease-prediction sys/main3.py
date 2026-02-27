import os
from model3 import *
from PIL import Image
import streamlit as st
import subprocess

model_path3 = "/Users/dhruvi/Downloads/Projects/winter_internship_amnex/crop_yield/crop_model.h5"
model3 = load_model3(model_path3)


def load_image3(file):
    image = Image.open(file)
    image.save('image.jpeg')
    return image
 
def main():
    # Main Streamlit code
    # st.title("Building Semantic Segmentation App")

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
    st.title("Plant Disease Detection App")

    # Upload image through Streamlit
    file = st.file_uploader("Choose an image", type=["jpg", "jpeg", "png"])

    # Check if an image is uploaded
    if file is None:
        st.text("Please upload an image file")
    else:
        
        uploaded_img = load_image3(file)

        

        # Make predictions
        predicted_class3 = predict_image3(model3, "image.jpeg", class_labels)
        

        st.image(uploaded_img, use_column_width=True, width = 50, caption= predicted_class3)
    
        
        

        os.remove('image.jpeg')
        
        # class_names = ['Building', 'Background']

        # predicted_class = class_names[np.argmax(predictions)]

        # st.write("Predicted Image:", predicted_class)

        
        # if predicted_class == 'Building':
        #     st.balloons()
        #     st.sidebar.success("Building Detected!")

        # elif predicted_class == 'Background':
        #     st.sidebar.warning("Background Detected!")


if __name__ == "__main__":
    main()