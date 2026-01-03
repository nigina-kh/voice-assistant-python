# Voice Virtual Assistant
# Created by Nigina Khasanova

A Voice Virtual Assistant built in **Python** that listens to your voice, processes commands, and responds with realistic speech using **Eleven Labs Text-to-Speech (TTS)**.
This project demonstrates Python programming, API integration, and modular coding skills, making it suitable for a professional portfolio.

---

## Features

* **Speech-to-Text**: Converts spoken words into text using the `SpeechRecognition` library (Google STT).
* **Command Processing**: Handles basic voice commands:
    * *"What time is it?"* — Returns the current local time.
    * *"What's your name?"* — The assistant introduces itself.
    * *"Exit"* or *"Quit"* — Gracefully stops the assistant.
* **Natural Speech**: Converts text responses into high-quality, human-like audio via the Eleven Labs API.
* **Automatic Playback**: Responses are played back immediately through the system speakers.
* **Modular Design**: Code is split into specific modules (STT, TTS, Commands) for easy maintenance and scaling.

---


## Installation

1.  **Clone the repository**
    ```bash
    git clone [https://github.com/yourusername/voice-assistant.git](https://github.com/yourusername/voice-assistant.git)
    cd voice-assistant
    ```

2.  **Install dependencies**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Set up environment variables**
    Keep your API keys secure by using environment variables.

    **On Linux / macOS (bash/zsh):**
    ```bash
    export ELEVEN_API_KEY="your_api_key_here"
    export VOICE_ID="your_voice_id_here"
    ```

    **On Windows (cmd):**
    ```cmd
    set ELEVEN_API_KEY=your_api_key_here
    set VOICE_ID=your_voice_id_here
    ```


---

## Usage

Run the main application:
```bash
python voice_assistant.py