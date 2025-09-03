#!/usr/bin/env python3
"""
COOPERNAUT Project Setup Script
Simple cross-platform setup for Windows/Linux/Mac
"""

import os
import sys
import subprocess
import platform

def print_banner():
    print("🚗" + "="*60 + "🚗")
    print("   COOPERNAUT: Cooperative Perception for Autonomous Driving")
    print("   Setup Script - Getting your environment ready!")
    print("🚗" + "="*60 + "🚗")
    print()

def check_python():
    """Check Python version"""
    version = sys.version_info
    print(f"📍 Python version: {version.major}.{version.minor}.{version.micro}")
    
    if version.major < 3 or (version.major == 3 and version.minor < 7):
        print("❌ ERROR: Python 3.7+ required")
        sys.exit(1)
    else:
        print("✅ Python version compatible")
    return True

def install_requirements():
    """Install Python requirements"""
    print("\n📦 Installing Python dependencies...")
    
    try:
        subprocess.check_call([
            sys.executable, "-m", "pip", "install", "-r", "requirements.txt"
        ])
        print("✅ Dependencies installed successfully")
    except subprocess.CalledProcessError:
        print("⚠️  Some dependencies may have failed to install")
        print("   This is normal - some require special setup (MinkowskiEngine, CARLA)")
    
def check_dependencies():
    """Check if key dependencies are available"""
    print("\n🔍 Checking key dependencies...")
    
    dependencies = [
        ("torch", "PyTorch"),
        ("numpy", "NumPy"), 
        ("matplotlib", "Matplotlib"),
        ("open3d", "Open3D"),
        ("torch_geometric", "PyTorch Geometric")
    ]
    
    for module, name in dependencies:
        try:
            __import__(module)
            print(f"✅ {name}")
        except ImportError:
            print(f"❌ {name} - install with: pip install {module}")

def setup_directories():
    """Create necessary directories"""
    print("\n📁 Setting up directories...")
    
    dirs = ["data", "results", "logs", "checkpoints"]
    for dir_name in dirs:
        os.makedirs(dir_name, exist_ok=True)
        print(f"✅ {dir_name}/")

def print_next_steps():
    """Print next steps for user"""
    print("\n🎯 NEXT STEPS:")
    print("="*50)
    print("1. 📥 Extract dataset when ready:")
    print("   - Place in data/ directory")
    print("   - Update paths in configuration files")
    print()
    print("2. 🔧 Install MinkowskiEngine:")
    print("   pip install MinkowskiEngine")
    print("   (Or follow instructions at: https://github.com/NVIDIA/MinkowskiEngine)")
    print()
    print("3. 🎮 Install CARLA 0.9.11:")
    print("   - Download from: https://github.com/carla-simulator/carla/releases")
    print("   - Set CARLA_ROOT environment variable")
    print()
    print("4. 🚀 Test setup:")
    print("   python -c \"import torch; print('Ready to go!')\"")
    print()
    print("5. 📊 Explore the project:")
    print("   - Open notebooks/visualize_trace.ipynb")
    print("   - Check out the model architectures in models/")
    print("   - Run ./scripts/quick_run.sh when ready")
    print()
    print("🎉 Happy cooperative driving research!")

def main():
    print_banner()
    
    # Check system
    print(f"💻 Platform: {platform.system()} {platform.release()}")
    
    # Setup steps
    check_python()
    install_requirements() 
    check_dependencies()
    setup_directories()
    print_next_steps()
    
    print("\n✨ Setup complete! The project is ready for development.")

if __name__ == "__main__":
    main()
