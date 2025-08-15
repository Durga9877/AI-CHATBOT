from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from flask_socketio import SocketIO, emit
import openai
import os
import json
import datetime
from dotenv import load_dotenv
import uuid
from collections import defaultdict
import logging
import random

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'your-secret-key-here')
CORS(app)
socketio = SocketIO(app, cors_allowed_origins="*")

# Configure OpenAI (optional)
openai_api_key = os.getenv('OPENAI_API_KEY')
if openai_api_key and openai_api_key != 'your_openai_api_key_here':
    openai.api_key = openai_api_key
    USE_OPENAI = True
else:
    USE_OPENAI = False
    logger.warning("OpenAI API key not configured. Using professional fallback responses.")

# In-memory storage for conversations and user preferences
conversations = defaultdict(list)
user_preferences = defaultdict(dict)
user_profiles = defaultdict(dict)

# Professional fallback responses
PROFESSIONAL_RESPONSES = {
    'greeting': [
        "Good day! I'm your AI professional assistant. How may I help you today?",
        "Hello! I'm here to provide professional assistance. What can I help you with?",
        "Welcome! I'm ready to support your professional needs. How can I assist you?"
    ],
    'business': [
        "I understand you're looking for business insights. Let me help you with that.",
        "That's an excellent business question. I'd be happy to provide professional guidance.",
        "I can assist you with business strategies and professional advice."
    ],
    'technical': [
        "I can help you with technical questions and provide detailed explanations.",
        "That's a technical matter I can assist you with. Let me provide some insights.",
        "I'm equipped to handle technical queries and provide professional solutions."
    ],
    'general': [
        "I appreciate your inquiry. Let me provide you with professional assistance.",
        "Thank you for reaching out. I'm here to help you with professional matters.",
        "I understand your request. Allow me to provide you with helpful information."
    ]
}

class ProfessionalChatbot:
    def __init__(self):
        self.system_prompt = """You are a highly professional, intelligent AI assistant specializing in business and professional matters. 
        You should be courteous, knowledgeable, and provide well-structured, helpful responses.
        Always maintain a professional tone while being approachable and friendly.
        Focus on providing actionable advice and clear explanations."""
    
    def get_professional_response(self, user_id, message, conversation_history):
        """Generate a professional fallback response"""
        preferences = user_preferences.get(user_id, {})
        profile = user_profiles.get(user_id, {})
        
        message_lower = message.lower()
        name = profile.get('name', 'there')
        
        # Professional greeting responses
        if any(word in message_lower for word in ['hello', 'hi', 'hey', 'good morning', 'good afternoon']):
            return f"Good day, {name}! I'm your AI professional assistant. How may I help you today?"
        
        # Business-related responses
        elif any(word in message_lower for word in ['business', 'company', 'strategy', 'market', 'finance', 'management']):
            return random.choice(PROFESSIONAL_RESPONSES['business'])
        
        # Technical responses
        elif any(word in message_lower for word in ['technical', 'technology', 'software', 'system', 'code', 'programming']):
            return random.choice(PROFESSIONAL_RESPONSES['technical'])
        
        # Help requests
        elif any(word in message_lower for word in ['help', 'assist', 'support', 'advice']):
            return f"I'm here to provide professional assistance, {name}. I can help with business strategies, technical questions, and general professional guidance. What specific area would you like to discuss?"
        
        # Thank you responses
        elif any(word in message_lower for word in ['thank', 'thanks', 'appreciate']):
            return f"You're most welcome, {name}! I'm glad I could be of assistance. Is there anything else I can help you with?"
        
        # Goodbye responses
        elif any(word in message_lower for word in ['bye', 'goodbye', 'see you', 'farewell']):
            return f"Goodbye, {name}! It was a pleasure assisting you. Feel free to return anytime for professional support."
        
        # Question responses
        elif '?' in message:
            return f"That's an excellent question, {name}. I'd be happy to provide you with professional insights on that topic. Could you provide a bit more context so I can give you the most relevant information?"
        
        # Default professional response
        else:
            style = preferences.get('communication_style', 'professional')
            base_response = random.choice(PROFESSIONAL_RESPONSES['general'])
            
            if style == 'professional':
                return f"I acknowledge your message, {name}. {base_response} I'm here to provide professional assistance."
            elif style == 'friendly':
                return f"Hi {name}! {base_response} Let's work together to find the best solution."
            elif style == 'casual':
                return f"Hey {name}! {base_response} What's on your mind?"
            elif style == 'technical':
                return f"Understood, {name}. {base_response} I'm ready to provide technical assistance."
            else:
                return base_response
    
    def get_personalized_response(self, user_id, message, conversation_history):
        """Generate a personalized response based on user history and preferences"""
        
        # Get user preferences
        preferences = user_preferences.get(user_id, {})
        profile = user_profiles.get(user_id, {})
        
        # If OpenAI is not available, use professional fallback
        if not USE_OPENAI:
            return self.get_professional_response(user_id, message, conversation_history)
        
        # Build context from conversation history
        context = ""
        if conversation_history:
            context = "Previous conversation:\n" + "\n".join([
                f"{'User' if msg['role'] == 'user' else 'Assistant'}: {msg['content']}"
                for msg in conversation_history[-10:]  # Last 10 messages for context
            ])
        
        # Create personalized system prompt
        personalized_prompt = self.system_prompt
        
        if preferences.get('communication_style'):
            personalized_prompt += f"\nCommunication style preference: {preferences['communication_style']}"
        
        if preferences.get('expertise_areas'):
            personalized_prompt += f"\nUser's areas of interest: {', '.join(preferences['expertise_areas'])}"
        
        if profile.get('name'):
            personalized_prompt += f"\nUser's name: {profile['name']}"
        
        try:
            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": personalized_prompt},
                    *[{"role": msg["role"], "content": msg["content"]} for msg in conversation_history[-10:]],
                    {"role": "user", "content": message}
                ],
                max_tokens=500,
                temperature=0.7
            )
            
            return response.choices[0].message.content.strip()
        
        except Exception as e:
            logger.error(f"Error generating response: {e}")
            return self.get_professional_response(user_id, message, conversation_history)

