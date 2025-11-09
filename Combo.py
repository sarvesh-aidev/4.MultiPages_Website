# import pandas as pd
# import streamlit as st
# import google.generativeai as genai
# from dotenv import load_dotenv
# import os
# import base64

# # Load environment variables
# load_dotenv()

# # Configure Genai Key
# genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

# # Function to load Google Gemini Model and provide queries as response
# def get_gemini_response(question, prompt):
#     """
#     Sends a request to the Gemini model with the given prompt and question.
#     Args:
#         question (str): The user's question.
#         prompt (list): A list of context or instructions for the model.

#     Returns:
#         str: The response text from the model.
#     """
#     model = genai.GenerativeModel('gemini-pro')
#     response = model.generate_content([prompt[0], question])
#     return response.text

# # Streamlit App
# st.set_page_config(page_title="NCAP Scenario Generator", layout="wide")

# # App title and description
# st.title("NCAP Scenario Generator")
# st.markdown("""
#     Welcome to the NCAP Scenario Generator. Use this tool to generate and download a comprehensive list of NCAP scenarios.
# """)

# # Add a sidebar for additional options or navigation
# st.sidebar.title("Options")
# st.sidebar.markdown("Use the button below to generate NCAP scenarios.")

# # Initialize session state for data storage
# if 'df' not in st.session_state:
#     st.session_state.df = pd.DataFrame(columns=['Serial Number', 'Scenario', 'Description'])

# # Button for generating NCAP scenarios with description
# if st.sidebar.button("Generate NCAP Scenarios"):
#     with st.spinner('Generating NCAP scenarios...'):
#         prompt_scenario = [
#             """You are an expert in automotive safety testing. Generate a comprehensive and detailed list of NCAP scenarios.
#             Include a variety of scenarios that are commonly tested in automotive safety evaluations. Format the output in a table 
#             with the following columns:
#             | Serial Number | Scenario | Description |
#             Provide as many unique scenarios as possible, formatted in a clean, table-like structure. Ensure the 'Serial Number' 
#             is a unique number starting from 1, 'Scenario' is a brief description of the test scenario, and 'Description' provides
#             additional details or context about the scenario. Ensure the data is separated by '|' symbols.
#             """
#         ]
#         question_scenario = "Generate a comprehensive list of NCAP scenarios similar to Car to Car stationary in NCAP AEB."
#         response_scenario = get_gemini_response(question_scenario, prompt_scenario)

#     # Process and display the output in table format
#     response_lines = response_scenario.strip().split('\n')
#     table_data = []

#     # Assuming the first line is the header and needs to be skipped
#     for line in response_lines[2:]:
#         # Split by '|' and clean up each column
#         columns = [col.strip() for col in line.split('|') if col.strip()]
#         if len(columns) == 3:  # Check if the line has exactly 3 columns
#             table_data.append(columns)

#     # Convert parsed data to DataFrame
#     if table_data:
#         st.session_state.df = pd.DataFrame(table_data, columns=['Serial Number', 'Scenario', 'Description'])
#         st.subheader("Generated NCAP Scenarios")

#         # Display the download option
#         csv = st.session_state.df.to_csv(index=False)
#         st.download_button(
#             label="Download CSV",
#             data=csv,
#             file_name='generated_ncap_scenarios.csv',
#             mime='text/csv',
#         )

#         # Display the data in a table format with adjusted size and hidden index
#         st.dataframe(st.session_state.df, height=600, width=1200)

#     else:
#         st.error("Failed to parse the generated response. The response may not be in the expected format. Please try again or check the format.")

# # New functionality: Generate NCAP Scenario Test Cases
# st.sidebar.header("Upload CSV for NCAP Test Cases")
# uploaded_file = st.sidebar.file_uploader("Upload CSV", type=["csv"])

# if uploaded_file:
#     try:
#         # Load the uploaded CSV file into a DataFrame
#         ncap_df = pd.read_csv(uploaded_file)
#         st.subheader("Uploaded CSV Data:")
#         st.dataframe(ncap_df)

#         # Input box for Serial Number
#         serial_number = st.text_input("Enter Serial Number to Generate Test Cases:")
        
