"""
Voice Recognition Module for Mona AI
Handles speech-to-text conversion and voice command detection

Note: Requires PyAudio for microphone access. Install with:
- Windows: pip install pyaudio
- macOS: brew install portaudio && pip install pyaudio
- Linux: sudo apt-get install python3-pyaudio || pip install pyaudio
"""

import speech_recognition as sr
import threading


class VoiceRecognizer:
    """Handles voice recognition and audio processing"""
    
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.microphone = None
        self.is_listening = False
        self.callback = None
        
        # Try to initialize microphone
        self._calibrate()
    
    def _calibrate(self):
        """Calibrate microphone for ambient noise"""
        try:
            self.microphone = sr.Microphone()
            with self.microphone as source:
                print("🎤 Calibrating for ambient noise...")
                self.recognizer.adjust_for_ambient_noise(source, duration=1)
                print("✅ Calibration complete!")
        except Exception as e:
            print(f"⚠️ Microphone not available: {e}")
            print("   Voice commands will use simulated input for demo.")
            self.microphone = None
    
    def start_listening(self, callback=None):
        """Start listening for voice commands"""
        if not self.microphone:
            print("⚠️ Microphone not available - using simulation mode")
            return False
        
        self.callback = callback
        self.is_listening = True
        
        # Start listening in a separate thread
        thread = threading.Thread(target=self._listen_loop, daemon=True)
        thread.start()
        
        return True
    
    def stop_listening(self):
        """Stop listening"""
        self.is_listening = False
    
    def _listen_loop(self):
        """Continuous listening loop"""
        while self.is_listening:
            try:
                with self.microphone as source:
                    print("🎤 Listening...")
                    audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=10)
                    
                    try:
                        # Use Google Speech Recognition
                        text = self.recognizer.recognize_google(audio)
                        print(f"🗣️ Recognized: {text}")
                        
                        if self.callback:
                            self.callback(text)
                    
                    except sr.UnknownValueError:
                        print("❓ Could not understand audio")
                    except sr.RequestError as e:
                        print(f"❌ Speech recognition service error: {e}")
            
            except sr.WaitTimeoutError:
                pass  # No speech detected, continue listening
            except Exception as e:
                print(f"❌ Listening error: {e}")
                break
    
    def get_audio_level(self):
        """Get current audio level (for visualization)"""
        # This would need to be implemented with continuous audio monitoring
        # For now, return a placeholder
        return 0.0


# Test the voice recognizer
if __name__ == "__main__":
    def test_callback(text):
        print(f"📋 Command received: {text}")
    
    recognizer = VoiceRecognizer()
    print("\n=== Mona Voice Recognition Test ===\n")
    
    if recognizer.microphone:
        print("Starting voice recognition test...")
        print("Speak commands for 30 seconds...\n")
        recognizer.start_listening(test_callback)
        
        # Keep running for 30 seconds
        import time
        time.sleep(30)
        recognizer.stop_listening()
    else:
        print("Microphone not available. Testing in simulation mode.")
        print("The UI will simulate voice commands for demonstration.")
    
    print("\n=== Test Complete ===")
