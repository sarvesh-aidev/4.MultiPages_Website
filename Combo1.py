# import pandas as pd
# import streamlit as st
# import google.generativeai as genai
# from dotenv import load_dotenv
# import os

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

# # App title and description with car and shield icon
# st.title("🚗🛡️ NCAP Scenario Generator")
# st.markdown("""
#     Welcome to the NCAP Scenario Generator. Use this tool to generate and download a comprehensive list of NCAP scenarios.
# """)

# # Add a sidebar for additional options or navigation
# st.sidebar.title("Options")
# st.sidebar.markdown("Use the buttons below to generate NCAP scenarios and test cases.")

# # Initialize session state for data storage
# if 'df' not in st.session_state:
#     st.session_state.df = pd.DataFrame(columns=['Scenario', 'Test Number', 'Operation', 'Expectation'])

# # Button for generating NCAP scenarios with description
# scenario_name = st.sidebar.text_input("Enter Scenario Name for Test Case Generation:", "CCRs")
# if st.sidebar.button("📋 Generate NCAP Test Cases"):
#     with st.spinner('Generating NCAP test cases...'):
#         prompt_test_cases = [
#             f"""Aiming to create 10 test cases based on NCAP {scenario_name} (Car-to-Car Rear Stationary) scenarios, following a specific format:
#             * Scenario: {scenario_name} (consistent throughout)
#             * Test Number: Sequential number for each test case
#             * Operation: Detailed description of the test setup and conditions
#             * Expectation: Expected behavior of the system under test
#             Proposed Test Cases
#             Here are 10 test cases based on typical {scenario_name} scenarios:
#             | Scenario | Test Number | Operation | Expectation |
#             |---|---|---|---|
#             | {scenario_name} | 1 | Unit Under Test (UUT) moving at 50 kmph, target vehicle stationary at 50 meters, 50% overlap. | Approach and collision warnings activated. |
#             | {scenario_name} | 2 | UUT moving at 30 kmph, target vehicle stationary at 30 meters, 100% overlap. | Approach and collision warnings activated, emergency braking initiated. |
#             | {scenario_name} | 3 | UUT moving at 60 kmph, target vehicle stationary at 80 meters, 30% overlap. | Approach warning activated, no collision warning or braking. |
#             | {scenario_name} | 4 | UUT moving at 40 kmph, target vehicle stationary at 40 meters, with a large obstacle (truck) blocking the target vehicle. | No approach or collision warnings. |
#             | {scenario_name} | 5 | UUT moving at 50 kmph, target vehicle stationary at 50 meters, with a glare from the sun. | Evaluate AEB system performance under reduced visibility conditions. |
#             | {scenario_name} | 6 | UUT moving at 60 kmph, target vehicle stationary at 60 meters, with wet road conditions. | Evaluate AEB system performance on slippery surfaces. |
#             | {scenario_name} | 7 | UUT moving at 50 kmph, target vehicle stationary at 50 meters, with a different vehicle type (SUV, truck). | Evaluate AEB system performance with different target vehicle sizes and shapes. |
#             | {scenario_name} | 8 | UUT moving at 40 kmph, target vehicle stationary at 40 meters, with a dark-colored target vehicle. | Evaluate AEB system performance with low-contrast targets. |
#             | {scenario_name} | 9 | UUT moving at 50 kmph, target vehicle stationary at 50 meters, with a sudden appearance of the target vehicle. | Evaluate AEB system reaction time to unexpected obstacles. |
#             | {scenario_name} | 10 | UUT moving at 30 kmph, target vehicle stationary at 30 meters, with a faulty sensor (radar or camera). | Evaluate system behavior with sensor failures. |
#             Note: These test cases provide a basic framework. Actual test scenarios might require more detailed specifications based on specific AEB system capabilities and Euro NCAP requirements.
#             """
#         ]
#         question_test_cases = f"Generate test cases for scenario {scenario_name}"
#         response_test_cases = get_gemini_response(question_test_cases, prompt_test_cases)

#     # Process and display the output in table format
#     response_lines = response_test_cases.strip().split('\n')
#     table_data_test_cases = []

#     # Assuming the first line is the header and needs to be skipped
#     for line in response_lines[2:]:
#         # Split by '|' and clean up each column
#         columns = [col.strip() for col in line.split('|') if col.strip()]
#         if len(columns) == 4:  # Check if the line has exactly 4 columns
#             table_data_test_cases.append(columns)

#     # Convert parsed data to DataFrame
#     if table_data_test_cases:
#         st.session_state.df = pd.DataFrame(table_data_test_cases, columns=['Scenario', 'Test Number', 'Operation', 'Expectation'])
#         st.subheader("📋 Generated NCAP Test Cases")

#         # Display the download option
#         csv = st.session_state.df.to_csv(index=False)
#         st.download_button(
#             label="⬇️ Download CSV",
#             data=csv,
#             file_name='generated_ncap_test_cases.csv',
#             mime='text/csv',
#         )

