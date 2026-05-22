"""
Mona Dashboard - Modern AI Assistant with Video Avatar
Features:
- Video avatar with Indian female representation
- Real-time system monitoring
- Voice-reactive animations
- Modern glassmorphism UI design
- Extended command support
"""

from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
    QLabel, QPushButton, QFrame, QGraphicsDropShadowEffect,
    QGraphicsBlurEffect, QStackedWidget, QScrollArea
)
from PyQt6.QtCore import (
    Qt, QTimer, QPropertyAnimation, QEasingCurve, 
    pyqtProperty, QPointF, QRectF, QSize
)
from PyQt6.QtGui import (
    QPainter, QColor, QRadialGradient, QPen, QFont, 
    QBrush, QPainterPath, QLinearGradient, QIcon, QPixmap
)
from PyQt6.QtMultimedia import QMediaPlayer, QAudioOutput
from PyQt6.QtMultimediaWidgets import QVideoWidget
import psutil
from datetime import datetime
import os


class VideoAvatar(QWidget):
    """Modern video avatar widget with Indian female representation"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self._voice_pressure = 0.0
        self._is_speaking = False
        self._pulse_phase = 0
        
        # Set minimum size
        self.setMinimumSize(400, 500)
        
        # Animation timer
        self.animation_timer = QTimer()
        self.animation_timer.timeout.connect(self.update_animation)
        self.animation_timer.start(50)  # 20 FPS
        
        # Create video player for avatar
        self.media_player = QMediaPlayer()
        self.audio_output = QAudioOutput()
        self.media_player.setAudioOutput(self.audio_output)
        
        # Try to load avatar video
        self.video_loaded = False
        self.load_avatar_video()
        
    def load_avatar_video(self):
        """Load the Indian female avatar video"""
        # Look for video file in assets folder
        video_paths = [
            os.path.join(os.path.dirname(__file__), "../assets/avatar.mp4"),
            os.path.join(os.path.dirname(__file__), "../assets/indian_female_avatar.mp4"),
            "/workspace/assets/avatar.mp4",
            "/workspace/assets/indian_female_avatar.mp4",
        ]
        
        for path in video_paths:
            if os.path.exists(path):
                self.media_player.setSource(QUrl.fromLocalFile(path))
                self.media_player.setLoopCount(-1)  # Loop indefinitely
                self.video_loaded = True
                print(f"✓ Loaded avatar video: {path}")
                return
        
        print("⚠ No avatar video found - using animated placeholder")
        self.video_loaded = False
    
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
    
    def set_speaking(self, speaking):
        """Set speaking state"""
        self._is_speaking = speaking
        if speaking and self.video_loaded:
            self.media_player.play()
        elif not speaking and self.video_loaded:
            self.media_player.pause()
    
    def update_animation(self):
        """Update animation state"""
        self._pulse_phase += 0.1
        self.update()
    
    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        
        # Create modern glassmorphism background
        bg_gradient = QLinearGradient(0, 0, 0, self.height())
        bg_gradient.setColorAt(0, QColor(20, 30, 50, 180))
        bg_gradient.setColorAt(0.5, QColor(10, 20, 40, 200))
        bg_gradient.setColorAt(1, QColor(5, 15, 30, 180))
        
        # Draw rounded rectangle background
        painter_path = QPainterPath()
        painter_path.addRoundedRect(10, 10, self.width()-20, self.height()-20, 30, 30)
        painter.fillPath(painter_path, QBrush(bg_gradient))
        
        # Draw glowing border
        border_color = QColor(0, 200, 255, int(100 + 100 * self._voice_pressure))
        painter.setPen(QPen(border_color, 3))
        painter.setBrush(Qt.BrushStyle.NoBrush)
        painter.drawPath(painter_path)
        
        if self.video_loaded:
            # Video will be rendered by QVideoWidget overlay
            pass
        else:
            # Draw animated avatar placeholder
            center = QPointF(self.width() / 2, self.height() / 2 - 30)
            base_radius = 120
            current_radius = base_radius + (self._voice_pressure * 40)
            
            # Create gradient for avatar
            gradient = QRadialGradient(center, current_radius)
            
            # Color scheme based on voice pressure
            if self._voice_pressure > 0.7:
                gradient.setColorAt(0, QColor(255, 180, 150, 255))  # Warm skin tone
                gradient.setColorAt(0.6, QColor(200, 140, 100, 200))
                gradient.setColorAt(1, QColor(150, 100, 60, 0))
            elif self._voice_pressure > 0.3:
                gradient.setColorAt(0, QColor(255, 200, 180, 255))
                gradient.setColorAt(0.6, QColor(220, 160, 130, 200))
                gradient.setColorAt(1, QColor(180, 120, 90, 0))
            else:
                gradient.setColorAt(0, QColor(255, 220, 200, 200))
                gradient.setColorAt(0.6, QColor(230, 180, 150, 150))
                gradient.setColorAt(1, QColor(200, 140, 110, 0))
            
            # Draw main avatar circle
            painter.setBrush(QBrush(gradient))
            painter.setPen(QPen(QColor(255, 200, 180, 150), 2))
            painter.drawEllipse(center, current_radius, current_radius)
            
            # Draw outer glow rings
            if self._voice_pressure > 0.1:
                for i in range(1, 4):
                    ring_radius = current_radius + (i * 25 * self._voice_pressure)
                    alpha = int(80 * (1 - i/4) * self._voice_pressure)
                    painter.setPen(QPen(QColor(0, 200, 255, alpha), 2))
                    painter.setBrush(Qt.BrushStyle.NoBrush)
                    painter.drawEllipse(center, ring_radius, ring_radius)
            
            # Draw stylized face features
            self.draw_face_features(painter, center, current_radius)
        
        # Draw name label
        painter.setPen(QColor(255, 255, 255, 255))
        font = QFont("Segoe UI", 18, QFont.Weight.Bold)
        painter.setFont(font)
        painter.drawText(
            QRectF(0, self.height() - 60, self.width(), 40),
            Qt.AlignmentFlag.AlignCenter,
            "MONA AI"
        )
        
        # Draw status indicator
        status_text = "🎤 Listening" if self._voice_pressure > 0.1 else "⏸ Idle"
        status_color = QColor(0, 255, 136) if self._voice_pressure > 0.1 else QColor(255, 255, 255, 150)
        painter.setPen(status_color)
        font = QFont("Segoe UI", 12)
        painter.setFont(font)
        painter.drawText(
            QRectF(0, self.height() - 30, self.width(), 20),
            Qt.AlignmentFlag.AlignCenter,
            status_text
        )
    
    def draw_face_features(self, painter, center, radius):
        """Draw stylized face features for the avatar"""
        painter.setPen(QColor(100, 60, 40, 200))
        painter.setBrush(QBrush(QColor(100, 60, 40, 200)))
        
        # Eyes
        eye_y = center.y() - radius * 0.1
        eye_offset = radius * 0.25
        eye_size = radius * 0.08
        
        # Left eye
        left_eye = QPointF(center.x() - eye_offset, eye_y)
        painter.drawEllipse(left_eye, eye_size, eye_size * 0.6)
        
        # Right eye
        right_eye = QPointF(center.x() + eye_offset, eye_y)
        painter.drawEllipse(right_eye, eye_size, eye_size * 0.6)
        
        # Smile (animated based on voice)
        mouth_y = center.y() + radius * 0.3
        mouth_width = radius * 0.25 + (self._voice_pressure * radius * 0.1)
        mouth_height = radius * 0.1 + (self._voice_pressure * radius * 0.05)
        
        mouth_rect = QRectF(
            center.x() - mouth_width,
            mouth_y,
            mouth_width * 2,
            mouth_height
        )
        painter.drawArc(mouth_rect, 0, -180 * 16)  # Smile arc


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
        """Initialize the user interface - Modern Glassmorphism Design"""
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Main layout with spacing
        main_layout = QHBoxLayout()
        main_layout.setSpacing(20)
        main_layout.setContentsMargins(20, 20, 20, 20)
        central_widget.setLayout(main_layout)
        
        # Left panel - Video Avatar
        left_panel = QVBoxLayout()
        left_panel.setAlignment(Qt.AlignmentFlag.AlignCenter)
        left_panel.setSpacing(15)
        
        self.voice_circle = VideoAvatar()
        left_panel.addWidget(self.voice_circle)
        
        # Status label with modern styling
        self.status_label = QLabel("🎤 Click 'Start Listening'")
        self.status_label.setStyleSheet("""
            QLabel {
                color: #00ffff;
                font-size: 18px;
                font-weight: bold;
                padding: 15px;
                background: rgba(0, 50, 80, 0.4);
                border-radius: 15px;
                border: 1px solid rgba(0, 200, 255, 0.3);
            }
        """)
        self.status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        left_panel.addWidget(self.status_label)
        
        # Listen button with modern gradient
        self.listen_btn = QPushButton("🎤 Start Listening")
        self.listen_btn.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #0066cc, stop:0.5 #00ccff, stop:1 #0099ff);
                color: white;
                font-size: 16px;
                font-weight: bold;
                padding: 15px 40px;
                border-radius: 30px;
                border: 2px solid rgba(0, 200, 255, 0.5);
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #0088ee, stop:0.5 #00eeff, stop:1 #00bbff);
                border: 2px solid rgba(0, 255, 255, 0.8);
            }
            QPushButton:pressed {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #0044aa, stop:0.5 #00aacc, stop:1 #0088cc);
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
    
    def process_command(self, command):
        """Process voice command with extended command support"""
        self.history_label.setText(f"Last command: \"{command}\"")
        self.status_label.setText(f'Processing: "{command}"')
        
        # Simple command parsing
        command_lower = command.lower()
        
        # Application commands - Linux focused
        if "chrome" in command_lower or "browser" in command_lower or "google" in command_lower:
            self.execute_action("open_chrome")
            self.status_label.setText("✓ Chrome Opened")
            self.speak("Opening Google Chrome")
        elif "vs code" in command_lower or "visual studio" in command_lower or "code editor" in command_lower or "code" in command_lower:
            self.execute_action("open_vscode")
            self.status_label.setText("✓ VS Code Opened")
            self.speak("Opening Visual Studio Code")
        elif "music" in command_lower or "spotify" in command_lower or "play music" in command_lower:
            self.execute_action("open_spotify")
            self.status_label.setText("✓ Music Player Opened")
            self.speak("Opening Spotify")
        elif "firefox" in command_lower:
            self.execute_action("open_firefox")
            self.status_label.setText("✓ Firefox Opened")
            self.speak("Opening Firefox")
        elif "brave" in command_lower:
            self.execute_action("open_brave")
            self.status_label.setText("✓ Brave Browser Opened")
            self.speak("Opening Brave Browser")
        elif "notepad" in command_lower or "text editor" in command_lower or "editor" in command_lower:
            self.execute_action("open_text_editor")
            self.status_label.setText("✓ Text Editor Opened")
            self.speak("Opening Text Editor")
        elif "calculator" in command_lower or "calc" in command_lower:
            self.execute_action("open_calculator")
            self.status_label.setText("✓ Calculator Opened")
            self.speak("Opening Calculator")
        elif "file" in command_lower and ("explorer" in command_lower or "manager" in command_lower) or "files" in command_lower:
            self.execute_action("open_file_manager")
            self.status_label.setText("✓ File Manager Opened")
            self.speak("Opening File Manager")
        elif "terminal" in command_lower or "command" in command_lower:
            self.execute_action("open_terminal")
            self.status_label.setText("✓ Terminal Opened")
            self.speak("Opening Terminal")
        
        # System commands
        elif "shutdown" in command_lower or "shut down" in command_lower:
            self.status_label.setText("⚠ Shutdown initiated")
            self.speak("Shutting down in 10 seconds. Please save your work.")
        elif "restart" in command_lower or "reboot" in command_lower:
            self.status_label.setText("🔄 Restart initiated")
            self.speak("Restarting in 10 seconds. Please save your work.")
        elif "lock" in command_lower and "screen" in command_lower:
            self.execute_action("lock_screen")
            self.status_label.setText("🔒 Screen Locked")
            self.speak("Locking screen")
        elif "screenshot" in command_lower or "capture screen" in command_lower:
            self.execute_action("take_screenshot")
            self.status_label.setText("📸 Screenshot Taken")
            self.speak("Taking screenshot")
        elif "volume" in command_lower:
            if "up" in command_lower or "increase" in command_lower:
                self.execute_action("volume_up")
                self.speak("Increasing volume")
            elif "down" in command_lower or "decrease" in command_lower:
                self.execute_action("volume_down")
                self.speak("Decreasing volume")
            elif "mute" in command_lower:
                self.execute_action("mute_volume")
                self.speak("Muting volume")
        
        # Task management commands
        elif "set alarm" in command_lower or "alarm" in command_lower:
            self.execute_action("set_alarm")
            self.status_label.setText("⏰ Alarm feature coming soon")
            self.speak("Alarm feature is coming soon. For now, please use your phone's alarm.")
        elif "remind" in command_lower or "reminder" in command_lower:
            self.execute_action("set_reminder")
            self.status_label.setText("📝 Reminder set")
            self.speak("I've noted your reminder. Check the task list for details.")
        elif "add task" in command_lower or "new task" in command_lower:
            # Extract task from command
            task_text = command.replace("add task", "").replace("new task", "").strip()
            if task_text:
                self.task_list.add_task(task_text)
                self.status_label.setText(f"✓ Task added: {task_text}")
                self.speak(f"Added task: {task_text}")
        
        # Information commands
        elif "time" in command_lower:
            from datetime import datetime
            current_time = datetime.now().strftime("%I:%M %p")
            self.status_label.setText(f"🕐 Time: {current_time}")
            self.speak(f"The current time is {current_time}")
        elif "date" in command_lower:
            from datetime import datetime
            current_date = datetime.now().strftime("%A, %B %d, %Y")
            self.status_label.setText(f"📅 Date: {current_date}")
            self.speak(f"Today is {current_date}")
        elif "weather" in command_lower:
            self.status_label.setText("🌤️ Weather information")
            self.speak("I can check weather information. Please specify your location.")
        
        # Greeting responses
        elif "hello" in command_lower or "hi" in command_lower or "hey" in command_lower:
            self.status_label.setText("👋 Hello!")
            self.speak("Hello! How can I help you today?")
        elif "how are you" in command_lower:
            self.status_label.setText("😊 I'm doing great!")
            self.speak("I'm doing great! Thank you for asking. How can I assist you?")
        elif "thank you" in command_lower or "thanks" in command_lower:
            self.status_label.setText("🙏 You're welcome!")
            self.speak("You're welcome! Is there anything else I can help you with?")
        elif "what is your name" in command_lower or "who are you" in command_lower:
            self.status_label.setText("🤖 I am MONA AI")
            self.speak("I am MONA, your intelligent voice assistant. Nice to meet you!")
        
        # Default response
        else:
            self.status_label.setText(f"Command received: {command}")
            self.speak(f"I heard: {command}. How can I help you with that?")
        
        # Reset voice level after processing
        QTimer.singleShot(2000, lambda: self.voice_circle.set_voice_level(0.0))
    
    def execute_action(self, action):
        """Execute PC actions with extended command support"""
        import os
        import platform
        from automation.pc_tasks import PCAutomation
        
        try:
            automation = PCAutomation()
            
            if action == "open_chrome":
                automation.open_app("chrome")
            
            elif action == "open_vscode":
                automation.open_app("vs code")
            
            elif action == "open_spotify":
                automation.open_app("spotify")
            
            elif action == "open_firefox":
                automation.open_app("firefox")
            
            elif action == "open_brave":
                automation.open_app("brave")
            
            elif action == "open_text_editor":
                automation.open_app("text editor")
            
            elif action == "open_calculator":
                automation.open_app("calculator")
            
            elif action == "open_file_manager":
                automation.open_app("file manager")
            
            elif action == "open_terminal":
                automation.open_app("terminal")
            
            elif action == "lock_screen":
                automation.lock_screen()
            
            elif action == "take_screenshot":
                automation.take_screenshot()
            
            elif action == "volume_up":
                # Get current volume and increase by 10
                automation.set_volume(70)  # Simplified - set to 70%
            
            elif action == "volume_down":
                automation.set_volume(30)  # Simplified - set to 30%
            
            elif action == "mute_volume":
                automation.set_volume(0)
            
            elif action == "shutdown":
                automation.shutdown(delay=10)
            
            elif action == "restart":
                automation.restart(delay=10)
            
            elif action == "set_alarm":
                # Placeholder for alarm feature
                print("⏰ Alarm feature - coming soon")
            
            elif action == "set_reminder":
                # Placeholder for reminder feature
                print("📝 Reminder feature - noted")
        
        except Exception as e:
            print(f"Error executing action: {e}")
            self.status_label.setText(f"⚠ Error: {str(e)}")
    
    def speak(self, text):
        """Text-to-speech output with Indian female voice - slower and clearer"""
        try:
            import pyttsx3
            engine = pyttsx3.init()
            
            # Get available voices
            voices = engine.getProperty('voices')
            
            # Try to find an Indian English female voice first, then other female voices
            selected_voice = None
            
            # Priority order for voice selection - prioritize Hindi/Indian English with better matching
            voice_priorities = [
                # Hindi (Indian) voices (first priority)
                ('hindi', ''), ('inc/hi', ''), ('hi-in', ''),
                # Indian English variants
                ('en-in', ''), ('india', ''), ('mumbai', ''),
                # Female voice indicators with any English
                ('female', 'en'), ('zira', ''), ('samantha', ''), ('tessa', ''),
                # British English voices (often sound more natural and feminine)
                ('received pronunciation', ''), ('en-gb-x-rp', ''), ('great britain', ''),
                # Other British English
                ('en-gb', ''), ('gmw/en-gb', ''),
                # American English
                ('en-us', ''), ('gmw/en-us', ''), ('america', ''),
                # Generic English
                ('english', '')
            ]
            
            for priority1, priority2 in voice_priorities:
                for voice in voices:
                    voice_name = voice.name.lower()
                    voice_id = voice.id.lower()
                    if priority1 in voice_name or priority1 in voice_id:
                        if not priority2 or priority2 in voice_name or priority2 in voice_id:
                            selected_voice = voice.id
                            print(f"🎤 Using voice: {voice.name} ({voice.id})")
                            break
                if selected_voice:
                    break
            
            # Fallback: use first English voice or any available voice
            if not selected_voice:
                for voice in voices:
                    if 'english' in voice.name.lower():
                        selected_voice = voice.id
                        break
            
            if not selected_voice and len(voices) > 0:
                selected_voice = voices[0].id
            
            if selected_voice:
                engine.setProperty('voice', selected_voice)
            
            # Set properties for slower, clearer speech (more human-like and easier to understand)
            engine.setProperty('rate', 100)  # Speed - SLOWER (was 140, now 100 for better clarity with Hindi)
            engine.setProperty('volume', 0.95)  # Volume (0.0 to 1.0)
            engine.setProperty('pitch', 1.2)  # Pitch (0.0 to 2.0, higher for more feminine tone)
            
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
