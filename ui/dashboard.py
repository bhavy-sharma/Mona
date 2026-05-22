"""
Mona Dashboard - Main UI with Voice-Reactive Animation
Features:
- Circular animated interface that pulses with voice pressure
- Real-time system monitoring
- Command history display
- Modern dark theme with neon accents
"""

from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
    QLabel, QPushButton, QFrame, QGraphicsDropShadowEffect
)
from PyQt6.QtCore import (
    Qt, QTimer, QPropertyAnimation, QEasingCurve, 
    pyqtProperty, QPointF, QRectF
)
from PyQt6.QtGui import (
    QPainter, QColor, QRadialGradient, QPen, QFont, 
    QBrush, QPainterPath
)
import psutil
from datetime import datetime


class VoiceReactiveCircle(QWidget):
    """Animated circle that reacts to voice pressure"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self._radius = 100
        self._voice_pressure = 0.0
        self._base_radius = 100
        self._max_radius = 150
        self._pulse_phase = 0
        
        # Set minimum size
        self.setMinimumSize(300, 300)
        self.setMaximumSize(300, 300)
        
        # Animation timer
        self.animation_timer = QTimer()
        self.animation_timer.timeout.connect(self.update_animation)
        self.animation_timer.start(50)  # 20 FPS
        
    @pyqtProperty(float)
    def voice_pressure(self):
        return self._voice_pressure
    
    @voice_pressure.setter
    def voice_pressure(self, value):
        self._voice_pressure = max(0.0, min(1.0, value))
        self.update()
    
    def set_voice_level(self, level):
        """Set voice pressure level (0.0 to 1.0)"""
        self.voice_pressure = level
    
    def update_animation(self):
        """Update animation state"""
        self._pulse_phase += 0.1
        self.update()
    
    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        
        # Get center and calculate current radius
        center = QPointF(self.width() / 2, self.height() / 2)
        current_radius = self._base_radius + (self._voice_pressure * 50)
        
        # Create gradient
        gradient = QRadialGradient(center, current_radius)
        
        # Color scheme based on state
        if self._voice_pressure > 0.7:
            # High pressure - bright cyan/blue
            gradient.setColorAt(0, QColor(0, 255, 255, 255))
            gradient.setColorAt(0.5, QColor(0, 150, 255, 200))
            gradient.setColorAt(1, QColor(0, 100, 255, 0))
        elif self._voice_pressure > 0.3:
            # Medium pressure - blue
            gradient.setColorAt(0, QColor(0, 200, 255, 255))
            gradient.setColorAt(0.5, QColor(0, 100, 200, 180))
            gradient.setColorAt(1, QColor(0, 50, 150, 0))
        else:
            # Low pressure - subtle blue
            gradient.setColorAt(0, QColor(0, 150, 255, 200))
            gradient.setColorAt(0.5, QColor(0, 80, 180, 100))
            gradient.setColorAt(1, QColor(0, 40, 120, 0))
        
        # Draw main circle
        painter.setBrush(QBrush(gradient))
        painter.setPen(QPen(QColor(0, 200, 255, 150), 3))
        painter.drawEllipse(center, current_radius, current_radius)
        
        # Draw outer rings based on voice pressure
        if self._voice_pressure > 0.1:
            for i in range(1, 4):
                ring_radius = current_radius + (i * 20 * self._voice_pressure)
                alpha = int(100 * (1 - i/4) * self._voice_pressure)
                painter.setPen(QPen(QColor(0, 200, 255, alpha), 2))
                painter.setBrush(Qt.BrushStyle.NoBrush)
                painter.drawEllipse(center, ring_radius, ring_radius)
        
        # Draw "MONA" text in center
        painter.setPen(QColor(255, 255, 255, 255))
        font = QFont("Arial", 24, QFont.Weight.Bold)
        painter.setFont(font)
        painter.drawText(
            QRectF(0, 0, self.width(), self.height()),
            Qt.AlignmentFlag.AlignCenter,
            "MONA"
        )


class SystemMonitor(QWidget):
    """Displays CPU, RAM, and other system stats"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.init_ui()
        
        # Timer for updating system stats
        self.update_timer = QTimer()
        self.update_timer.timeout.connect(self.update_stats)
        self.update_timer.start(2000)  # Update every 2 seconds
        
        # Initial update
        self.update_stats()
    
    def init_ui(self):
        layout = QVBoxLayout()
        layout.setSpacing(10)
        
        # Title
        title = QLabel("📊 SYSTEM MONITOR")
        title.setStyleSheet("""
            QLabel {
                color: #00d9ff;
                font-size: 14px;
                font-weight: bold;
                padding: 5px;
            }
        """)
        layout.addWidget(title)
        
        # Stats container
        self.cpu_label = QLabel("CPU: --%")
        self.ram_label = QLabel("RAM: --%")
        self.battery_label = QLabel("Battery: --%")
        
        for label in [self.cpu_label, self.ram_label, self.battery_label]:
            label.setStyleSheet("""
                QLabel {
                    color: #ffffff;
                    font-size: 12px;
                    padding: 3px;
                    background: rgba(0, 50, 80, 0.5);
                    border-radius: 5px;
                }
            """)
            layout.addWidget(label)
        
        self.setLayout(layout)
    
    def update_stats(self):
        """Update system statistics"""
        try:
            cpu_percent = psutil.cpu_percent(interval=0.1)
            ram_percent = psutil.virtual_memory().percent
            
            battery = psutil.sensors_battery()
            if battery:
                battery_percent = battery.percent
                self.battery_label.setText(f"Battery: {battery_percent}%")
            else:
                self.battery_label.setText("Battery: N/A (Desktop)")
            
            self.cpu_label.setText(f"CPU: {cpu_percent:.1f}%")
            self.ram_label.setText(f"RAM: {ram_percent:.1f}%")
            
            # Color coding based on usage
            self.update_color(self.cpu_label, cpu_percent)
            self.update_color(self.ram_label, ram_percent)
            
        except Exception as e:
            print(f"Error updating stats: {e}")
    
    def update_color(self, label, value):
        """Change label color based on value"""
        if value > 80:
            color = "#ff4444"  # Red
        elif value > 50:
            color = "#ffaa00"  # Orange
        else:
            color = "#00ff88"  # Green
        
        label.setStyleSheet(f"""
            QLabel {{
                color: {color};
                font-size: 12px;
                padding: 3px;
                background: rgba(0, 50, 80, 0.5);
                border-radius: 5px;
            }}
        """)


