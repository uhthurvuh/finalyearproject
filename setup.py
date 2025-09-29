#!/usr/bin/env python3
"""
Simple Setup Script for Smart Resource Conservation System
"""
import subprocess
import sys
import os


def install_packages():
    """Install required packages"""
    print("📦 Installing required packages...")
    packages = ['streamlit', 'pandas', 'numpy', 'plotly']

    for package in packages:
        try:
            subprocess.check_call(
                [sys.executable, '-m', 'pip', 'install', package])
            print(f"✅ {package} installed successfully")
        except subprocess.CalledProcessError:
            print(f"❌ Failed to install {package}")

    print("✅ All packages installed!")


def run_app():
    """Run the Streamlit app"""
    print("🚀 Starting the application...")
    try:
        subprocess.run([sys.executable, '-m', 'streamlit', 'run', 'app.py'])
    except KeyboardInterrupt:
        print("\n👋 Application stopped")


def main():
    print("🏠 Smart Resource Conservation System Setup")
    print("=" * 50)

    # Check if app.py exists
    if not os.path.exists('app.py'):
        print("❌ app.py file not found!")
        print("Please make sure app.py is in the same directory")
        return

    # Install packages
    install_packages()

    # Ask user if they want to run the app
    response = input("\n🚀 Would you like to run the application now? (y/n): ")
    if response.lower() in ['y', 'yes']:
        run_app()
    else:
        print("\n✅ Setup complete!")
        print("Run 'streamlit run app.py' to start the application")


if __name__ == "__main__":
    main()
