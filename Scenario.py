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
#     Welcome to the NCAP Scenario Generator. Use this tool to generate a list of NCAP scenarios 
#     similar to the Car to Car stationary in NCAP AEB.
# """)

# # Add a sidebar for additional options or navigation
# st.sidebar.title("Options")
# st.sidebar.markdown("Use the button below to generate NCAP scenarios.")

# # Button for generating NCAP scenarios only
# if st.sidebar.button("Generate NCAP Scenarios"):
#     with st.spinner('Generating NCAP scenarios...'):
#         prompt_scenario = [
#             """You are an expert in automotive safety testing. Generate a list of NCAP scenarios as per the prompt. 
#             Format the output in a table with the following columns:
#             | Scenario |
#             Only provide the list in table format without any additional description.
#             """
#         ]
#         question_scenario = "Generate a list of NCAP scenarios similar to Car to Car stationary in NCAP AEB."
#         response_scenario = get_gemini_response(question_scenario, prompt_scenario)
    
#     # Display raw response for debugging
#     st.subheader("Raw Response:")
#     st.text(response_scenario)
    
#     # Display the output in table format
#     st.subheader("Generated NCAP Scenarios")
    
#     response_lines = response_scenario.strip().split('\n')
#     table_data = []

#     # Skip the first line and header separator
#     for line in response_lines[2:]:  # Skip the first two lines (header and separator)
#         if line.strip():  # Ignore empty lines
#             columns = line.split('|')
#             if len(columns) == 3:  # Ensure there are exactly 3 columns (including separators)
#                 table_data.append([col.strip() for col in columns if col.strip()])

#     # Convert parsed data to DataFrame
#     if table_data:
#         output_df = pd.DataFrame(table_data, columns=['Scenario'])
#         st.dataframe(output_df)

#         # Prepare the data for download
#         csv = output_df.to_csv(index=False)
#         b64 = base64.b64encode(csv.encode()).decode()  # Encodes the CSV file in base64

#         # Button to download the output as a CSV file
#         st.download_button(
#             label="Download output as CSV",
#             data=csv,
#             file_name='generated_ncap_scenarios.csv',
#             mime='text/csv',
#         )
#     else:
#         st.error("Failed to parse the generated response. Please check the format and try again.")

# # Add some footer information
# st.markdown("""
#     ---
#     **Note**: This tool uses the Google Gemini Model to generate the scenarios based on the given prompt.
# """)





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
#     Welcome to the NCAP Scenario Generator. Use this tool to generate a comprehensive list of NCAP scenarios 
#     similar to the Car to Car stationary in NCAP AEB.
# """)

# # Add a sidebar for additional options or navigation
# st.sidebar.title("Options")
# st.sidebar.markdown("Use the button below to generate NCAP scenarios.")

# # Button for generating NCAP scenarios only
# if st.sidebar.button("Generate NCAP Scenarios"):
#     with st.spinner('Generating NCAP scenarios...'):
#         prompt_scenario = [
#             """You are an expert in automotive safety testing. Generate a comprehensive and detailed list of NCAP scenarios.
#             Include a variety of scenarios that are commonly tested in automotive safety evaluations. Format the output in a table 
#             with the following columns:
#             | Scenario |
#             Provide as many unique scenarios as possible, formatted in a clean, table-like structure. Do not include any extra text or description.
#             """
#         ]
#         question_scenario = "Generate a comprehensive list of NCAP scenarios similar to Car to Car stationary in NCAP AEB."
#         response_scenario = get_gemini_response(question_scenario, prompt_scenario)
    
#     # Display the output in table format
#     st.subheader("Generated NCAP Scenarios")
    
#     response_lines = response_scenario.strip().split('\n')
#     table_data = []

#     # Skip the first line and header separator
#     for line in response_lines[2:]:  # Skip the first two lines (header and separator)
#         if line.strip():  # Ignore empty lines
#             columns = line.split('|')
#             if len(columns) == 3:  # Ensure there are exactly 3 columns (including separators)
#                 table_data.append([col.strip() for col in columns if col.strip()])

#     # Convert parsed data to DataFrame
#     if table_data:
#         output_df = pd.DataFrame(table_data, columns=['Scenario'])
#         st.dataframe(output_df, height=600, width=1000)  # Adjust height and width here

#         # Prepare the data for download
#         csv = output_df.to_csv(index=False)
#         b64 = base64.b64encode(csv.encode()).decode()  # Encodes the CSV file in base64

