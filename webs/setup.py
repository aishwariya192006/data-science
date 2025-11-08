#!/usr/bin/env python3
"""
Setup script for Website Link Structure Analyzer
"""

import subprocess
import sys
import os

def install_requirements():
    """Install required packages"""
    print("📦 Installing required packages...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ All packages installed successfully!")
        return True
    except subprocess.CalledProcessError:
        print("❌ Failed to install packages. Please install manually:")
        print("pip install -r requirements.txt")
        return False

def main():
    print("🕸️ Website Link Structure Analyzer Setup")
    print("=" * 50)
    
    # Check if requirements.txt exists
    if not os.path.exists("requirements.txt"):
        print("❌ requirements.txt not found!")
        return
    
    # Install packages
    if install_requirements():
        print("\n🚀 Setup complete! You can now run:")
        print("   streamlit run streamlit_app.py")
        print("   OR")
        print("   python run_analysis.py")

if __name__ == "__main__":
    main()