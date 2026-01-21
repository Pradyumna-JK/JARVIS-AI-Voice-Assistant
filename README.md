<h1 align="center">J.A.R.V.I.S – AI Voice Assistant</h1>

<div align="center">

![Made with Python](https://img.shields.io/badge/Made%20With-Python-blue)
![Platform](https://img.shields.io/badge/Platform-Windows-green)
![Status](https://img.shields.io/badge/Status-Working-success)

</div>

---

## 👤 Project Owner
**Developed by: Pradyumna**

---

## 📌 Project Description
J.A.R.V.I.S is a Python-based AI voice assistant that listens to user voice commands, processes them, and responds using text-to-speech.

The assistant can perform basic automation tasks such as opening websites, searching information using Wikipedia, answering simple questions, and telling the current time.

This project was customized, stabilized, and demonstrated as part of a **placement assignment** to showcase Python programming, speech recognition, and automation skills.

---

## ⚙️ Features
- Voice-based interaction
- Speech-to-text using microphone
- Text-to-speech responses
- Wikipedia information search
- Open Google, YouTube, and Amazon
- Time query
- Basic conversational responses
- Exit and control commands

---

## 🛠️ Technologies Used
- Python 3.10
- SpeechRecognition
- pyttsx3 (Text-to-Speech)
- Wikipedia API
- Webbrowser module

---

## 📦 Requirements
- Python 3.10
- Microphone
- Internet connection (for speech recognition & Wikipedia)

---

## ▶️ How to Run the Project

### Step 1: Create Virtual Environment
```bash
py -3.10 -m venv venv
venv\Scripts\activate

Step 2: Install Required Packages
pip install speechrecognition pyttsx3 wikipedia pyaudio

Step 3: Run the Assistant
python jarvis.py