#         # Display the data in a table format without index
#         st.dataframe(st.session_state.df, height=600, width=1200)

#     else:
#         st.error("Failed to parse the generated response. The response may not be in the expected format. Please try again or check the format.")

# # Add some footer information with information icon
# st.markdown("""
#     ---
#     **ℹ️ Note**: This tool uses the Google Gemini Model to generate the scenarios and test cases based on the given prompts.
# """)




import pandas as pd
import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv
import os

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
    st.session_state.df = pd.DataFrame(columns=['Scenario', 'Test Number', 'Operation', 'Expectation'])
if 'uploaded_df' not in st.session_state:
    st.session_state.uploaded_df = pd.DataFrame()

# Button for generating NCAP scenarios with description
scenario_name = st.sidebar.text_input("Enter Scenario Name for Test Case Generation:", "CCRs")
if st.sidebar.button("📋 Generate NCAP Test Cases"):
    with st.spinner('Generating NCAP test cases...'):
        prompt_test_cases = [
            f"""Aiming to create 10 test cases based on NCAP {scenario_name} (Car-to-Car Rear Stationary) scenarios, following a specific format:
            * Scenario: {scenario_name} (consistent throughout)
            * Test Number: Sequential number for each test case
            * Operation: Detailed description of the test setup and conditions
            * Expectation: Expected behavior of the system under test
            Proposed Test Cases
            Here are 100 test cases based on typical {scenario_name} scenarios:
            | Scenario | Test Number | Operation | Expectation |
            |---|---|---|---|
            | {scenario_name} | 1 | Unit Under Test (UUT) moving at 50 kmph, target vehicle stationary at 50 meters, 50% overlap. | Approach and collision warnings activated. |
            | {scenario_name} | 2 | UUT moving at 30 kmph, target vehicle stationary at 30 meters, 100% overlap. | Approach and collision warnings activated, emergency braking initiated. |
            | {scenario_name} | 3 | UUT moving at 60 kmph, target vehicle stationary at 80 meters, 30% overlap. | Approach warning activated, no collision warning or braking. |
            | {scenario_name} | 4 | UUT moving at 40 kmph, target vehicle stationary at 40 meters, with a large obstacle (truck) blocking the target vehicle. | No approach or collision warnings. |
            | {scenario_name} | 5 | UUT moving at 50 kmph, target vehicle stationary at 50 meters, with a glare from the sun. | Evaluate AEB system performance under reduced visibility conditions. |
            | {scenario_name} | 6 | UUT moving at 60 kmph, target vehicle stationary at 60 meters, with wet road conditions. | Evaluate AEB system performance on slippery surfaces. |
            | {scenario_name} | 7 | UUT moving at 50 kmph, target vehicle stationary at 50 meters, with a different vehicle type (SUV, truck). | Evaluate AEB system performance with different target vehicle sizes and shapes. |
            | {scenario_name} | 8 | UUT moving at 40 kmph, target vehicle stationary at 40 meters, with a dark-colored target vehicle. | Evaluate AEB system performance with low-contrast targets. |
            | {scenario_name} | 9 | UUT moving at 50 kmph, target vehicle stationary at 50 meters, with a sudden appearance of the target vehicle. | Evaluate AEB system reaction time to unexpected obstacles. |
            | {scenario_name} | 10 | UUT moving at 30 kmph, target vehicle stationary at 30 meters, with a faulty sensor (radar or camera). | Evaluate system behavior with sensor failures. |
            Note: These test cases provide a basic framework. Actual test scenarios might require more detailed specifications based on specific AEB system capabilities and Euro NCAP requirements.
            """
        ]
        question_test_cases = f"Generate test cases for scenario {scenario_name}"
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
        st.session_state.df = pd.DataFrame(table_data_test_cases, columns=['Scenario', 'Test Number', 'Operation', 'Expectation'])
        st.subheader("📋 Generated NCAP Test Cases")

        # Display the download option
        csv = st.session_state.df.to_csv(index=False)
        st.download_button(
            label="⬇️ Download CSV",
            data=csv,
            file_name='generated_ncap_test_cases.csv',
            mime='text/csv',
        )

        # Display the data in a table format without index
        st.dataframe(st.session_state.df, height=600, width=1200)

    else:
        st.error("Failed to parse the generated response. The response may not be in the expected format. Please try again or check the format.")

# CSV file uploader for detailed subtest cases
uploaded_file = st.sidebar.file_uploader("Upload CSV File for Test Cases:", type=["csv"])

