"""
Mona - Voice Reactive Desktop Assistant
Main entry point
"""

import sys
import os


def main():
    from PyQt6.QtWidgets import QApplication
    from ui.dashboard import MainWindow
    
    # Set Qt environment variables before creating QApplication
    if 'DISPLAY' not in os.environ:
        # Headless mode - use offscreen platform
        os.environ['QT_QPA_PLATFORM'] = 'offscreen'
    
    app = QApplication(sys.argv)
    
    # Set application metadata
    app.setApplicationName("Mona AI Assistant")
    app.setOrganizationName("Mona Project")
    
    # Create and show the main window
    window = MainWindow()
    window.show()
    
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