class TaskList(QWidget):
    """Displays pending tasks"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.tasks = ["□ Check email", "□ Meeting 5 PM"]
        self.init_ui()
    
    def init_ui(self):
        layout = QVBoxLayout()
        layout.setSpacing(10)
        
        # Title
        title = QLabel("📋 TASKS")
        title.setStyleSheet("""
            QLabel {
                color: #00d9ff;
                font-size: 14px;
                font-weight: bold;
                padding: 5px;
            }
        """)
        layout.addWidget(title)
        
        # Task items
        self.task_labels = []
        for task in self.tasks:
            label = QLabel(task)
            label.setStyleSheet("""
                QLabel {
                    color: #cccccc;
                    font-size: 11px;
                    padding: 2px;
                }
            """)
            layout.addWidget(label)
            self.task_labels.append(label)
        
        self.setLayout(layout)
    
    def add_task(self, task):
        """Add a new task"""
        self.tasks.append(f"□ {task}")
        label = QLabel(self.tasks[-1])
        label.setStyleSheet("""
            QLabel {
                color: #cccccc;
                font-size: 11px;
                padding: 2px;
            }
        """)
        self.layout().addWidget(label)
        self.task_labels.append(label)


class MainWindow(QMainWindow):
    """Main application window"""
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("MONA AI Assistant")
        self.setMinimumSize(900, 700)
        
        # Voice level simulation (will be replaced with actual voice input)
        self.voice_level = 0.0
        self.listening = False
        
        # Initialize voice recognizer
        self.voice_recognizer = None
        self._init_voice_recognizer()
        
        self.init_ui()
        
        # Simulate voice activity for demo
        self.voice_timer = QTimer()
        self.voice_timer.timeout.connect(self.simulate_voice_activity)
        # Don't start by default - will start when listening
    
    def _init_voice_recognizer(self):
        """Initialize voice recognition module"""
        try:
            from voice.speech import VoiceRecognizer
            self.voice_recognizer = VoiceRecognizer()
            print("✓ Voice recognizer initialized")
        except Exception as e:
            print(f"⚠ Voice recognizer not available: {e}")
            self.voice_recognizer = None
    
    def init_ui(self):
        """Initialize the user interface"""
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Main layout
        main_layout = QHBoxLayout()
        central_widget.setLayout(main_layout)
        
        # Left panel - Voice reactive circle
        left_panel = QVBoxLayout()
        left_panel.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        self.voice_circle = VoiceReactiveCircle()
        left_panel.addWidget(self.voice_circle)
        
        # Status label
        self.status_label = QLabel("🎤 Click 'Start Listening'")
        self.status_label.setStyleSheet("""
            QLabel {
                color: #00d9ff;
                font-size: 16px;
                font-weight: bold;
                padding: 10px;
            }
        """)
        self.status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        left_panel.addWidget(self.status_label)
        
        # Listen button
        self.listen_btn = QPushButton("🎤 Start Listening")
        self.listen_btn.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #0066cc, stop:1 #00ccff);
                color: white;
                font-size: 14px;
                font-weight: bold;
                padding: 10px 30px;
                border-radius: 25px;
                border: none;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #0088ee, stop:1 #00eeff);
            }
            QPushButton:pressed {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #0044aa, stop:1 #00aacc);
            }
        """)
        self.listen_btn.clicked.connect(self.toggle_listening)
        left_panel.addWidget(self.listen_btn, alignment=Qt.AlignmentFlag.AlignCenter)
        
        main_layout.addLayout(left_panel, stretch=2)
        
        # Right panel - Info and tasks
        right_panel = QVBoxLayout()
        right_panel.setSpacing(20)
        
        # Header
        header = QLabel("━━━━━━━━━━━━━━━━━━━\n       MONA\n━━━━━━━━━━━━━━━━━━━")
        header.setStyleSheet("""
            QLabel {
                color: #00d9ff;
                font-size: 18px;
                font-weight: bold;
                padding: 10px;
            }
        """)
        header.setAlignment(Qt.AlignmentFlag.AlignCenter)
        right_panel.addWidget(header)
        
        # System monitor
        self.system_monitor = SystemMonitor()
        right_panel.addWidget(self.system_monitor)
        
        # Task list
        self.task_list = TaskList()
        right_panel.addWidget(self.task_list)
        
        # Command history
        history_title = QLabel("💬 RECENT COMMANDS")
        history_title.setStyleSheet("""
            QLabel {
                color: #00d9ff;
                font-size: 14px;
                font-weight: bold;
                padding: 5px;
            }
        """)
        right_panel.addWidget(history_title)
        
        self.history_label = QLabel("No commands yet...")
        self.history_label.setStyleSheet("""
            QLabel {
                color: #888888;
                font-size: 11px;
                padding: 5px;
                background: rgba(0, 30, 50, 0.5);
                border-radius: 5px;
                min-height: 60px;
            }
        """)
        self.history_label.setWordWrap(True)
        right_panel.addWidget(self.history_label)
        
        # Spacer
        right_panel.addStretch()
        
        main_layout.addLayout(right_panel, stretch=1)
        
        # Apply stylesheet to main window
        self.setStyleSheet("""
            QMainWindow {
                background: qradialgradient(cx:0.5, cy:0.5, radius:0.8,
                    fx:0.5, fy:0.5,
                    stop:0 #0a1628, stop:1 #050a14);
            }
        """)
    
    def toggle_listening(self):
        """Toggle listening mode"""
        if not self.listening:
            self.listening = True
            self.status_label.setText("🎤 Listening...")
            self.listen_btn.setText("⏹ Stop Listening")
            self.voice_timer.start(100)  # Start voice simulation
            
            # Start real voice recognition if available
            if self.voice_recognizer:
                self.voice_recognizer.start_listening(self.process_command)
            
            self.speak("Hello! I'm Mona. How can I help you?")
        else:
            self.listening = False
            self.status_label.setText("🎤 Click 'Start Listening'")
            self.listen_btn.setText("🎤 Start Listening")
            self.voice_timer.stop()
            self.voice_circle.set_voice_level(0.0)
            
            # Stop real voice recognition
            if self.voice_recognizer:
                self.voice_recognizer.stop_listening()
    
    def simulate_voice_activity(self):
        """Simulate voice pressure changes (replace with actual mic input)"""
        import random
        if self.listening:
            # Simulate varying voice levels
            level = random.uniform(0.2, 0.9)
            self.voice_circle.set_voice_level(level)
            
            # Randomly detect "Hey Mona" command
            if random.random() < 0.05:  # 5% chance per tick
                self.process_command("Open Chrome")
    
    def process_command(self, command):
        """Process voice command"""
        self.history_label.setText(f"Last command: \"{command}\"")
        self.status_label.setText(f'Processing: "{command}"')
        
        # Simple command parsing
        command_lower = command.lower()
        
        if "chrome" in command_lower or "browser" in command_lower:
            self.execute_action("open_chrome")
            self.status_label.setText("✓ Chrome Opened")
            self.speak("Opening Chrome")
        elif "vs code" in command_lower or "visual studio" in command_lower:
            self.execute_action("open_vscode")
            self.status_label.setText("✓ VS Code Opened")
            self.speak("Opening VS Code")
        elif "music" in command_lower or "spotify" in command_lower:
            self.execute_action("open_spotify")
            self.status_label.setText("✓ Music Player Opened")
            self.speak("Opening Spotify")
        elif "shutdown" in command_lower:
            self.status_label.setText("⚠ Shutdown initiated")
            self.speak("Shutting down in 10 seconds")
        else:
            self.status_label.setText(f"Command received: {command}")
            self.speak(f"I heard: {command}")
        
        # Reset voice level after processing
        QTimer.singleShot(2000, lambda: self.voice_circle.set_voice_level(0.0))
    
    def execute_action(self, action):
        """Execute PC actions"""
        import os
        import platform
        
        try:
            if action == "open_chrome":
                if platform.system() == "Windows":
                    os.startfile("C:/Program Files/Google/Chrome/Application/chrome.exe")
                elif platform.system() == "Darwin":
                    os.system("open -a 'Google Chrome'")
                else:
                    os.system("google-chrome &")
            
            elif action == "open_vscode":
                if platform.system() == "Windows":
                    os.startfile("C:/Users/AppData/Local/Programs/Microsoft VS Code/Code.exe")
                elif platform.system() == "Darwin":
                    os.system("open -a 'Visual Studio Code'")
                else:
                    os.system("code &")
            
            elif action == "open_spotify":
                if platform.system() == "Windows":
                    os.startfile("C:/Users/AppData/Roaming/Spotify/Spotify.exe")
                elif platform.system() == "Darwin":
                    os.system("open -a Spotify")
                else:
                    os.system("spotify &")
        
        except Exception as e:
            print(f"Error executing action: {e}")
            self.status_label.setText(f"⚠ Error: {str(e)}")
    
    def speak(self, text):
        """Text-to-speech output with female voice - clear and slow"""
        try:
            import pyttsx3
            engine = pyttsx3.init()
            
            # Get available voices
            voices = engine.getProperty('voices')
            
            # Try to find a female English voice (common female voice names/patterns)
            female_voice = None
            
            # Priority order for voice selection
            voice_priorities = [
                # Female voice indicators
                'female', 'zira', 'samantha', 'tessa', 'google us english',
                # British English voices (often sound more natural)
                'en-gb', 'en_gb', 'great britain', 'received pronunciation',
                # American English
                'en-us', 'en_us', 'america',
                # Generic English
                'english'
            ]
            
            for priority in voice_priorities:
                for voice in voices:
                    voice_name = voice.name.lower()
                    voice_id = voice.id.lower()
                    if priority in voice_name or priority in voice_id:
                        female_voice = voice.id
                        print(f"🎤 Using voice: {voice.name}")
                        break
                if female_voice:
                    break
            
            # Fallback: use first English voice or any available voice
            if not female_voice:
                for voice in voices:
                    if 'english' in voice.name.lower():
                        female_voice = voice.id
                        break
            
            if not female_voice and len(voices) > 0:
                female_voice = voices[0].id
            
            if female_voice:
                engine.setProperty('voice', female_voice)
            
            # Set properties for clearer, slower speech (more human-like)
            engine.setProperty('rate', 140)  # Speed (lower = slower, 140 is good for clarity)
            engine.setProperty('volume', 1.0)  # Volume (0.0 to 1.0)
            engine.setProperty('pitch', 1.0)  # Pitch (0.0 to 2.0, 1.0 is default)
            
            engine.say(text)
            engine.runAndWait()
        except Exception as e:
            print(f"⚠️ TTS Error: {e}")
            # Fallback: print the text if TTS fails
            print(f"🗣️ Mona says: {text}")


if __name__ == "__main__":
    import sys
    from PyQt6.QtWidgets import QApplication
    
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