#         # Button to generate test cases
#         if st.button("Generate NCAP Test Cases") and serial_number:
#             try:
#                 # Filter the row based on Serial Number
#                 selected_row = ncap_df[ncap_df['Serial Number'].astype(str) == serial_number]

#                 if not selected_row.empty:
#                     scenario = selected_row.iloc[0]['Scenario']
#                     description = selected_row.iloc[0]['Description']

#                     prompt_test_cases = [
#                         f"""We're aiming to create 10 test cases based on NCAP CCRs (Car-to-Car Rear Stationary) scenarios, 
#                         following a specific format:
#                          * Scenario: CCRs (consistent throughout)
#                          * Test Number: Sequential number for each test case
#                          * Operation: Detailed description of the test setup and conditions
#                          * Expectation: Expected behavior of the system under test
#                         Generate 10 test cases based on typical CCRs scenarios using the provided Scenario and Description:
#                         Scenario: {scenario}
#                         Description: {description}
#                         Format the output as follows:
#                         | Scenario | Test Number | Operation | Expectation |
#                         """
#                     ]

#                     question_test_cases = f"Generate test cases for Scenario: {scenario} and Description: {description}"
#                     response_test_cases = get_gemini_response(question_test_cases, prompt_test_cases)

#                     # Process and display the generated test cases
#                     response_lines = response_test_cases.strip().split('\n')
#                     table_data = []

#                     # Assuming the first line is the header and needs to be skipped
#                     for line in response_lines[2:]:
#                         # Split by '|' and clean up each column
#                         columns = [col.strip() for col in line.split('|') if col.strip()]
#                         if len(columns) == 4:  # Check if the line has exactly 4 columns
#                             table_data.append(columns)

#                     # Convert parsed data to DataFrame
#                     if table_data:
#                         test_cases_df = pd.DataFrame(table_data, columns=['Scenario', 'Test Number', 'Operation', 'Expectation'])
#                         st.subheader("Generated NCAP Test Cases")

#                         # Display the data in a table format
#                         st.dataframe(test_cases_df)

#                         # Display the download option for test cases
#                         csv = test_cases_df.to_csv(index=False)
#                         st.download_button(
#                             label="Download Test Cases CSV",
#                             data=csv,
#                             file_name='generated_ncap_test_cases.csv',
#                             mime='text/csv',
#                         )
#                     else:
#                         st.error("Failed to parse the generated response for test cases. Please check the format and try again.")
#                 else:
#                     st.error("No matching Serial Number found in the uploaded CSV file.")
#             except Exception as e:
#                 st.error(f"An error occurred while generating test cases: {e}")
#     except Exception as e:
#         st.error(f"An error occurred while processing the CSV file: {e}")
# else:
#     st.warning("Please upload a CSV file to generate NCAP test cases.")

# # Add some footer information
# st.markdown("""
#     ---
#     **Note**: This tool uses the Google Gemini Model to generate the scenarios based on the given prompt.
# """)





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

# App title and description with car and shield icon
st.title("🚗🛡️ NCAP Scenario Generator")
st.markdown("""
    Welcome to the NCAP Scenario Generator. Use this tool to generate and download a comprehensive list of NCAP scenarios.
""")

# Add a sidebar for additional options or navigation
st.sidebar.title("Options")
st.sidebar.markdown("Use the buttons below to generate NCAP scenarios and test cases.")

# Initialize session state for data storage
if 'df' not in st.session_state:
    st.session_state.df = pd.DataFrame(columns=['Serial Number', 'Scenario', 'Description'])

