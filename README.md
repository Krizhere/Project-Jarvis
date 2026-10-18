# 🤖 Project Jarvis — Voice-Controlled Personal Assistant

Project Jarvis is a Python-based voice assistant that responds to voice commands and helps automate everyday desktop tasks. Inspired by intelligent virtual assistants, it combines speech recognition, text-to-speech, browser automation, music playback, and news fetching in a simple application.

## ✨ Features

- 🎙️ **Voice Activation:** Activates when the wake word `Jarvis` is recognized.
- 🗣️ **Speech Recognition:** Converts spoken commands into text using Google's speech recognition service.
- 🔊 **Text-to-Speech:** Responds to commands with spoken feedback using `pyttsx3`.
- 🌐 **Website Automation:** Opens popular websites through voice commands.
- 🎵 **Music Playback:** Plays predefined songs on YouTube using a custom music library.
- 📰 **News Headlines:** Fetches the latest top headlines using NewsAPI.
- ⚡ **Command Processing:** Maps recognized phrases to specific actions.
- 🔄 **Continuous Listening:** Remains active and waits for the wake word to receive new commands.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core application logic |
| SpeechRecognition | Voice input and speech-to-text |
| PyAudio | Microphone audio capture |
| pyttsx3 | Text-to-speech responses |
| Webbrowser | Opening websites and YouTube links |
| Requests | Sending HTTP requests to NewsAPI |
| NewsAPI | Fetching news headlines |

## 🧠 How It Works

1. **Listen:** Jarvis continuously listens through the microphone for its wake word.
2. **Activate:** When the word `Jarvis` is recognized, it prompts the user for a command.
3. **Recognize:** The assistant converts the spoken command into text.
4. **Process:** The command processor checks the recognized text and determines the corresponding action.
5. **Execute:** Jarvis opens a website, plays a song, or fetches news according to the command.
6. **Respond:** The assistant provides spoken feedback and returns to listening for another command.

## 💬 Available Voice Commands

| Voice command | Action |
|---|---|
| `Jarvis` | Activates the assistant |
| `Open YouTube` | Opens YouTube |
| `Open Google` | Opens Google |
| `Open Facebook` | Opens Facebook |
| `Open LinkedIn` | Opens LinkedIn |
| `Play stealth` | Opens the configured Stealth music link |
| `Play march` | Opens the configured March music link |
| `Play skyfall` | Opens the configured Skyfall music link |
| `Play wolf` | Opens the configured Wolf music link |
| `News` | Fetches and prints up to five top news headlines |

*Note: Music commands are limited to songs configured in `musicLibrary.py`. News headlines are currently requested for the United States.*

## 📁 Project Structure

```text
Project-Jarvis/
│
├── main.py             # Main application and voice command handling
├── musicLibrary.py     # Predefined song names and YouTube URLs
├── requirements.txt    # Python dependencies
├── .gitignore          # Git exclusion rules
└── README.md           # Project documentation
```

## 🚀 Getting Started

### Prerequisites

- Python installed on your system.
- A working microphone and speaker.
- An internet connection for speech recognition, opening websites, and fetching news.
- A NewsAPI API key for the news feature.

### 1. Clone the Repository

```bash
git clone https://github.com/Krizhere/Project-Jarvis.git
cd Project-Jarvis
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the environment on Windows:

```bash
.venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

If PyAudio installation fails, install a compatible version for your Python version and operating system before proceeding.

### 4. Configure NewsAPI

Get an API key from [NewsAPI](https://newsapi.org/).

The current implementation uses a NewsAPI key directly in `main.py`. For safer configuration, move it to an environment variable rather than committing credentials to GitHub.

For example, in `main.py`:

```python
import os

newsApi = os.getenv("NEWS_API_KEY")
```

Set the environment variable in Windows PowerShell:

```powershell
$env:NEWS_API_KEY = "your_api_key_here"
```

### 5. Run Jarvis

```bash
python main.py
```

Wait for the assistant to start, say **"Jarvis"**, and then speak one of the supported commands.

## 🎵 Customizing the Music Library

You can add or change songs by editing `musicLibrary.py`.

```python
music = {
    "stealth": "YOUR_YOUTUBE_URL",
    "march": "YOUR_YOUTUBE_URL",
    "skyfall": "YOUR_YOUTUBE_URL",
    "wolf": "YOUR_YOUTUBE_URL"
}
```

Use a song name as the key and its YouTube URL as the value. The assistant uses this mapping to find and open the requested song.

## ⚠️ Current Limitations

- The assistant recognizes a predefined set of commands rather than understanding arbitrary natural-language requests.
- Music playback depends on entries in the music library.
- News fetching requires an internet connection and a valid API key.
- Speech recognition relies on Google's online recognition service.
- The current implementation is designed around a continuous microphone-listening loop.
- The news feature prints headlines in the terminal rather than reading them aloud.

## 🔮 Future Improvements

- Add more voice commands for system operations and productivity.
- Introduce more robust wake-word detection.
- Read news headlines aloud using text-to-speech.
- Add weather updates and web search capabilities.
- Improve error handling for microphone and network failures.
- Move API keys into environment variables and improve configuration management.
- Add support for more flexible natural-language commands.

## 🎯 Project Objective

The objective of Project Jarvis is to explore voice-driven human-computer interaction and demonstrate how Python libraries and external APIs can be combined to build a personal assistant that automates common tasks.

## 👨‍💻 Author

**Krish Kumar**

- GitHub: [@Krizhere](https://github.com/Krizhere)
- Repository: [Project-Jarvis](https://github.com/Krizhere/Project-Jarvis)

---

If you find this project useful, consider giving the repository a ⭐ on GitHub.