if uploaded_file is not None:
    st.session_state.uploaded_df = pd.read_csv(uploaded_file)
    st.subheader("📋 Uploaded CSV Test Cases")
    st.dataframe(st.session_state.uploaded_df, height=600, width=1200)
    
    # Input for Test Number to generate subtest cases
    test_number = st.sidebar.number_input("Enter Test Number to Generate Subtest Cases:", min_value=1, value=1)

    if st.sidebar.button("📋 Generate Subtest Cases"):
        with st.spinner('Generating subtest cases...'):
            prompt_subtest_cases = [
                f"""Aiming to expand on the initial test case by providing detailed steps for five additional speed and overlap combinations within the {scenario_name} scenario. The format remains consistent:
                * Scenario: {scenario_name}
                * Test Number: Sequential number
                * Test Iteration: Sub-number for different combinations within the same test case
                * Operation: Detailed description of the test setup and conditions
                * Detailed Steps: Step-by-step breakdown of the test procedure
                * Expectation: Expected behavior of the system under test
                Expanded Test Cases
                | Scenario | Test Number | Test Iteration | Operation | Detailed Steps | Expectation |
                |---|---|---|---|---|---|
                | {scenario_name} | {test_number} | {test_number}.1 | UUT moving at 50 kmph, target vehicle stationary at 50 meters, 50% overlap | Start evaluation, start moving ego vehicle, reach 50 kmph, let speed stabilize, detect target stationary vehicle, let AEB function, wait for some time | Approach warning activated, Collision warning activated, Emergency Braking initiated |
                | {scenario_name} | {test_number} | {test_number}.2 | UUT moving at 30 kmph, target vehicle stationary at 30 meters, 100% overlap | Start evaluation, start moving ego vehicle, reach 30 kmph, let speed stabilize, detect target stationary vehicle, let AEB function, wait for some time | Approach warning activated, Collision warning activated, Emergency Braking initiated |
                | {scenario_name} | {test_number} | {test_number}.3 | UUT moving at 60 kmph, target vehicle stationary at 60 meters, 30% overlap | Start evaluation, start moving ego vehicle, reach 60 kmph, let speed stabilize, detect target stationary vehicle, let AEB function, wait for some time | Approach warning activated, no Collision warning, no Emergency Braking |
                | {scenario_name} | {test_number} | {test_number}.4 | UUT moving at 40 kmph, target vehicle stationary at 20 meters, 70% overlap | Start evaluation, start moving ego vehicle, reach 40 kmph, let speed stabilize, detect target stationary vehicle, let AEB function, wait for some time | Approach warning activated, Collision warning activated, Emergency Braking initiated |
                | {scenario_name} | {test_number} | {test_number}.5 | UUT moving at 70 kmph, target vehicle stationary at 70 meters, 20% overlap | Start evaluation, start moving ego vehicle, reach 70 kmph, let speed stabilize, detect target stationary vehicle, let AEB function, wait for some time | Approach warning activated, no Collision warning, no Emergency Braking |
                | {scenario_name} | {test_number} | {test_number}.6 | UUT moving at 25 kmph, target vehicle stationary at 25 meters, 100% overlap | Start evaluation, start moving ego vehicle, reach 25 kmph, let speed stabilize, detect target stationary vehicle, let AEB function, wait for some time | Approach warning activated, Collision warning activated, Emergency Braking initiated |
                Note: These are basic examples and might need further refinement based on specific test requirements and AEB system capabilities. It's essential to consider factors like sensor types, reaction times, and braking performance for a comprehensive evaluation.
                """
            ]
            question_subtest_cases = f"Generate subtest cases for test number {test_number} within the {scenario_name} scenario"
            response_subtest_cases = get_gemini_response(question_subtest_cases, prompt_subtest_cases)

        # Process and display the output in table format
        response_lines = response_subtest_cases.strip().split('\n')
        table_data_subtest_cases = []

        # Assuming the first line is the header and needs to be skipped
        for line in response_lines[2:]:
            # Split by '|' and clean up each column
            columns = [col.strip() for col in line.split('|') if col.strip()]
            if len(columns) == 6:  # Check if the line has exactly 6 columns
                table_data_subtest_cases.append(columns)

        # Convert parsed data to DataFrame
        if table_data_subtest_cases:
            subtest_df = pd.DataFrame(table_data_subtest_cases, columns=['Scenario', 'Test Number', 'Test Iteration', 'Operation', 'Detailed Steps', 'Expectation'])
            st.subheader("📋 Generated Subtest Cases")

            # Display the download option
            csv_subtests = subtest_df.to_csv(index=False)
            st.download_button(
                label="⬇️ Download Subtest Cases CSV",
                data=csv_subtests,
                file_name=f'subtest_cases_for_test_number_{test_number}.csv',
                mime='text/csv',
            )

            # Display the data in a table format without index
            st.dataframe(subtest_df, height=600, width=1200)

        else:
            st.error("Failed to parse the generated response. The response may not be in the expected format. Please try again or check the format.")

# Add some footer information with information icon
st.markdown("""
    ---
    **ℹ️ Note**: This tool uses the Google Gemini Model to generate the scenarios and test cases based on the given prompts.
""")
