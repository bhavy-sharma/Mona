# Mona AI Desktop Assistant

A cool desktop assistant with voice-reactive UI, similar to Jarvis.

## Features (MVP)
- 🎤 Voice Commands ("Hey Mona → Open Chrome")
- 🎨 Animated UI that reacts to voice pressure
- 🖥️ PC Automation (Open apps, screenshots, system info)
- 🧠 AI Brain integration ready
- 📊 System Monitoring (CPU, RAM, Battery)

## Tech Stack
- Python
- PyQt6 (UI with animations)
- SpeechRecognition (Voice input)
- pyttsx3 (Text-to-Speech)
- psutil (System monitoring)
- pyautogui (Automation)

## Installation

```bash
pip install PyQt6 SpeechRecognition pyttsx3 psutil pyautogui
```

## Usage

```bash
python main.py
```

Say "Hey Mona" followed by commands like:
- "Open Chrome"
- "Open VS Code"
- "Play music"
- "What's my CPU usage?"
