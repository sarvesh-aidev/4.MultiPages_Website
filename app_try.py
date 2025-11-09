from langchain_text_splitters import RecursiveCharacterTextSplitter
import streamlit as st
import json
import os
from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI
from langchain.vectorstores import FAISS
from langchain.chains.question_answering import load_qa_chain
from langchain.prompts import PromptTemplate
import google.generativeai as genai

from dotenv import load_dotenv

# Load environment variables and configure Google Generative AI
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    st.error("API key is not set. Please check your .env file.")
    st.stop()
    
genai.configure(api_key=api_key)

def load_json_file(file):
    """Load JSON data from a file."""
    try:
        data = json.load(file)
        return data
    except Exception as e:
        st.error(f"Error loading JSON file: {str(e)}")
        return None

def get_text_chunks(text):
    """Split text into chunks."""
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=10000, chunk_overlap=1000)
    chunks = text_splitter.split_text(text)
    return chunks

def get_vector_store(text_chunks):
    """Create and save a FAISS vector store from text chunks."""
    embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001")
    vector_store = FAISS.from_texts(text_chunks, embedding=embeddings)
    vector_store.save_local("faiss_index")  # Save the index locally

# def get_conversational_chain():
#     """Create a conversational chain using the Google Generative AI."""
#     prompt_template = """
#     Answer the question as detailed as possible from the provided context. If the answer is not in
#     the provided context, just say, "answer is not available in the context," and don't provide a wrong answer.

#     Context:\n {context}?\n
#     Question: \n{question}\n

#     Answer:
#     """
#     model = ChatGoogleGenerativeAI(model="gemini-pro", temperature=0.3)
#     prompt = PromptTemplate(template=prompt_template, input_variables=["context", "question"])
#     chain = load_qa_chain(model, chain_type="stuff", prompt=prompt)
#     return chain

def get_conversational_chain():
    """Create a conversational chain using the Google Generative AI."""
    prompt_template = """
    Generate test cases for a Car-to-Car Rear Stationary (CCRs) scenario.
    The format should include:
    - Scenario: CCRs
    - Test Number: Sequential number
    - Test Iteration: Sub-number for different combinations within the same test case
    - Operation: Detailed description of the test setup and conditions
    - Detailed Steps: Step-by-step breakdown of the test procedure
    - Expectation: Expected behavior of the system under test

    Example test cases:
    - Scenario: CCRs
      Test Number: 1
      Test Iteration: 1.1
      Operation: UUT moving at 50 kmph, target vehicle stationary at 50 meters, 50% overlap
      Detailed Steps: Start evaluation, start moving ego vehicle, reach 50 kmph, let speed stabilize, detect target stationary vehicle, let AEB function, wait for some time
      Expectation: Approach warning activated, Collision warning activated, Emergency Braking initiated

    Context:\n {context}?\n
    Question: \n{question}\n

    Answer:
    """
    
    model = ChatGoogleGenerativeAI(model="gemini-pro", temperature=0.3)
    prompt = PromptTemplate(template=prompt_template, input_variables=["context", "question"])
    chain = load_qa_chain(model, chain_type="stuff", prompt=prompt)
    return chain




def generate_test_cases(prompt):
    """Generate test cases based on the prompt."""
    model = ChatGoogleGenerativeAI(model="gemini-pro", temperature=0.3)
    response = model.chat(prompt=prompt, max_tokens=1500)
    return response

def user_input(user_question):
    """Generate a response based on user question and the FAISS index."""
    embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001")
    index_path = "faiss_index/index.faiss"

    # Check if the FAISS index file exists
    if not os.path.exists(index_path):
        st.error("FAISS index file not found. Please process the JSON file first.")
        return

    # Load the FAISS index
    try:
        new_db = FAISS.load_local("faiss_index", embeddings, allow_dangerous_deserialization=True)
        docs = new_db.similarity_search(user_question)
    except Exception as e:
        st.error(f"Error loading FAISS index: {str(e)}")
        return

    chain = get_conversational_chain()
    response = chain({"input_documents": docs, "question": user_question}, return_only_outputs=True)
    st.write("Reply: ", response["output_text"])

def main():
    st.set_page_config(page_title="Chat with JSON", layout="centered")
    st.header("Chat with JSON using Gemini💁")

    # Sidebar for JSON file uploading
    with st.sidebar:
        st.title("Menu:")
        json_file = st.file_uploader("Upload your JSON File and Click on the Submit & Process Button", type="json")
        if st.button("Submit & Process"):
            if json_file:
                with st.spinner("Processing..."):
                    try:
                        # Load and display JSON data
                        json_data = load_json_file(json_file)
                        if json_data:
                            st.write("Loaded JSON Data:")
                            st.json(json_data)

                            # Convert JSON data to text and create FAISS index
                            json_text = json.dumps(json_data)
                            text_chunks = get_text_chunks(json_text)
                            get_vector_store(text_chunks)
                            st.success("Processing completed successfully. You can now generate test cases.")
                        else:
                            st.error("Failed to load JSON data.")
                    except Exception as e:
                        st.error(f"Error processing JSON file: {str(e)}")
            else:
                st.error("Please upload a JSON file.")

    # User question input and response
    user_question = st.text_input("Ask a Question about the JSON Data")
    if st.button("Submit Question"):
        if user_question:
            user_input(user_question)
        else:
            st.error("Please enter a question to proceed.")

    # # Prompt for generating test cases with example
    # st.subheader("Generate Test Cases")
    # prompt = st.text_area(
    #     "Enter Prompt for Test Case Generation",
    #     value=(
    #         "Generate detailed test cases for a Car-to-Car Rear Stationary (CCRs) scenario based on the provided JSON data. "
    #         "The format should include:\n"
    #         "- Scenario: CCRs\n"
    #         "- Test Number: Sequential number\n"
    #         "- Test Iteration: Sub-number for different combinations within the same test case\n"
    #         "- Operation: Detailed description of the test setup and conditions\n"
    #         "- Detailed Steps: Step-by-step breakdown of the test procedure\n"
    #         "- Expectation: Expected behavior of the system under test\n\n"
    #         "Example test cases:\n"
    #         "- Scenario: CCRs\n"
    #         "  Test Number: 1\n"
    #         "  Test Iteration: 1.1\n"
    #         "  Operation: UUT moving at 50 kmph, target vehicle stationary at 50 meters, 50% overlap\n"
    #         "  Detailed Steps: Start evaluation, start moving ego vehicle, reach 50 kmph, let speed stabilize, detect target stationary vehicle, let AEB function, wait for some time\n"
    #         "  Expectation: Approach warning activated, Collision warning activated, Emergency Braking initiated\n"
    #     ),
    #     height=200
    # )
    # if st.button("Generate Test Cases"):
    #     if prompt:
    #         try:
    #             # Generate test cases based on the prompt
    #             generated_test_cases = generate_test_cases(prompt)
    #             st.write("Generated Test Cases:")
    #             st.write(generated_test_cases)
    #         except Exception as e:
    #             st.error(f"Error generating test cases: {str(e)}")
    #     else:
    #         st.error("Please enter a prompt to generate test cases.")

if __name__ == "__main__":
    main()
