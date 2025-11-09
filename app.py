import requests
import json
import os
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Retrieve API key from environment variable
API_KEY = os.getenv("GOOGLE_API_KEY")

# Configure the generative AI client with the API key
genai.configure(api_key=API_KEY)

def send_ccrs_request():
    """Sends a request to Gemini for CCRs

    Returns:
        A list of CCRs
    """

    # Construct the API request URL and headers
    api_url = "https://api.gemini.com/ccrs"
    headers = {
        "X-GEMINI-APIKEY": API_KEY
    }

    # Make the API request
    response = requests.get(api_url, headers=headers)

    # Check if the request was successful
    response.raise_for_status()

    # Parse the response
    ccrs = response.json()

    return ccrs

def send_test_iteration_request(ccr_id, test_number):
    """Sends a request to Gemini for a specific test iteration

    Args:
        ccr_id: The ID of the CCR
        test_number: The test number within the CCR

    Returns:
        The test iteration results
    """

    # Construct the API request URL and headers
    api_url = f"https://api.gemini.com/ccrs/{ccr_id}/tests/{test_number}"
    headers = {
        "X-GEMINI-APIKEY": API_KEY
    }

    # Make the API request
    response = requests.get(api_url, headers=headers)

    # Check if the request was successful
    response.raise_for_status()

    # Parse the response
    test_iteration_results = response.json()

    return test_iteration_results

def main():
    # Get all CCRs
    ccrs = send_ccrs_request()

    # Iterate over each CCR
    for ccr in ccrs:
        ccr_id = ccr["id"]

        # Get test iterations for the CCR
        test_iterations = send_test_iteration_request(ccr_id, 1)  # Replace 1 with the desired test number

        # Process test iteration results
        # ...

if __name__ == "__main__":
    main()
