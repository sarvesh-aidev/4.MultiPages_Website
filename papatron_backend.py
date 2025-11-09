from flask import Flask, request, jsonify
from dotenv import load_dotenv
import os
import logging
from PIL import Image
import google.generativeai as genai

# Initialize Flask app
app = Flask(__name__)

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# Load environment variables
load_dotenv()

# Configure Generative AI API
API_KEY = os.getenv("GENERATIVE_AI_API_KEY")
if not API_KEY:
    logging.error("API key for Generative AI not found. Please check your .env file.")
    raise ValueError("API key not found")

genai.configure(api_key=API_KEY)

# Helper function to process the image and prompt
def get_gemini_response(input_prompt, image_path):
    try:
        model = genai.GenerativeModel('gemini-1.5-pro')
        with open(image_path, "rb") as image_file:
            image_blob = image_file.read()
            if input_prompt:
                response = model.generate_content([input_prompt, {'blob': image_blob}])
            else:
                response = model.generate_content({'blob': image_blob})
        return response.text
    except Exception as e:
        logging.error(f"Error in Generative AI response: {e}")
        raise

# Prompt templates for tabs
PROMPT_TEMPLATES = {
    "Baby Image Analysis": "Analyze emotions and features of the baby from the image.",
    "Health Monitoring": "Provide health insights based on the baby’s appearance.",
    "Cry Analysis": "Understand why the baby is crying based on the image.",
    "Sleep Analysis": "Evaluate the baby’s sleep posture and environment."
}

@app.route('/process', methods=['POST'])
def process():
    tab = request.form.get('tab', 'Unknown Feature')
    image = request.files.get('image')

    if not image:
        return jsonify({'error': 'No image uploaded'}), 400

    prompt = request.form.get('prompt', PROMPT_TEMPLATES.get(tab, 'Enter details for analysis.'))

    image_path = 'uploaded_image.png'
    try:
        # Save the uploaded image temporarily
        image.save(image_path)

        # Log the feature being processed
        logging.info(f"Processing feature: {tab}")

        # Generate response using the model
        response_text = get_gemini_response(prompt, image_path)

        return jsonify({'response': response_text})
    except Exception as e:
        logging.error(f"Error during processing: {e}")
        return jsonify({'error': f'An error occurred while processing the request: {str(e)}'}), 500
    finally:
        # Clean up temporary image file
        if os.path.exists(image_path):
            os.remove(image_path)

if __name__ == '__main__':
    app.run(debug=True)
