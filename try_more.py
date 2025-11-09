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
# st.set_page_config(page_title="Data Upload and Query")

# # Sidebar for file upload
# with st.sidebar:
#     st.header("Upload CSV")
#     uploaded_file = st.file_uploader("Choose a CSV file", type=["csv"])

# # Main content
# if uploaded_file:
#     try:
#         df = pd.read_csv(uploaded_file)
#         st.subheader("Dataframe:")
#         st.dataframe(df)

#         # Input for Test Case Number
#         test_case_number = st.text_input("Enter Test Case Number:")
        
#         # Button to generate sub-test cases
#         if st.button("Generate Sub-Test Cases") and test_case_number:
#             prompt = [
#                 f"""You are an expert in automotive safety testing. Generate multiple sub-test cases for the given scenario.
#                 Format: 
#                 | Scenario | Test Number | Test Iteration | Operation | Detailed Steps | Expectation |
#                 Use the following example as a template:
#                 Scenario: CCRs
#                 Test Number: {test_case_number}
#                 Test Iteration: 1.1
#                 Operation: UUT moving at 50 kmph, target vehicle stationary at 50 meters, 50% overlap
#                 Detailed Steps: Start evaluation, start moving ego vehicle, reach 50 kmph, let speed stabilize, detect target stationary vehicle, let AEB function, wait for some time
#                 Expectation: Approach warning activated, Collision warning activated, Emergency Braking initiated
#                 """
#             ]
            
#             question = f"Generate sub-test cases for Test Case Number {test_case_number}"
#             response = get_gemini_response(question, prompt)

#             # Display the output in a formal and professional format
#             st.subheader("Generated Sub-Test Cases:")
#             response_lines = response.strip().split('\n')
#             table_data = []

#             # Parse response into structured format
#             for line in response_lines[0:]:
#                 if line.strip():  # Ignore empty lines
#                     columns = line.split('|')
#                     if len(columns) == 6:  # Ensure there are exactly 6 columns
#                         table_data.append([col.strip() for col in columns])

#             # Convert parsed data to DataFrame
#             if table_data:
#                 output_df = pd.DataFrame(table_data, columns=['Scenario', 'Test Number', 'Test Iteration', 'Operation', 'Detailed Steps', 'Expectation'])
#                 st.dataframe(output_df)

#                 # Prepare the data for download
#                 csv = output_df.to_csv(index=False)
#                 b64 = base64.b64encode(csv.encode()).decode()  # Encodes the CSV file in base64

#                 # Button to download the output as a CSV file
#                 st.download_button(
#                     label="Download output as CSV",
#                     data=csv,
#                     file_name='generated_sub_test_cases.csv',
#                     mime='text/csv',
#                 )
#             else:
#                 st.error("Failed to parse the generated response. Please check the format and try again.")
#     except pd.errors.EmptyDataError:
#         st.error("The uploaded CSV file appears to be empty. Please upload a valid file.")
#     except Exception as e:
#         st.error(f"An error occurred while processing the CSV file: {e}")
# else:
#     st.warning("Please upload a CSV file to proceed.")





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
# st.set_page_config(page_title="Data Upload and Query")

# # Sidebar for file upload
# with st.sidebar:
#     st.header("Upload CSV")
#     uploaded_file = st.file_uploader("Choose a CSV file", type=["csv"])

# # Main content
# if uploaded_file:
#     try:
#         df = pd.read_csv(uploaded_file)
#         st.subheader("Dataframe:")
#         st.dataframe(df)

#         # Input for Test Case Number
#         test_case_number = st.text_input("Enter Test Case Number:")
        
#         # Button to generate sub-test cases
#         if st.button("Generate Sub-Test Cases") and test_case_number:
#             prompt = [
#                 f"""You are an expert in automotive safety testing. Generate multiple sub-test cases for the given scenario.
#                 Format: 
#                 | Scenario | Test Number | Test Iteration | Operation | Detailed Steps | Expectation |
#                 Use the following example as a template:
#                 Scenario: CCRs
#                 Test Number: {test_case_number}
#                 Test Iteration: 1.1
#                 Operation: UUT moving at 50 kmph, target vehicle stationary at 50 meters, 50% overlap
#                 Detailed Steps: Start evaluation, start moving ego vehicle, reach 50 kmph, let speed stabilize, detect target stationary vehicle, let AEB function, wait for some time
#                 Expectation: Approach warning activated, Collision warning activated, Emergency Braking initiated
#                 """
#             ]
            
#             question = f"Generate sub-test cases for Test Case Number {test_case_number}"
#             response = get_gemini_response(question, prompt)

#             # Display the output in a formal and professional format
#             st.subheader("Generated Sub-Test Cases:")
#             response_lines = response.strip().split('\n')
#             table_data = []

#             # # Parse response into structured format
#             # for line in response_lines:
#             #     if line.strip() and not line.startswith("| Scenario"):  # Ignore empty lines and header
#             #         columns = line.split('|')[0:]  # Split by '|' and ignore the first empty element
#             #         if len(columns) == 6:  # Ensure there are exactly 6 columns
#             #             table_data.append([col.strip() for col in columns])

