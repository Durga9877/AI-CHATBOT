#!/usr/bin/env python3
"""
Simple script to run the AI Chatbot application
"""

import os
import sys
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def check_dependencies():
    """Check if required dependencies are installed"""
    try:
        import flask
        import flask_cors
        import flask_socketio
        print("✅ All dependencies are installed")
        return True
    except ImportError as e:
        print(f"❌ Missing dependency: {e}")
        print("Please run: pip install -r requirements.txt")
        return False

def check_api_key():
    """Check if OpenAI API key is configured"""
    api_key = os.getenv('OPENAI_API_KEY')
    if not api_key or api_key == 'your_openai_api_key_here':
        print("⚠️  OpenAI API key not configured - using fallback responses")
        print("To enable full AI features:")
        print("1. Get your API key from: https://platform.openai.com/api-keys")
        print("2. Add it to the .env file: OPENAI_API_KEY=your_actual_key")
        return False
    print("✅ OpenAI API key configured")
    return True

def main():
    """Main function to run the application"""
    print("🤖 AI Personal Assistant Chatbot")
    print("=" * 40)
    
    # Check dependencies
    if not check_dependencies():
        sys.exit(1)
    
    # Check API key (but don't exit if not available)
    has_api_key = check_api_key()
    
    print("\n🚀 Starting the application...")
    print("📱 Open your browser and go to: http://localhost:5000")
    print("⏹️  Press Ctrl+C to stop the server")
    if not has_api_key:
        print("💡 The chatbot will work with fallback responses")
    print("-" * 40)
    
    # Import and run the app
    try:
        from app import app, socketio
        port = int(os.environ.get('PORT', 5000))
        socketio.run(app, host='0.0.0.0', port=port, debug=True)
    except KeyboardInterrupt:
        print("\n👋 Goodbye!")
    except Exception as e:
        print(f"❌ Error starting application: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()
