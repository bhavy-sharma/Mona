"""
AI Brain Module for Mona AI
Handles natural language processing and command interpretation
"""

import re


class AIBrain:
    """AI Brain for processing commands and deciding actions"""
    
    def __init__(self):
        self.wake_word = "mona"
        self.commands = {
            'browser': ['chrome', 'firefox', 'edge', 'safari', 'browser'],
            'code_editor': ['vs code', 'visual studio', 'sublime', 'atom', 'pycharm'],
            'music': ['spotify', 'music', 'play music', 'itunes'],
            'productivity': ['word', 'excel', 'powerpoint', 'notepad', 'notes'],
            'communication': ['slack', 'discord', 'teams', 'zoom', 'skype'],
        }
        
        self.action_map = {
            'open': self._handle_open,
            'close': self._handle_close,
            'search': self._handle_search,
            'play': self._handle_play,
            'shutdown': self._handle_shutdown,
            'restart': self._handle_restart,
            'screenshot': self._handle_screenshot,
            'volume': self._handle_volume,
            'lock': self._handle_lock,
        }
    
    def process_command(self, text):
        """Process natural language command and return action"""
        text_lower = text.lower().strip()
        
        # Check for wake word (optional)
        if self.wake_word in text_lower:
            text_lower = text_lower.replace(self.wake_word, '').strip()
        
        # Determine intent
        intent = self._detect_intent(text_lower)
        
        if intent:
            action_type = intent['action']
            target = intent['target']
            
            # Execute appropriate handler
            if action_type in self.action_map:
                return self.action_map[action_type](target)
        
        # Default response
        return {
            'success': False,
            'action': 'unknown',
            'message': f"I didn't understand: {text}",
            'response': f"I heard '{text}' but I'm not sure what to do with it."
        }
    
    def _detect_intent(self, text):
        """Detect user intent from text"""
        
        # Open application patterns
        open_patterns = [
            r'open\s+(.+)',
            r'launch\s+(.+)',
            r'start\s+(.+)',
            r'run\s+(.+)',
        ]
        
        for pattern in open_patterns:
            match = re.search(pattern, text)
            if match:
                return {
                    'action': 'open',
                    'target': match.group(1).strip(),
                    'confidence': 0.9
                }
        
        # Close application patterns
        close_patterns = [
            r'close\s+(.+)',
            r'stop\s+(.+)',
            r'quit\s+(.+)',
            r'exit\s+(.+)',
        ]
        
        for pattern in close_patterns:
            match = re.search(pattern, text)
            if match:
                return {
                    'action': 'close',
                    'target': match.group(1).strip(),
                    'confidence': 0.8
                }
        
        # Search patterns
        search_patterns = [
            r'search\s+(.+)',
            r'find\s+(.+)',
            r'look up\s+(.+)',
            r'google\s+(.+)',
        ]
        
        for pattern in search_patterns:
            match = re.search(pattern, text)
            if match:
                return {
                    'action': 'search',
                    'target': match.group(1).strip(),
                    'confidence': 0.85
                }
        
        # Play patterns
        play_patterns = [
            r'play\s+(.+)',
            r'start playing\s+(.+)',
        ]
        
        for pattern in play_patterns:
            match = re.search(pattern, text)
            if match:
                return {
                    'action': 'play',
                    'target': match.group(1).strip(),
                    'confidence': 0.85
                }
        
        # Shutdown patterns
        shutdown_patterns = [
            r'shutdown',
            r'shut down',
            r'turn off',
            r'power off',
        ]
        
        for pattern in shutdown_patterns:
            if re.search(pattern, text):
                return {
                    'action': 'shutdown',
                    'target': None,
                    'confidence': 0.95
                }
        
        # Screenshot patterns
        screenshot_patterns = [
            r'screenshot',
            r'take screenshot',
            r'capture screen',
            r'snap',
        ]
        
        for pattern in screenshot_patterns:
            if re.search(pattern, text):
                return {
                    'action': 'screenshot',
                    'target': None,
                    'confidence': 0.9
                }
        
        # Volume patterns
        volume_patterns = [
            r'volume\s+(\d+)',
            r'set volume\s+to\s+(\d+)',
            r'turn volume\s+to\s+(\d+)',
        ]
        
        for pattern in volume_patterns:
            match = re.search(pattern, text)
            if match:
                return {
                    'action': 'volume',
                    'target': int(match.group(1)),
                    'confidence': 0.9
                }
        
        # Lock patterns
        lock_patterns = [
            r'lock',
            r'lock screen',
            r'lock computer',
        ]
        
        for pattern in lock_patterns:
            if re.search(pattern, text):
                return {
                    'action': 'lock',
                    'target': None,
                    'confidence': 0.9
                }
        
        return None
    
    def _handle_open(self, target):
        """Handle open application command"""
        app_category = self._categorize_app(target)
        
        return {
            'success': True,
            'action': 'open',
            'target': target,
            'category': app_category,
            'message': f"Opening {target}",
            'response': f"Sure, opening {target} for you."
        }
    
    def _handle_close(self, target):
        """Handle close application command"""
        return {
            'success': True,
            'action': 'close',
            'target': target,
            'message': f"Closing {target}",
            'response': f"Closing {target}."
        }
    
    def _handle_search(self, target):
        """Handle search command"""
        return {
            'success': True,
            'action': 'search',
            'target': target,
            'message': f"Searching for: {target}",
            'response': f"Let me search for '{target}'."
        }
    
    def _handle_play(self, target):
        """Handle play command"""
        return {
            'success': True,
            'action': 'play',
            'target': target,
            'message': f"Playing: {target}",
            'response': f"Playing {target}."
        }
    
    def _handle_shutdown(self, target):
        """Handle shutdown command"""
        return {
            'success': True,
            'action': 'shutdown',
            'target': None,
            'message': "Shutting down system",
            'response': "Shutting down in 10 seconds. Save your work!"
        }
    
    def _handle_restart(self, target):
        """Handle restart command"""
        return {
            'success': True,
            'action': 'restart',
            'target': None,
            'message': "Restarting system",
            'response': "Restarting in 10 seconds."
        }
    
    def _handle_screenshot(self, target):
        """Handle screenshot command"""
        return {
            'success': True,
            'action': 'screenshot',
            'target': None,
            'message': "Taking screenshot",
            'response': "Taking a screenshot now."
        }
    
    def _handle_volume(self, target):
        """Handle volume command"""
        return {
            'success': True,
            'action': 'volume',
            'target': target,
            'message': f"Setting volume to {target}%",
            'response': f"Setting volume to {target}%."
        }
    
    def _handle_lock(self, target):
        """Handle lock command"""
        return {
            'success': True,
            'action': 'lock',
            'target': None,
            'message': "Locking screen",
            'response': "Locking the screen."
        }
    
    def _categorize_app(self, app_name):
        """Categorize application into groups"""
        app_lower = app_name.lower()
        
        for category, keywords in self.commands.items():
            for keyword in keywords:
                if keyword in app_lower:
                    return category
        
        return 'general'
    
    def get_suggestions(self, context=None):
        """Get command suggestions based on context"""
        suggestions = [
            "Open Chrome",
            "Play music",
            "Take a screenshot",
            "What's my CPU usage?",
            "Search for best laptop",
            "Set volume to 50",
        ]
        
        return suggestions


# Test the AI brain
if __name__ == "__main__":
    brain = AIBrain()
    
    print("\n=== Testing Mona AI Brain ===\n")
    
    test_commands = [
        "Hey Mona, open Chrome",
        "Launch VS Code",
        "Play some music",
        "Search for gaming laptops under 50000",
        "Take a screenshot",
        "Set volume to 75",
        "Shutdown the computer",
        "Lock screen",
    ]
    
    for cmd in test_commands:
        print(f"\nCommand: {cmd}")
        result = brain.process_command(cmd)
        print(f"Action: {result['action']}")
        print(f"Response: {result['response']}")
    
    print("\n=== Test Complete ===\n")