# Initialize chatbot
chatbot = ProfessionalChatbot()

@app.route('/')
def index():
    """Serve the main chat interface"""
    return render_template('index.html')

@app.route('/api/chat', methods=['POST'])
def chat():
    """Handle chat messages"""
    try:
        data = request.get_json()
        user_id = data.get('user_id', 'default_user')
        message = data.get('message', '').strip()
        
        if not message:
            return jsonify({'error': 'Message cannot be empty'}), 400
        
        # Get conversation history
        conversation_history = conversations[user_id]
        
        # Add user message to history
        user_message = {
            'id': str(uuid.uuid4()),
            'role': 'user',
            'content': message,
            'timestamp': datetime.datetime.now().isoformat()
        }
        conversation_history.append(user_message)
        
        # Generate AI response
        ai_response = chatbot.get_personalized_response(user_id, message, conversation_history)
        
        # Add AI response to history
        ai_message = {
            'id': str(uuid.uuid4()),
            'role': 'assistant',
            'content': ai_response,
            'timestamp': datetime.datetime.now().isoformat()
        }
        conversation_history.append(ai_message)
        
        # Keep only last 50 messages to prevent memory issues
        if len(conversation_history) > 50:
            conversations[user_id] = conversation_history[-50:]
        
        return jsonify({
            'response': ai_response,
            'message_id': ai_message['id'],
            'timestamp': ai_message['timestamp']
        })
        
    except Exception as e:
        logger.error(f"Error in chat endpoint: {e}")
        return jsonify({'error': 'Internal server error'}), 500

@app.route('/api/conversation/<user_id>', methods=['GET'])
def get_conversation(user_id):
    """Get conversation history for a user"""
    try:
        history = conversations.get(user_id, [])
        return jsonify({'conversation': history})
    except Exception as e:
        logger.error(f"Error getting conversation: {e}")
        return jsonify({'error': 'Internal server error'}), 500

@app.route('/api/preferences', methods=['POST'])
def update_preferences():
    """Update user preferences"""
    try:
        data = request.get_json()
        user_id = data.get('user_id', 'default_user')
        preferences = data.get('preferences', {})
        
        user_preferences[user_id].update(preferences)
        
        return jsonify({'message': 'Professional preferences updated successfully'})
    except Exception as e:
        logger.error(f"Error updating preferences: {e}")
        return jsonify({'error': 'Internal server error'}), 500

@app.route('/api/profile', methods=['POST'])
def update_profile():
    """Update user profile"""
    try:
        data = request.get_json()
        user_id = data.get('user_id', 'default_user')
        profile = data.get('profile', {})
        
        user_profiles[user_id].update(profile)
        
        return jsonify({'message': 'Professional profile updated successfully'})
    except Exception as e:
        logger.error(f"Error updating profile: {e}")
        return jsonify({'error': 'Internal server error'}), 500

@app.route('/api/preferences/<user_id>', methods=['GET'])
def get_preferences(user_id):
    """Get user preferences"""
    try:
        preferences = user_preferences.get(user_id, {})
        profile = user_profiles.get(user_id, {})
        return jsonify({'preferences': preferences, 'profile': profile})
    except Exception as e:
        logger.error(f"Error getting preferences: {e}")
        return jsonify({'error': 'Internal server error'}), 500

@app.route('/api/status', methods=['GET'])
def get_status():
    """Get application status"""
    return jsonify({
        'status': 'running',
        'openai_available': USE_OPENAI,
        'message': 'Professional AI Assistant is running successfully!',
        'features': [
            'Business Intelligence',
            'Professional Communication',
            'Personalized Responses',
            'Secure Conversations'
        ]
    })

@socketio.on('connect')
def handle_connect():
    """Handle client connection"""
    emit('connected', {'message': 'Connected to Professional AI Assistant'})

@socketio.on('disconnect')
def handle_disconnect():
    """Handle client disconnection"""
    logger.info('Client disconnected')

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    socketio.run(app, host='0.0.0.0', port=port, debug=True)
