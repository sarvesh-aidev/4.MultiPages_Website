import pandas as pd
import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv
import os
import base64

# Load environment variables
load_dotenv()

# Configure Genai Key
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

# Function to load Google Gemini Model and provide queries as response
def get_gemini_response(question, prompt):
    """
    Sends a request to the Gemini model with the given prompt and question.
    Args:
        question (str): The user's question.
        prompt (list): A list of context or instructions for the model.

    Returns:
        str: The response text from the model.
    """
    model = genai.GenerativeModel('gemini-pro')
    response = model.generate_content([prompt[0], question])
    return response.text

# Streamlit App
st.set_page_config(page_title="NCAP Scenario Generator", layout="wide")

# App title and description
st.title("NCAP Scenario Generator")
st.markdown("""
    Welcome to the NCAP Scenario Generator. Use this tool to generate and download a comprehensive list of NCAP scenarios.
""")

# Add a sidebar for additional options or navigation
st.sidebar.title("Options")
st.sidebar.markdown("Use the button below to generate NCAP scenarios.")

# Initialize session state for data storage
if 'df' not in st.session_state:
    st.session_state.df = pd.DataFrame(columns=['Serial Number', 'Scenario', 'Description'])

# Button for generating NCAP scenarios with description
if st.sidebar.button("Generate NCAP Scenarios"):
    with st.spinner('Generating NCAP scenarios...'):
        prompt_scenario = [
            """You are an expert in automotive safety testing. Generate a comprehensive and detailed list of NCAP scenarios.
            Include a variety of scenarios that are commonly tested in automotive safety evaluations. Format the output in a table 
            with the following columns:
            | Serial Number | Scenario | Description |
            Provide as many unique scenarios as possible, formatted in a clean, table-like structure. Ensure the 'Serial Number' 
            is a unique number starting from 1, 'Scenario' is a brief description of the test scenario, and 'Description' provides
            additional details or context about the scenario. Ensure the data is separated by '|' symbols.
            """
        ]
        question_scenario = "Generate a comprehensive list of NCAP scenarios similar to Car to Car stationary in NCAP AEB."
        response_scenario = get_gemini_response(question_scenario, prompt_scenario)

    # Process and display the output in table format
    response_lines = response_scenario.strip().split('\n')
    table_data = []

    # Assuming the first line is the header and needs to be skipped
    for line in response_lines[2:]:
        # Split by '|' and clean up each column
        columns = [col.strip() for col in line.split('|') if col.strip()]
        if len(columns) == 3:  # Check if the line has exactly 3 columns
            table_data.append(columns)

    # Convert parsed data to DataFrame
    if table_data:
        st.session_state.df = pd.DataFrame(table_data, columns=['Serial Number', 'Scenario', 'Description'])
        st.subheader("Generated NCAP Scenarios")

        # Display the download option
        csv = st.session_state.df.to_csv(index=False)
        st.download_button(
            label="Download CSV",
            data=csv,
            file_name='generated_ncap_scenarios.csv',
            mime='text/csv',
        )

        # Display the data in a table format with adjusted size and hidden index
        st.dataframe(st.session_state.df, height=600, width=1200, hide_index=True)

    else:
        st.error("Failed to parse the generated response. The response may not be in the expected format. Please try again or check the format.")

# Add some footer information
st.markdown("""
    ---
    **Note**: This tool uses the Google Gemini Model to generate the scenarios based on the given prompt.
""")
