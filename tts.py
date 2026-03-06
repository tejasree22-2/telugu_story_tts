#!/usr/bin/env python3
"""
Telugu Story Text-to-Speech Generator

This script reads Telugu text from story files and converts them to MP3 audio
using the Sarvam AI Text-to-Speech API with the bulbul:v3 model.
"""

import os
import base64
import requests
from dotenv import load_dotenv


def load_api_key():
    """
    Load the Sarvam AI API key from the .env file.
    
    Returns:
        str: The API key for Sarvam AI authentication
    """
    load_dotenv()
    api_key = os.getenv("SARVAM_API_KEY")
    if not api_key:
        raise ValueError("SARVAM_API_KEY not found in .env file")
    return api_key


def read_story_file(filename):
    """
    Read the contents of a story text file.
    
    Args:
        filename (str): Path to the text file containing the story
        
    Returns:
        str: The contents of the file as a string
    """
    with open(filename, "r", encoding="utf-8") as f:
        return f.read()


def generate_speech(text, api_key, output_filename):
    """
    Convert text to speech using Sarvam AI TTS API and save as MP3.
    
    Args:
        text (str): The Telugu text to convert to speech
        api_key (str): Sarvam AI API key for authentication
        output_filename (str): Path where the MP3 file will be saved
    """
    # Sarvam AI TTS API endpoint
    url = "https://api.sarvam.ai/text-to-speech"
    
    # Request headers including API key for authentication
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    
    # Request payload with text and model configuration
    # target_language_code "te-IN" is for Telugu (India)
    # model "bulbul:v3" is the latest Sarvam TTS model
    # format "mp3" specifies the output audio format
    payload = {
        "text": text,
        "target_language_code": "te-IN",
        "model": "bulbul:v3",
        "format": "mp3"
    }
    
    # Send POST request to Sarvam AI TTS API
    response = requests.post(url, headers=headers, json=payload)
    
    # Check if the request was successful
    response.raise_for_status()
    
    # Parse the API response to get the base64-encoded audio
    result = response.json()
    audio_base64 = result["audios"][0]
    
    # Decode the base64 audio data to bytes
    audio_bytes = base64.b64decode(audio_base64)
    
    # Write the audio bytes to an MP3 file
    with open(output_filename, "wb") as f:
        f.write(audio_bytes)
    
    print(f"Successfully generated: {output_filename}")


def main():
    """
    Main function to convert Telugu stories to speech.
    
    Reads story files and generates MP3 audio for each story.
    """
    # Load API key from .env file
    api_key = load_api_key()
    
    # Define input story files and corresponding output MP3 files
    stories = [
        ("story1.txt", "story1.mp3"),
        ("story2.txt", "story2.mp3")
    ]
    
    # Process each story file
    for input_file, output_file in stories:
        # Read the Telugu text from the story file
        text = read_story_file(input_file)
        
        # Generate speech and save as MP3
        generate_speech(text, api_key, output_file)


if __name__ == "__main__":
    main()
