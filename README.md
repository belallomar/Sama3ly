# Sama3ly — Interactive Voice Learning Assistant

An early prototype of **Sama3ly** (Arabic for *"Listen to me"* / *"Quiz me"*), an interactive voice-enabled study assistant built with Python, Streamlit, Azure OpenAI, and speech-to-text / text-to-speech pipelines. The application takes a study topic, generates concise quiz questions, records spoken answers from the microphone, transcribes them, and provides spoken and written feedback[cite: 2].

## Repository Structure

- **`Sama3ly.py`:** Main Streamlit application orchestrating question generation (`ask_question`), text-to-speech playback (`askhug` / `query`), microphone audio recording (`record_audio`), Whisper transcription (`transcribe_audio`), and answer evaluation (`review_answer`)[cite: 2].
- **`A-Project.ipynb`:** Exploratory Jupyter Notebook used while prototyping and testing components[cite: 2].
- **`MeloTTS/` & `melo/`:** Included MeloTTS module/experimentation files from early TTS exploration[cite: 2].
- **`requirements.txt` & `setup.py`:** Python dependencies and package setup files[cite: 2].
- **`system.txt`, `docs/`, `test/`, & `testing myapp.docx`:** Prompt notes, documentation, test files, and sample audio recordings (`recording.wav`, `my_recording.wav`, `continuous_recording.wav`)[cite: 2].

## How `Sama3ly.py` Works

1. **Topic Selection:** Enter a topic you want to study in the Streamlit interface[cite: 2].
2. **Question Generation (`AzureOpenAI`):** Generates a short, clear question on the chosen topic while tracking previous questions in the session to avoid repetition[cite: 2].
3. **Spoken Questions & Feedback (TTS):** Uses Hugging Face's `facebook/mms-tts-eng` endpoint alongside local `pyttsx3` speech synthesis to read questions and reviews aloud[cite: 2].
4. **Voice Answer Capture & Transcription (STT):** Records microphone input via `sounddevice` and `soundfile` (`recording.wav`) and transcribes the audio using Hugging Face's `openai/whisper-large-v3-turbo` model[cite: 2].
5. **Answer Review:** Evaluates the response via Azure OpenAI—marking it `'correct'` or `'incorrect'` (with three actionable suggestions when incorrect) and sharing a brief related fact before letting you continue or switch topics[cite: 2].

## Tech Stack

- **UI Framework:** Streamlit[cite: 2]
- **LLM Examiner & Evaluator:** Azure OpenAI (`openai.AzureOpenAI`)[cite: 2]
- **Speech-to-Text (STT):** Hugging Face Inference API (`openai/whisper-large-v3-turbo`)[cite: 2]
- **Text-to-Speech (TTS):** Hugging Face Inference API (`facebook/mms-tts-eng`), `pyttsx3`, and MeloTTS experiments[cite: 2]
- **Audio Capture:** `sounddevice`, `soundfile`, `numpy`[cite: 2]

## Notes from an Earlier Build

This is an archived early prototype preserved as a learning snapshot:
- API credentials have been replaced with placeholders; configure your own Azure OpenAI endpoint/key and Hugging Face token before running[cite: 2].
- Streamlit reruns scripts on widget interaction, so the recording loop inside `Sama3ly.py` behaves as an experimental prototype rather than a production state machine[cite: 2].

## How to Run

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