#         # Button to download the output as a CSV file
#         st.download_button(
#             label="Download output as CSV",
#             data=csv,
#             file_name='generated_ncap_scenarios.csv',
#             mime='text/csv',
#         )
#     else:
#         st.error("Failed to parse the generated response. Please check the format and try again.")

# # Add some footer information
# st.markdown("""
#     ---
#     **Note**: This tool uses the Google Gemini Model to generate the scenarios based on the given prompt.
# """)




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
#     st.session_state.df = pd.DataFrame(columns=['Scenario'])

# # Button for generating NCAP scenarios only
# if st.sidebar.button("Generate NCAP Scenarios"):
#     with st.spinner('Generating NCAP scenarios...'):
#         prompt_scenario = [
#             """You are an expert in automotive safety testing. Generate a comprehensive and detailed list of NCAP scenarios.
#             Include a variety of scenarios that are commonly tested in automotive safety evaluations. Format the output in a table 
#             with the following columns:
#             | Scenario |
#             Provide as many unique scenarios as possible, formatted in a clean, table-like structure. Do not include any extra text or description.
#             """
#         ]
#         question_scenario = "Generate a comprehensive list of NCAP scenarios similar to Car to Car stationary in NCAP AEB."
#         response_scenario = get_gemini_response(question_scenario, prompt_scenario)
    
#     # Process and display the output in table format
#     response_lines = response_scenario.strip().split('\n')
#     table_data = []

#     # Skip the first line and header separator
#     for line in response_lines[2:]:  # Skip the first two lines (header and separator)
#         if line.strip():  # Ignore empty lines
#             columns = line.split('|')
#             if len(columns) == 3:  # Ensure there are exactly 3 columns (including separators)
#                 table_data.append([col.strip() for col in columns if col.strip()])

#     # Convert parsed data to DataFrame
#     if table_data:
#         st.session_state.df = pd.DataFrame(table_data, columns=['Scenario'])
#         st.subheader("Generated NCAP Scenarios")

#         # Display the download option
#         csv = st.session_state.df.to_csv(index=False)
#         st.download_button(
#             label="Download CSV",
#             data=csv,
#             file_name='generated_ncap_scenarios.csv',
#             mime='text/csv',
#         )

#         # Display the data in a table format with adjusted size
#         st.dataframe(st.session_state.df, height=600, width=1000)

#     else:
#         st.error("Failed to parse the generated response. Please check the format and try again.")

# # Add some footer information
# st.markdown("""
#     ---
#     **Note**: This tool uses the Google Gemini Model to generate the scenarios based on the given prompt.
# """)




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
#     st.session_state.df = pd.DataFrame(columns=['Scenario'])

# # Button for generating NCAP scenarios only
# if st.sidebar.button("Generate NCAP Scenarios"):
#     with st.spinner('Generating NCAP scenarios...'):
#         prompt_scenario = [
#             """You are an expert in automotive safety testing. Generate a comprehensive and detailed list of NCAP scenarios.
#             Include a variety of scenarios that are commonly tested in automotive safety evaluations. Format the output in a table 
#             with the following columns:
#             | Scenario |
#             Provide as many unique scenarios as possible, formatted in a clean, table-like structure. Do not include any extra text or description.
#             """
#         ]
#         question_scenario = "Generate a comprehensive list of NCAP scenarios similar to Car to Car stationary in NCAP AEB."
#         response_scenario = get_gemini_response(question_scenario, prompt_scenario)
    
#     # Process and display the output in table format
#     response_lines = response_scenario.strip().split('\n')
#     table_data = []

#     # Skip the first line and header separator
#     for line in response_lines[2:]:  # Skip the first two lines (header and separator)
#         if line.strip():  # Ignore empty lines
#             columns = line.split('|')
#             if len(columns) == 3:  # Ensure there are exactly 3 columns (including separators)
#                 table_data.append([col.strip() for col in columns if col.strip()])

#     # Convert parsed data to DataFrame
#     if table_data:
#         st.session_state.df = pd.DataFrame(table_data, columns=['Scenario'])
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
#         st.dataframe(st.session_state.df, height=600, width=1000, hide_index=True)

#     else:
#         st.error("Failed to parse the generated response. Please check the format and try again.")

# # Add some footer information
# st.markdown("""
#     ---
#     **Note**: This tool uses the Google Gemini Model to generate the scenarios based on the given prompt.
# """)
