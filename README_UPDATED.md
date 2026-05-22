# MONA AI - Voice Reactive Desktop Assistant

## ✅ Project Status: FULLY WORKING

MONA is a modern, voice-reactive AI desktop assistant with an Indian female voice and glassmorphism UI.

---

## 🎯 Features Implemented

### ✨ Modern Interface
- **Glassmorphism Design** - Beautiful translucent panels with gradient backgrounds
- **Animated Avatar** - Visual representation with voice-reactive animations
- **Real-time System Monitor** - CPU, RAM, and battery status
- **Task List** - Visual display of pending tasks
- **Command History** - Track recent voice commands

### 🗣️ Voice System
- **Indian Female Voice (Hindi)** - Natural sounding with slower speech rate (100 wpm)
- **Higher Pitch (1.2)** - More feminine tone
- **Voice Recognition** - Microphone input when PyAudio is available
- **Text-to-Speech** - Clear, understandable output

### 💻 Commands Supported

#### Application Launching
- "Open Chrome" / "Open browser" / "Open Google"
- "Open VS Code" / "Open code editor"
- "Open Firefox"
- "Open Brave" / "Open Brave browser"
- "Open terminal" / "Open command"
- "Open text editor" / "Open notepad" / "Open editor"
- "Open file manager" / "Open files"
- "Open calculator"
- "Open Spotify" / "Play music"

#### Task Management
- "Add task [task name]" - Add new task to list
- "New task [task name]" - Alternative task creation
- "Set a reminder" - Create reminder

#### System Commands
- "What time is it" - Current time
- "What's the date" - Current date
- "Volume up" / "Increase volume"
- "Volume down" / "Decrease volume"
- "Mute volume"
- "Take screenshot" / "Capture screen"
- "Lock screen"

#### Conversational
- "Hello" / "Hi" / "Hey"
- "How are you"
- "Thank you" / "Thanks"
- "What is your name" / "Who are you"

---

## 🚀 How to Run

```bash
cd /workspace
python3 main.py
```

### Requirements
- Python 3.8+
- PyQt6
- pyttsx3 (with espeak-ng)
- speech_recognition
- psutil
- pyautogui (optional, for screenshots)

### Install Dependencies
```bash
pip install -r requirements.txt
sudo apt-get install espeak-ng libespeak1
```

---

## 📁 Project Structure

```
/workspace/
├── main.py                 # Application entry point
├── ui/
│   └── dashboard.py        # Main UI with avatar and commands
├── voice/
│   └── speech.py           # Voice recognition module
├── automation/
│   └── pc_tasks.py         # PC automation (app launching, etc.)
├── ai/
│   └── brain.py            # AI logic (future expansion)
├── web/
│   └── search.py           # Web search functionality
└── assets/
    └── avatar.mp4          # Optional video avatar
```

---

## 🔧 Configuration

### Voice Settings (in `ui/dashboard.py`)
```python
engine.setProperty('rate', 100)    # Speech speed (lower = slower)
engine.setProperty('volume', 0.95) # Volume level
engine.setProperty('pitch', 1.2)   # Pitch (higher = more feminine)
```

### Adding Custom Commands
Edit the `process_command()` method in `ui/dashboard.py`:

```python
elif "your command" in command_lower:
    self.execute_action("your_action")
    self.speak("Your response")
```

Then add the action handler in `execute_action()`.

---

## 🎤 Using Voice Commands

1. Click **"Start Listening"** button
2. Speak your command clearly
3. MONA will process and respond
4. Click **"Stop Listening"** to pause

**Note:** Microphone requires PyAudio. If unavailable, the system uses simulated input for testing.

---

## 🐛 Troubleshooting

### No Sound
```bash
# Install audio dependencies
sudo apt-get install espeak-ng libespeak1
```

### Microphone Not Working
```bash
# Install PyAudio
sudo apt-get install python3-pyaudio
# or
pip install pyaudio
```

### Qt Platform Issues
```bash
# Use offscreen mode for headless systems
export QT_QPA_PLATFORM=offscreen
python3 main.py
```

---

## 📋 Future Enhancements

- [ ] Real alarm/reminder system with notifications
- [ ] Integration with calendar apps
- [ ] Email reading and composition
- [ ] Smart home control
- [ ] Multi-language support
- [ ] Custom wake word detection
- [ ] Advanced AI responses (LLM integration)

---

## 🎬 Demo Commands

Try these after starting MONA:

1. "Hello" - Greeting response
2. "What time is it" - Time announcement
3. "Add task call mom at 5 PM" - Task management
4. "Open Chrome" - App launching
5. "How are you" - Conversational response

---

## 👩‍💻 Developer Notes

MONA is designed to be extensible. Key areas for customization:

- **Voice Selection**: Modify `voice_priorities` in `speak()` method
- **UI Styling**: Edit QSS stylesheets in `init_ui()`
- **Command Parsing**: Extend `process_command()` logic
- **Automation**: Add new actions in `pc_tasks.py`

---

## 📄 License

This project is open source and available for personal and educational use.

---

**Created with ❤️ for the Mona Project**
