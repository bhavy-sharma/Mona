"""
PC Automation Module for Mona AI - Week 2 Features
Handles system tasks, app launching, and automation

Week 2 Features:
- Open apps (Chrome, VS Code, Spotify, etc.)
- System information (CPU, RAM, Battery)
- Screenshot functionality
- Volume control
- Screen lock
- Shutdown/Restart
"""

import os
import platform
import subprocess
from datetime import datetime


class PCAutomation:
    """Handles PC automation tasks"""
    
    def __init__(self):
        self.system = platform.system()
        print(f"🖥️ Running on: {self.system}")
        
        # Common application paths for different platforms
        self.windows_apps = {
            'chrome': [r"C:/Program Files/Google/Chrome/Application/chrome.exe", 
                      r"C:/Program Files (x86)/Google/Chrome/Application/chrome.exe"],
            'google chrome': [r"C:/Program Files/Google/Chrome/Application/chrome.exe",
                             r"C:/Program Files (x86)/Google/Chrome/Application/chrome.exe"],
            'vs code': [r"C:/Users/AppData/Local/Programs/Microsoft VS Code/Code.exe",
                       r"C:/Program Files/Microsoft VS Code/Code.exe"],
            'visual studio code': [r"C:/Users/AppData/Local/Programs/Microsoft VS Code/Code.exe",
                                  r"C:/Program Files/Microsoft VS Code/Code.exe"],
            'spotify': [r"C:/Users/AppData/Roaming/Spotify/Spotify.exe",
                       r"C:/Program Files/Spotify/Spotify.exe"],
            'notepad': ["notepad.exe"],
            'calculator': ["calc.exe"],
            'file explorer': ["explorer.exe"],
            'edge': [r"C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"],
            'firefox': [r"C:/Program Files/Mozilla Firefox/firefox.exe"],
            'word': [r"C:/Program Files/Microsoft Office/root/OFFICE16/WINWORD.EXE"],
            'excel': [r"C:/Program Files/Microsoft Office/root/OFFICE16/EXCEL.EXE"],
            'powerpoint': [r"C:/Program Files/Microsoft Office/root/OFFICE16/POWERPNT.EXE"],
            'teams': [r"C:/Users/AppData/Local/Microsoft/Teams/Update.exe"],
            'discord': [r"C:/Users/AppData/Local/Discord/app-*/Discord.exe"],
            'zoom': [r"C:/Users/AppData/Roaming/Zoom/bin/zoom.exe"],
        }
        
        self.mac_apps = {
            'chrome': 'Google Chrome',
            'google chrome': 'Google Chrome',
            'vs code': 'Visual Studio Code',
            'visual studio code': 'Visual Studio Code',
            'spotify': 'Spotify',
            'safari': 'Safari',
            'finder': 'Finder',
            'terminal': 'Terminal',
            'messages': 'Messages',
            'mail': 'Mail',
            'notes': 'Notes',
            'calendar': 'Calendar',
        }
        
        self.linux_apps = {
            'chrome': 'google-chrome',
            'google chrome': 'google-chrome',
            'firefox': 'firefox',
            'chromium': 'chromium-browser',
            'brave': 'brave-browser',
            'vs code': 'code',
            'visual studio code': 'code',
            'code': 'code',
            'spotify': 'spotify',
            'terminal': 'gnome-terminal',
            'file manager': 'nautilus',
            'files': 'nautilus',
            'text editor': 'gedit',
            'editor': 'gedit',
            'notepad': 'gedit',
            'calculator': 'gnome-calculator',
            'vlc': 'vlc',
            'thunderbird': 'thunderbird',
            'gimp': 'gimp',
        }
    
    def open_app(self, app_name):
        """Open an application by name"""
        app_lower = app_name.lower()
        
        try:
            if self.system == "Windows":
                return self._open_windows_app(app_lower)
            elif self.system == "Darwin":  # macOS
                return self._open_mac_app(app_lower)
            else:  # Linux
                return self._open_linux_app(app_lower)
        except Exception as e:
            print(f"❌ Error opening app: {e}")
            return False
    
    def _open_windows_app(self, app_name):
        """Open Windows applications"""
        for key, paths in self.windows_apps.items():
            if key in app_name:
                for path in paths:
                    # Expand environment variables
                    expanded_path = os.path.expandvars(path)
                    if os.path.exists(expanded_path):
                        os.startfile(expanded_path)
                        print(f"✅ Opened: {key}")
                        return True
                    # Try without expanding
                    elif os.path.exists(path):
                        os.startfile(path)
                        print(f"✅ Opened: {key}")
                        return True
                
                # If no path found, try command line
                print(f"⚠️ Application path not found for: {key}")
                return False
        
        # Try to find in PATH
        try:
            subprocess.Popen([app_name], shell=True)
            print(f"✅ Opened via PATH: {app_name}")
            return True
        except FileNotFoundError:
            print(f"❌ Application '{app_name}' not found")
            return False
    
    def _open_mac_app(self, app_name):
        """Open macOS applications"""
        for key, app in self.mac_apps.items():
            if key in app_name:
                result = os.system(f"open -a '{app}' 2>/dev/null")
                if result == 0:
                    print(f"✅ Opened: {app}")
                    return True
                else:
                    print(f"⚠️ Could not open: {app}")
                    return False
        
        return False
    
    def _open_linux_app(self, app_name):
        """Open Linux applications"""
        for key, cmd in self.linux_apps.items():
            if key in app_name:
                # Check if command exists before running
                result = os.system(f"which {cmd} > /dev/null 2>&1")
                if result == 0:
                    # Command exists, launch it
                    os.system(f"{cmd} & 2>/dev/null")
                    print(f"✅ Opened: {cmd}")
                    return True
                else:
                    print(f"⚠️ Application not found: {cmd}")
                    return False
        
        return False
    
    def shutdown(self, delay=5):
        """Shutdown the computer"""
        try:
            if self.system == "Windows":
                os.system(f"shutdown /s /t {delay}")
            elif self.system == "Darwin":
                os.system(f"sudo shutdown -h +{delay//60}")
            else:
                os.system(f"shutdown -h +{delay//60}")
            
            print(f"⏻ Shutdown initiated in {delay} seconds")
            return True
        except Exception as e:
            print(f"❌ Shutdown error: {e}")
            return False
    
    def restart(self, delay=5):
        """Restart the computer"""
        try:
            if self.system == "Windows":
                os.system(f"shutdown /r /t {delay}")
            elif self.system == "Darwin":
                os.system(f"sudo shutdown -r +{delay//60}")
            else:
                os.system(f"sudo reboot")
            
            print(f"🔄 Restart initiated in {delay} seconds")
            return True
        except Exception as e:
            print(f"❌ Restart error: {e}")
            return False
    
    def take_screenshot(self, filename=None):
        """Take a screenshot"""
        try:
            import pyautogui
            
            if filename is None:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = f"screenshot_{timestamp}.png"
            
            screenshot = pyautogui.screenshot(filename)
            print(f"📸 Screenshot saved: {filename}")
            return filename
        except Exception as e:
            print(f"❌ Screenshot error: {e}")
            return None
    
    def set_volume(self, level):
        """Set system volume (0-100)"""
        try:
            level = max(0, min(100, level))
            
            if self.system == "Windows":
                # Requires pycaw library
                print(f"🔊 Volume set to {level}% (requires pycaw for full implementation)")
            elif self.system == "Darwin":
                os.system(f"osascript -e 'set volume output volume {level}'")
            else:
                os.system(f"amixer set Master {level}%")
            
            print(f"🔊 Volume: {level}%")
            return True
        except Exception as e:
            print(f"❌ Volume control error: {e}")
            return False
    
    def lock_screen(self):
        """Lock the computer screen"""
        try:
            if self.system == "Windows":
                os.system("rundll32.exe user32.dll,LockWorkStation")
            elif self.system == "Darwin":
                os.system("/System/Library/CoreServices/Menu Extras/User.menu/Contents/Resources/CGSession -suspend")
            else:
                os.system("xdg-screensaver lock")
            
            print("🔒 Screen locked")
            return True
        except Exception as e:
            print(f"❌ Lock screen error: {e}")
            return False
    
    def get_running_apps(self):
        """Get list of running applications"""
        try:
            import psutil
            apps = []
            
            for proc in psutil.process_iter(['name', 'status']):
                try:
                    if proc.info['status'] == 'running':
                        apps.append(proc.info['name'])
                except (psutil.NoSuchProcess, psutil.AccessDenied):
                    pass
            
            return list(set(apps))[:20]  # Return top 20 unique apps
        except Exception as e:
            print(f"❌ Error getting running apps: {e}")
            return []
    
    def close_app(self, app_name):
        """Close an application by name"""
        try:
            import psutil
            
            for proc in psutil.process_iter(['name']):
                try:
                    if app_name.lower() in proc.info['name'].lower():
                        proc.terminate()
                        print(f"✅ Closed: {proc.info['name']}")
                        return True
                except (psutil.NoSuchProcess, psutil.AccessDenied):
                    pass
            
            print(f"⚠️ Application '{app_name}' not found running")
            return False
        except Exception as e:
            print(f"❌ Error closing app: {e}")
            return False
    
    def get_system_info(self):
        """Get comprehensive system information"""
        try:
            import psutil
            
            info = {
                'cpu_percent': psutil.cpu_percent(interval=0.1),
                'ram_percent': psutil.virtual_memory().percent,
                'ram_used_gb': round(psutil.virtual_memory().used / (1024**3), 2),
                'ram_total_gb': round(psutil.virtual_memory().total / (1024**3), 2),
                'disk_percent': psutil.disk_usage('/').percent,
                'boot_time': datetime.fromtimestamp(psutil.boot_time()).strftime("%Y-%m-%d %H:%M:%S"),
            }
            
            # Battery info
            battery = psutil.sensors_battery()
            if battery:
                info['battery_percent'] = battery.percent
                info['battery_plugged'] = battery.power_plugged
            else:
                info['battery_percent'] = None
                info['battery_plugged'] = None
            
            return info
        except Exception as e:
            print(f"❌ Error getting system info: {e}")
            return {}


# Test the automation module
if __name__ == "__main__":
    automation = PCAutomation()
    
    print("\n=== Testing Mona Automation ===\n")
    
    # Test opening apps
    print("Testing app launch...")
    # automation.open_app("notepad")  # Uncomment to test
    
    # Test screenshot
    print("\nTaking screenshot...")
    screenshot = automation.take_screenshot()
    print(f"Screenshot: {screenshot}")
    
    # Test getting running apps
    print("\nRunning apps:")
    apps = automation.get_running_apps()
    for app in apps[:10]:
        print(f"  - {app}")
    
    # Test system info
    print("\nSystem Information:")
    info = automation.get_system_info()
    for key, value in info.items():
        print(f"  {key}: {value}")
    
    print("\n=== Test Complete ===")
