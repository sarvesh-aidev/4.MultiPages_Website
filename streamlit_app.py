import streamlit as st
from dotenv import load_dotenv
from PyPDF2 import PdfReader
from PIL import Image
import google.generativeai as genai

# Load environment variables from .env file
load_dotenv()

# Set page configuration
st.set_page_config(page_title="Google Gemini Model", page_icon="🤖", layout='centered', initial_sidebar_state='expanded')

# Load the image
image_path = "D:/A FULL ENGINEERING DATA/1.GenAI/2.MultiPages_Website/Gemini_Image.webp"
gemini_image = Image.open(image_path)

# Define the video path
video_path = "D:/A FULL ENGINEERING DATA/1.GenAI/2.MultiPages_Website/Gemini.mp4"

def set_sidebar_style():
    """
    Sets the sidebar style with custom CSS.
    """
    st.markdown(
        """
        <style>
        .sidebar .sidebar-content {
            background-color: #f0f0f0; /* Set your desired background color */
            padding: 10px;
            border-radius: 5px;
            box-shadow: 0 0 10px rgba(0, 0, 0, 0.1); /* Optional: Add shadow for depth */
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

# Home page content
def home():
    st.header("Google Gemini Model 🤖")
    st.write("""
        Welcome to the Google Gemini Model Interface. Google Gemini is a powerful AI model developed by Google, designed to handle a variety of tasks with impressive efficiency and accuracy. 

        ### Latest Info about Google Gemini
        The Google Gemini model, part of Google's Generative AI suite, leverages cutting-edge machine learning techniques to deliver exceptional performance across multiple domains. This model is known for its high accuracy, robustness, and versatility in handling diverse tasks such as text generation, image recognition, and conversational AI. With continuous updates and improvements, Google Gemini stays at the forefront of AI technology.

        ### Why Google Gemini is the Best Choice
        - **High Accuracy**: Google Gemini provides state-of-the-art performance in natural language processing and understanding.
        - **Versatility**: Capable of handling a wide range of tasks including text generation, image recognition, and conversational AI.
        - **Scalability**: Designed to operate efficiently at scale, making it suitable for both small projects and large enterprise applications.
        - **Robustness**: Built with robust architectures that ensure reliability and performance consistency.
        - **Continuous Improvement**: Google continuously updates the Gemini model, integrating the latest advancements in AI research.
        - **Ease of Integration**: Provides easy-to-use APIs and tools for seamless integration into various applications.
        """
        )

    # Play video
    st.video(video_path)

    st.write("""        ### Use Cases of Google Gemini: """)
    st.table([
        ["Use Case", "Description"],
        ["Blog Generation", "Generate high-quality blogs on various topics tailored to specific audiences."],
        ["Image Description", "Automatically generate detailed descriptions for images, useful in accessibility applications."],
        ["Customer Support Chatbots", "Create intelligent chatbots that provide accurate and helpful responses to customer inquiries."],
        ["Content Summarization", "Summarize long articles or documents into concise and informative summaries."],
        ["Translation Services", "Translate text between multiple languages with high accuracy."],
        ["Product Recommendations", "Provide personalized product recommendations based on user behavior and preferences."],
        ["Sentiment Analysis", "Analyze customer reviews and feedback to determine overall sentiment and insights."],
        ["Document Analysis", "Extract key information and insights from large documents or datasets."],
        ["Creative Writing", "Assist in creative writing tasks such as story generation and scriptwriting."],
        ["Medical Diagnosis Support", "Aid healthcare professionals in diagnosing conditions based on patient data and medical literature."]
    ])

# Blog Generator code
def blog_generator():
    from langchain.prompts import PromptTemplate
    from langchain.llms import CTransformers

    # Function to get response from LLama2 model
    def getLLamaresponse(input_text, no_words, blog_style):
        llm = CTransformers(
            model='models/llama-2-7b-chat.ggmlv3.q8_0.bin',
            model_type='llama',
            config={'max_new_tokens': 256, 'temperature': 0.01}
        )
        template = """
            Write a blog for {blog_style} job profile for a topic {input_text}
            within {no_words} words.
        """
        prompt = PromptTemplate(input_variables=["blog_style", "input_text", 'no_words'], template=template)
        response = llm(prompt.format(blog_style=blog_style, input_text=input_text, no_words=no_words))
        return response

    st.header("Generate Blogs 🤖")
    input_text = st.text_input("Enter the Blog Topic")
    col1, col2 = st.columns([5, 5])
    with col1:
        no_words = st.text_input('Number of Words')
    with col2:
        blog_style = st.selectbox('Writing the blog for', ('Researchers', 'Data Scientist', 'Common People'), index=0)
    submit = st.button("Generate")

    if submit:
        st.write(getLLamaresponse(input_text, no_words, blog_style))

# Image Generation code
def image_generator():
    from dotenv import load_dotenv
    import textwrap
    load_dotenv()

    st.header("🔎 Image Researcher")
    st.subheader("Google Gemini Pro Vision")
    input_text = st.text_input("Input Prompt: ", key="input")
    uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png"])

    if uploaded_file is not None:
        image = Image.open(uploaded_file)
        st.image(image, caption="Uploaded Image.", use_column_width=True)

    submit = st.button("Submit")
    if submit:
        model = genai.GenerativeModel('gemini-pro-vision')
        response = model.generate_content([input_text, image]) if input_text else model.generate_content(image)
        st.subheader("Generative Response:")
        st.write(response.text)

# PDF Chat code
def pdf_chat():
    from langchain.text_splitter import RecursiveCharacterTextSplitter
    from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI
    from langchain.chains.question_answering import load_qa_chain
    from langchain.prompts import PromptTemplate
    from langchain_community.vectorstores import FAISS

    def get_pdf_text(pdf_docs):
        text = ""
        for pdf in pdf_docs:
            pdf_reader = PdfReader(pdf)
            for page in pdf_reader.pages:
                text += page.extract_text()
        return text

    def get_text_chunks(text):
        text_splitter = RecursiveCharacterTextSplitter(chunk_size=10000, chunk_overlap=1000)
        chunks = text_splitter.split_text(text)
        return chunks

    def get_vector_store(text_chunks):
        embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001")
        vector_store = FAISS.from_texts(text_chunks, embedding=embeddings)
        vector_store.save_local("faiss_index")

    def get_conversational_chain():
        prompt_template = """
            Answer the question as detailed as possible from the provided context, make sure to provide all the details, if the answer is not in
            provided context just say, "answer is not available in the context", don't provide the wrong answer\n\n
            Context:\n {context}?\n
            Question: \n{question}\n
            Answer:
        """
        model = ChatGoogleGenerativeAI(model="gemini-pro", temperature=0.3)
        prompt = PromptTemplate(template=prompt_template, input_variables=["context", "question"])
        chain = load_qa_chain(model, chain_type="stuff", prompt=prompt)
        return chain

    def user_input(user_question):
        embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001")
        new_db = FAISS.load_local("faiss_index", embeddings)
        docs = new_db.similarity_search(user_question)
        chain = get_conversational_chain()
        response = chain({"input_documents": docs, "question": user_question}, return_only_outputs=True)
        st.write("Reply: ", response["output_text"])

    st.header("Chat with PDF using Gemini 💁")
    user_question = st.text_input("Ask a Question from the PDF Files")
    if user_question:
        user_input(user_question)

    with st.sidebar:
        st.title("Menu:")
        pdf_docs = st.file_uploader("Upload your PDF Files and Click on the Submit & Process Button", accept_multiple_files=True)
        if st.button("Submit & Process"):
            with st.spinner("Processing..."):
                raw_text = get_pdf_text(pdf_docs)
                text_chunks = get_text_chunks(raw_text)
                get_vector_store(text_chunks)
                st.success("Done")

# Main App
def main():
    st.sidebar.image(gemini_image, use_column_width=True)
    st.sidebar.title("Gemini Power Tools🔗")
    st.sidebar.markdown("-------------")
    
    pages = {
        "About Google Gemini Pro": home,
        "Google Gemini PDF": pdf_chat,
        "Google Gemini Image": image_generator,
        "Google Gemini Blog Generator": blog_generator,
    }
    # page_titles = {
    #     "About Google Gemini Pro": "💡 About Google Gemini Pro",
    #     "Google Gemini PDF": "📄 Google Gemini PDF",
    #     "Google Gemini Image": "🖼️ Google Gemini Image",
    #     "Google Gemini Blog Generator": "📝 Google Gemini Blog Generator
    #     # "Generator": "📝 Google Gemini Blog ",
    # }
    
    page_titles = {
    "About Google Gemini Pro": "💡 About Google Gemini Pro",
    "Google Gemini PDF": "📄 Google Gemini PDF",
    "Google Gemini Image": "🖼️ Google Gemini Image",
    "Google Gemini Blog Generator": "📝 Google Gemini Blog Generator",  
    }

    page_selection = st.sidebar.radio("GenAI Tools:", list(page_titles.values()))
    selected_page = list(page_titles.keys())[list(page_titles.values()).index(page_selection)]
    pages[selected_page]()

if __name__ == "__main__":
    main()
