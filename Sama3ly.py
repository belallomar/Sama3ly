import streamlit as st
import sounddevice as sd
import soundfile as sf
import numpy as np
import time
import requests
import requests
from IPython.display import Audio
import time
import pyttsx3
from transformers import pipeline
from openai import AzureOpenAI

def query(payload):
    API_URL = "https://api-inference.huggingface.co/models/facebook/mms-tts-eng"
    headers = {"Authorization": "Bearer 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"}
    response = requests.post(API_URL, headers=headers, json=payload)
    return response.content

import logging

def askhug(text):
    audio_bytes = query({"inputs": text,})
    #Audio(audio_bytes)
    engine = pyttsx3.init()  # Initialize the text-to-speech engine
    engine.setProperty('rate', 150)  # Adjust speech rate (optional)
    engine.setProperty('volume', 0.9)  # Adjust volume (optional)
    engine.say(text)  # Set the text to be spoken
    engine.runAndWait()


def record_audio(filename="recording.wav", fs=44100, channels=2, silence_threshold=0.001, final_pause=2):
    print("Recording...")
    audio_data = []
    silence_timer = 0
    while True:
        if st.button("Stop Recording", key="stop_recording"):
            break

        chunk = sd.rec(int(0.8 * fs), samplerate=fs, channels=channels)
        sd.wait()
        audio_data.extend(chunk)

        if np.mean(np.abs(chunk)) < silence_threshold:
            silence_timer += 2
            if silence_timer >= final_pause:
                break
        else:
            silence_timer = 0

    audio_data = np.array(audio_data)
    sf.write(filename, audio_data, fs)
    print("Recording finished.")
    return filename

def transcribe_audio(filename):
    API_URL = "https://api-inference.huggingface.co/models/openai/whisper-large-v3-turbo"
    headers = {"Authorization": "Bearer hf_yrJklqWKGpzUPress your API key here"}  # Replace with your API key

    with open(filename, "rb") as f:
        data = f.read()
    response = requests.post(API_URL, headers=headers, data=data)
    return response.json()["text"]

def ask_question(client, user_topic, questions):
    system_text = "I am an examiner to examine you on a chosen topic. Ask me a short single question about the topic you will send me."
    if len(questions) == 0:
        user_message = f"Ask me a short question for a 10 year old that requires an answer which is no longer than 2 lines according to {user_topic}"
    else:
        previous_questions = ", ".join(questions)
        user_message = f"Ask me another short question that requires an answer which is no longer than 2 lines according to {user_topic}. The previous questions were: {previous_questions}"

    messages = [
        {"role": "system", "content": system_text},
        {"role": "user", "content": user_message},
    ]
    question = client.chat.completions.create(
        model="belall", messages=messages, temperature=0.7, max_tokens=800
    )
    return question.choices[0].message.content

def review_answer(client, user_topic, user_answer, question):
    system_message = f"I am an instructor named Bard who helps in examining 10 year old children with questions in their topics. If the answer is acceptable, I will tell them 'correct.' If the answer is wrong, I will tell them 'incorrect' and provide three suggestions for improving the answer. I will also share an interesting fact about the topic but briefly. The topic was {user_topic} and the question was {question}."
    messages = [{"role": "system", "content": system_message}, {"role": "user", "content": user_answer}]
    review = client.chat.completions.create(
        model="belall", messages=messages, temperature=0.7, max_tokens=400
    )
    return review.choices[0].message.content

# Configure Azure OpenAI client (replace placeholders with your credentials)
azure_oai_endpoint = "https://belall44.openai.azure.com/openai/deployments/belall/chat/completions?api-version=2023-03-15-preview"
azure_oai_key = "8f1c21a1dbe1459cb56fc9c2d9b5d426"
azure_oai_deployment = "belall"

client = AzureOpenAI(azure_endpoint=azure_oai_endpoint, api_key=azure_oai_key, api_version="2024-02-15-preview")

def main():
    st.title("Interactive Learning Assistant")

    user_topic = st.text_input("Enter the topic you want to learn about:")

    if user_topic:
        questions = []
        while True:
            question = ask_question(client, user_topic, questions)
            askhug(question)
            #st.audio(audio_data, format="audio/ogg", sample_rate=sample_rate)
            st.write(question)

            # Allow user to record their answer
            st.write("Record your answer:")
            if st.button("Start Recording", key="start_recording"):
                filename = record_audio()
            else:
                continue  # Wait for the button to be pressed

            # Transcribe the user's answer
            user_answer = transcribe_audio(filename)
            st.write("Your answer:", user_answer)

            # Get feedback from the AI
            review = review_answer(client, user_topic, user_answer, question)
            st.audio(askhug(review), format="audio/ogg")
            st.write(review)

            questions.append(question)

            # Ask user if they want to continue with the same topic or choose a new one
            choice = st.radio("Do you want to continue with this topic or choose a new one?", ("Continue", "New Topic"))
            if choice == "New Topic":
                break

if __name__ == "__main__":
    main()