# Button for generating NCAP scenarios with description
if st.sidebar.button("📋 Generate NCAP Scenarios"):
    with st.spinner('Generating NCAP scenarios...'):
        prompt_scenario = [
            """You are an expert in automotive safety testing. Generate a comprehensive and detailed list of NCAP scenarios.
            Include a variety of scenarios that are commonly tested in automotive safety evaluations. Format the output in a table 
            with the following columns:
            | Serial Number | Scenario | Description |
            Provide as many unique scenarios as possible, formatted in a clean, table-like structure. Ensure the 'Serial Number' 
            is a unique number starting from 1, 'Scenario' is a brief description of the test scenario, and 'Description' provides
            additional details or context about the scenario. Ensure the data is separated by '|' symbols.
            Also Provide  
            Based on the test requirements for NCAP, please help add 10 test cases in in below format.

                #         Scenario, Test Number, Operation, Expectation
                #         CCRs, 1, Unit Under test is moving and there is a vehicle in front at standstill. There is a 50% overlap, Approach warning should be activated. Collision warning should be activated
                    
            
            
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
        st.subheader("📋 Generated NCAP Scenarios")

        # Display the download option
        csv = st.session_state.df.to_csv(index=False)
        st.download_button(
            label="⬇️ Download CSV",
            data=csv,
            file_name='generated_ncap_scenarios.csv',
            mime='text/csv',
        )

        # Display the data in a table format without index
        st.dataframe(st.session_state.df, height=600, width=1200)

    else:
        st.error("Failed to parse the generated response. The response may not be in the expected format. Please try again or check the format.")

# Button for uploading CSV for NCAP Test Cases
uploaded_file = st.sidebar.file_uploader("📄 Upload CSV for NCAP Test Cases", type=["csv"])
if uploaded_file:
    try:
        df_test_cases = pd.read_csv(uploaded_file)
        st.subheader("📝 Uploaded NCAP Test Cases")
        st.dataframe(df_test_cases, height=600, width=1200)
        
        # Input for Serial Number to generate test cases
        serial_number_input = st.text_input("Enter Serial Number for Test Case Generation:")
        
        # Button to generate NCAP Test Cases
        if st.button("⚙️ Generate NCAP Test Cases") and serial_number_input:
            # Fetch the specific row from the dataframe based on the serial number input
            selected_case = df_test_cases[df_test_cases['Serial Number'].astype(str) == serial_number_input]
            if not selected_case.empty:
                scenario = selected_case['Scenario'].values[0]
                description = selected_case['Description'].values[0]
                
                # Generate prompt for Gemini API
                prompt_test_cases = [
                    f"""Based on the NCAP scenario provided below, generate 10 detailed test cases with the following columns:
                    | Scenario | Test Number | Operation | Expectation |
                    Scenario: {scenario}
                    Description: {description}
                    Include variations in speed, distance, and overlap where applicable. Provide comprehensive details for each test case.
                    Provide such details steps for 5 more speed and collision permutations. 
                    Scenario; Test Number; Test iteration; Operation; Detailed steps; Expectation
                    CCRs; 1; 1.1; Unit Under Test (UUT) moving at 50 kmph, target vehicle stationary at 50 meters, 50% overlap; Start evaluation, 
                    start moving ego vehicle, reach 60 kph, let speed stabilize, detect target stationary vehicle, let AEB function, wait for some time; 
                    Approach warning activated, Collision warning activated, Emergency Braking initiated                    
                    
                    """
                ]
                # prompt_test_cases = [
                #     f"""
                #     Based on the test requirements for NCAP, please help add 10 test cases in in below format.

                #         Scenario, Test Number, Operation, Expectation
                #         CCRs, 1, Unit Under test is moving and there is a vehicle in front at standstill. There is a 50% overlap, Approach warning should be activated. Collision warning should be activated
                    
                #     """
                # ]
                question_test_cases = f"Generate test cases for Serial Number {serial_number_input}"
                response_test_cases = get_gemini_response(question_test_cases, prompt_test_cases)

                # Process and display the output in table format
                response_lines = response_test_cases.strip().split('\n')
                table_data_test_cases = []

                # Assuming the first line is the header and needs to be skipped
                for line in response_lines[2:]:
                    # Split by '|' and clean up each column
                    columns = [col.strip() for col in line.split('|') if col.strip()]
                    if len(columns) == 4:  # Check if the line has exactly 4 columns
                        table_data_test_cases.append(columns)

                # Convert parsed data to DataFrame
                if table_data_test_cases:
                    df_generated_test_cases = pd.DataFrame(table_data_test_cases, columns=['Scenario', 'Test Number', 'Operation', 'Expectation'])
                    st.subheader("📋 Generated NCAP Test Cases")

                    # Display the download option
                    csv_test_cases = df_generated_test_cases.to_csv(index=False)
                    st.download_button(
                        label="⬇️ Download Test Cases CSV",
                        data=csv_test_cases,
                        file_name='generated_ncap_test_cases.csv',
                        mime='text/csv',
                    )

                    # Display the data in a table format without index
                    st.dataframe(df_generated_test_cases, height=600, width=1200)

                else:
                    st.error("Failed to parse the generated test cases. The response may not be in the expected format. Please try again or check the format.")

            else:
                st.warning("Serial Number not found. Please enter a valid Serial Number.")

    except pd.errors.EmptyDataError:
        st.error("The uploaded CSV file appears to be empty. Please upload a valid file.")
    except Exception as e:
        st.error(f"An error occurred while processing the CSV file: {e}")

# Button for uploading CSV for NCAP Sub-Test Cases
uploaded_file_sub = st.sidebar.file_uploader("📄 Upload CSV for NCAP Sub-Test Cases", type=["csv"])
if uploaded_file_sub:
    try:
        df_sub_test_cases = pd.read_csv(uploaded_file_sub)
        st.subheader("📝 Uploaded NCAP Sub-Test Cases")
        st.dataframe(df_sub_test_cases, height=600, width=1200)
        
        # Input for Test Number to generate sub-test cases
        test_number_sub_input = st.text_input("Enter Test Number for Sub-Test Case Generation:")
        
        # Button to generate NCAP Sub-Test Cases
        if st.button("📑 Generate NCAP Sub-Test Cases") and test_number_sub_input:
            # Fetch the specific row from the dataframe based on the test number input
            selected_sub_case = df_sub_test_cases[df_sub_test_cases['Test Number'].astype(str) == test_number_sub_input]
            if not selected_sub_case.empty:
                scenario_sub = selected_sub_case['Scenario'].values[0]
                # description_sub = selected_sub_case['Description'].values[0]
                
                # Generate prompt for Gemini API
                prompt_sub_test_cases = [
                    f"""Based on the NCAP scenario provided below, generate 10 detailed sub-test cases with the following columns:
                    | Scenario | Test Number | Test Iteration | Operation | Detailed Steps | Expectation |
                    Scenario: CCRs
                    Test Iteration: {test_number_sub_input}.1
                    Include variations in speed, distance, and overlap where applicable. Provide comprehensive details for each test case.
                    """
                ]
                question_sub_test_cases = f"Generate sub-test cases for Test Number {test_number_sub_input}"
                response_sub_test_cases = get_gemini_response(question_sub_test_cases, prompt_sub_test_cases)

                # Process and display the output in table format
                response_lines = response_sub_test_cases.strip().split('\n')
                table_data_sub_test_cases = []

                # Assuming the first line is the header and needs to be skipped
                for line in response_lines[2:]:
                    # Split by '|' and clean up each column
                    columns = [col.strip() for col in line.split('|') if col.strip()]
                    if len(columns) == 6:  # Check if the line has exactly 6 columns
                        table_data_sub_test_cases.append(columns)

                # Convert parsed data to DataFrame
                if table_data_sub_test_cases:
                    df_generated_sub_test_cases = pd.DataFrame(table_data_sub_test_cases, columns=['Scenario', 'Test Number', 'Test Iteration', 'Operation', 'Detailed Steps', 'Expectation'])
                    st.subheader("📑 Generated NCAP Sub-Test Cases")

                    # Display the download option
                    csv_sub_test_cases = df_generated_sub_test_cases.to_csv(index=False)
                    st.download_button(
                        label="⬇️ Download Sub-Test Cases CSV",
                        data=csv_sub_test_cases,
                        file_name='generated_ncap_sub_test_cases.csv',
                        mime='text/csv',
                    )

                    # Display the data in a table format without index
                    st.dataframe(df_generated_sub_test_cases, height=600, width=1200)

                else:
                    st.error("Failed to parse the generated sub-test cases. The response may not be in the expected format. Please try again or check the format.")

            else:
                st.warning("Test Number not found. Please enter a valid Test Number.")

    except pd.errors.EmptyDataError:
        st.error("The uploaded CSV file appears to be empty. Please upload a valid file.")
    except Exception as e:
        st.error(f"An error occurred while processing the CSV file: {e}")

# Add some footer information with information icon
st.markdown("""
    ---
    **ℹ️ Note**: This tool uses the Google Gemini Model to generate the scenarios and test cases based on the given prompts.
""")
