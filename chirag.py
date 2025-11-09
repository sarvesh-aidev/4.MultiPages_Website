import streamlit as st
from dotenv import load_dotenv
import os
from PIL import Image
import google.generativeai as genai

# Load environment variables
load_dotenv()

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

def get_gemini_response(input, image):
    model = genai.GenerativeModel('gemini-1.5-pro')
    if input != "":
        response = model.generate_content([input, image])
    else:
        response = model.generate_content(image)
    return response.text

# Configure the Streamlit app
st.set_page_config(page_title="PaPaTron: Baby Monitoring Robot", layout="wide")

# Sidebar navigation
st.sidebar.title("PaPaTron")
st.sidebar.header("Baby Monitoring Dashboard")
options = ["Baby Image Analysis", "Health Monitoring", "Cry Analysis", "Sleep Analysis"]
choice = st.sidebar.radio("Navigate", options)

# Main UI structure
st.title("PaPaTron: Baby Monitoring Robot")
st.write("Monitor and analyze your baby's health and behavior with advanced AI capabilities.")

def render_tab(tab_name, prompt_template):
    st.header(f"{tab_name}")
    st.subheader(f"{tab_name} Analysis")
    input_prompt = st.text_input("Input Prompt: ", value=prompt_template)
    uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png"])

    image = None
    if uploaded_file is not None:
        image = Image.open(uploaded_file)
        st.image(image, caption="Uploaded Image", use_column_width=True)

    submit = st.button("Submit")

    if submit:
        if image is not None:
            response = get_gemini_response(input_prompt, image)
            st.subheader("Generative Response:")
            st.write(response)
        else:
            st.warning("Please upload an image.")

if choice == "Baby Image Analysis":
    render_tab("Baby Image Analysis", "Analyze the baby\'s emotions, age, or other features based on the image.")

elif choice == "Health Monitoring":
    render_tab("Health Monitoring", "Provide health-related insights based on the baby\'s photo.")

elif choice == "Cry Analysis":
    render_tab("Cry Analysis", "Analyze and interpret the reasons behind the baby\'s crying.")

elif choice == "Sleep Analysis":
    render_tab("Sleep Analysis", "Evaluate the baby\'s sleep posture and environment.")