#             # # Convert parsed data to DataFrame
#             # if table_data:
#             #     output_df = pd.DataFrame(table_data, columns=['Scenario', 'Test Number', 'Test Iteration', 'Operation', 'Detailed Steps', 'Expectation'])
#             #     st.dataframe(output_df)
#             # Parse response into structured format
#             for line in response_lines:
#                 if line.strip() and not line.startswith("| Scenario"):  # Ignore empty lines and header
#                     columns = line.split('|')[1:]  # Split by '|' and exclude the first empty element (or include if needed)
#                     if len(columns) == 6:  # Ensure there are exactly 6 columns
#                         table_data.append([col.strip() for col in columns])

#             # Convert parsed data to DataFrame
#             if table_data:
#                 output_df = pd.DataFrame(table_data, columns=None)  # Exclude headers
#                 st.dataframe(output_df)


#                 # Prepare the data for download
#                 csv = output_df.to_csv(index=False)
#                 b64 = base64.b64encode(csv.encode()).decode()  # Encodes the CSV file in base64

#                 # Button to download the output as a CSV file
#                 st.download_button(
#                     label="Download output as CSV",
#                     data=csv,
#                     file_name='generated_sub_test_cases.csv',
#                     mime='text/csv',
#                 )
#             else:
#                 st.error("Failed to parse the generated response. Please check the format and try again.")
#     except pd.errors.EmptyDataError:
#         st.error("The uploaded CSV file appears to be empty. Please upload a valid file.")
#     except Exception as e:
#         st.error(f"An error occurred while processing the CSV file: {e}")
# else:
#     st.warning("Please upload a CSV file to proceed.")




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
st.set_page_config(page_title="Data Upload and Query")

# Sidebar for file upload
with st.sidebar:
    st.header("Upload CSV")
    uploaded_file = st.file_uploader("Choose a CSV file", type=["csv"])

# Main content
if uploaded_file:
    try:
        df = pd.read_csv(uploaded_file)
        st.subheader("Dataframe:")
        st.dataframe(df)

        # Input for Test Case Number
        test_case_number = st.text_input("Enter Test Case Number:")
        
        # Button to generate sub-test cases
        if st.button("Generate Sub-Test Cases") and test_case_number:
            prompt = [
                f"""You are an expert in automotive safety testing. Generate multiple sub-test cases for the given scenario.
                Format: 
                | Scenario | Test Number | Test Iteration | Operation | Detailed Steps | Expectation |
                Use the following example as a template:
                Scenario: CCRs
                Test Number: {test_case_number}
                Test Iteration: 1.1
                Operation: UUT moving at 50 kmph, target vehicle stationary at 50 meters, 50% overlap
                Detailed Steps: Start evaluation, start moving ego vehicle, reach 50 kmph, let speed stabilize, detect target stationary vehicle, let AEB function, wait for some time
                Expectation: Approach warning activated, Collision warning activated, Emergency Braking initiated
                """
            ]
            
            question = f"Generate sub-test cases for Test Case Number {test_case_number}"
            response = get_gemini_response(question, prompt)

            # Display the output in a formal and professional format
            st.subheader("Generated Sub-Test Cases:")
            response_lines = response.strip().split('\n')
            table_data = []

            # Parse response into structured format
            for line in response_lines:
                if line.strip() and not line.startswith("| Scenario"):  # Ignore empty lines and header
                    columns = line.split('|')[1:]  # Split by '|' and ignore the first empty element
                    if len(columns) == 6:  # Ensure there are exactly 5 columns
                        table_data.append([col.strip() for col in columns])

            # Remove possible duplicate headers
            filtered_table_data = []
            for row in table_data:
                if row != ["---", "---", "---", "---", "---"]:  # Check if row is not the separator row
                    filtered_table_data.append(row)

            # Convert parsed data to DataFrame
            if filtered_table_data:
                output_df = pd.DataFrame(filtered_table_data, columns=['Scenario','Test Number', 'Test Iteration', 'Operation', 'Detailed Steps', 'Expectation'])
                st.dataframe(output_df)

                # Prepare the data for download
                csv = output_df.to_csv(index=False)
                b64 = base64.b64encode(csv.encode()).decode()  # Encodes the CSV file in base64

                # Button to download the output as a CSV file
                st.download_button(
                    label="Download output as CSV",
                    data=csv,
                    file_name='generated_sub_test_cases.csv',
                    mime='text/csv',
                )
            else:
                st.error("Failed to parse the generated response. Please check the format and try again.")
    except pd.errors.EmptyDataError:
        st.error("The uploaded CSV file appears to be empty. Please upload a valid file.")
    except Exception as e:
        st.error(f"An error occurred while processing the CSV file: {e}")
else:
    st.warning("Please upload a CSV file to proceed.")
