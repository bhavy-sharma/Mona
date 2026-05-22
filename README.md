# MONA AI Assistant - Voice Reactive Desktop Assistant

A modern, voice-reactive desktop assistant with an Indian female avatar and extended command support.

## Features

### 🎥 Video Avatar
- Modern glassmorphism UI design
- Animated Indian female avatar representation
- Voice-reactive animations that pulse with speech
- Status indicators for listening/speaking states

### 🗣️ Voice Control
- **Slower, clearer speech** (120 WPM for better comprehension)
- Priority on Indian English female voice
- Natural voice responses with appropriate pitch

### 💬 Extended Commands

#### Application Commands
- "Open Chrome" / "Open browser" / "Open Google"
- "Open VS Code" / "Open Visual Studio Code"
- "Open Spotify" / "Play music"
- "Open Firefox"
- "Open Notepad" / "Open text editor"
- "Open Calculator"
- "Open File Explorer"

#### System Commands
- "Shutdown computer"
- "Restart computer"
- "Lock screen"
- "Take screenshot"
- "Volume up" / "Volume down" / "Mute volume"

#### Information Commands
- "What time is it?"
- "What's the date?"
- "Check weather"

#### Conversational Commands
- "Hello" / "Hi" / "Hey"
- "How are you?"
- "Thank you" / "Thanks"
- "What is your name?" / "Who are you?"

## Installation

```bash
# Install dependencies
pip install PyQt6 pyttsx3 SpeechRecognition psutil pyautogui

# For audio support (Linux)
sudo apt-get install portaudio19-dev python3-pyaudio
```

## Usage

```bash
python main.py
```

### Adding Custom Avatar Video

To add a real video avatar:
1. Place an MP4 video file in `/workspace/assets/`
2. Name it `avatar.mp4` or `indian_female_avatar.mp4`
3. The video will automatically load and play when Mona speaks

## Project Structure

```
/workspace/
├── main.py              # Entry point
├── ui/
│   └── dashboard.py     # Main UI with avatar and commands
├── voice/
│   └── speech.py        # Voice recognition module
├── automation/
│   └── pc_tasks.py      # PC automation tasks
├── ai/
│   └── brain.py         # AI processing (future)
├── web/
│   └── search.py        # Web search capabilities
└── assets/
    └── avatar.mp4       # Optional video avatar
```

## Requirements

- Python 3.8+
- PyQt6
- pyttsx3
- SpeechRecognition
- psutil
- PyAutoGUI

## License

MIT License
