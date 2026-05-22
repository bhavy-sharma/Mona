# 🚀 Mona AI Assistant - Setup Guide

## Quick Start

### 1. Install Dependencies

```bash
cd Mona
pip install -r requirements.txt
```

### 2. Run Mona

```bash
python main.py
```

## Detailed Installation

### Windows

1. **Install Python 3.8+** from [python.org](https://www.python.org)

2. **Install required packages:**
   ```bash
   pip install PyQt6 SpeechRecognition pyttsx3 psutil pyautogui
   ```

3. **Optional: Better audio support**
   ```bash
   pip install pyaudio
   ```
   If you get errors, download PyAudio wheel from: https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio

4. **Run Mona:**
   ```bash
   python main.py
   ```

### macOS

1. **Install Python 3.8+** (comes pre-installed on newer macOS)

2. **Install packages:**
   ```bash
   pip install PyQt6 SpeechRecognition pyttsx3 psutil pyautogui
   ```

3. **Grant permissions:**
   - Go to System Preferences → Security & Privacy → Privacy
   - Grant permissions for:
     - Microphone (for voice commands)
     - Accessibility (for automation)
     - Screen Recording (for screenshots)

4. **Run Mona:**
   ```bash
   python main.py
   ```

### Linux

1. **Install system dependencies:**
   ```bash
   # Ubuntu/Debian
   sudo apt-get install python3-pip python3-pyaudio portaudio19-dev
   
   # Fedora
   sudo dnf install python3-pip python3-pyaudio portaudio-devel
   ```

2. **Install Python packages:**
   ```bash
   pip install PyQt6 SpeechRecognition pyttsx3 psutil pyautogui
   ```

3. **Run Mona:**
   ```bash
   python main.py
   ```

## Features Demo

### Voice Commands (Simulated in MVP)

Click "Start Listening" to begin. The app will:
- Show animated voice-reactive circle
- Simulate voice commands (until real mic input is added)
- Execute commands like:
  - "Open Chrome"
  - "Open VS Code"
  - "Play music"
  - "Take a screenshot"

### System Monitoring

Real-time display of:
- CPU Usage %
- RAM Usage %
- Battery Status (if laptop)

### Automation

- Launch applications
- Take screenshots
- Search the web
- Control volume (platform-dependent)

## Troubleshooting

### PyQt6 not found
```bash
pip install --upgrade PyQt6
```

### Microphone not working
- Check microphone permissions in OS settings
- Test with: `python -m speech_recognition`

### App won't open
- Make sure you're in the `Mona` directory
- Check Python version: `python --version` (should be 3.8+)

## Next Steps

1. **Week 1**: ✅ UI + Voice Input (Done!)
2. **Week 2**: Real voice recognition integration
3. **Week 3**: AI Brain enhancements
4. **Week 4**: Web automation
5. **Week 5**: Smart workflows

## Project Structure

```
Mona/
├── main.py              # Entry point
├── requirements.txt     # Dependencies
├── README.md           # This file
├── ui/
│   └── dashboard.py    # Main UI with animations
├── ai/
│   └── brain.py        # Command processing
├── voice/
│   └── speech.py       # Voice recognition
├── automation/
│   └── pc_tasks.py     # PC automation
└── web/
    └── search.py       # Web search
```

## Tips

- The voice-reactive circle currently simulates voice pressure
- To integrate real microphone: uncomment voice module in dashboard
- Customize app paths in `automation/pc_tasks.py` for your system
- Add more commands in `ai/brain.py`

Enjoy using Mona! 🎉
