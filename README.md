# 🤖 AI Personal Assistant Chatbot

A professional, personalized AI chatbot built with Python Flask and modern web technologies. Features a beautiful, responsive interface with real-time chat capabilities and user personalization.

## ✨ Features

- **🤖 Intelligent AI Responses**: Powered by OpenAI GPT-3.5-turbo
- **🎨 Modern UI/UX**: Beautiful, responsive design with smooth animations
- **👤 Personalization**: Customizable communication style and user preferences
- **💬 Real-time Chat**: WebSocket support for instant messaging
- **📱 Mobile Responsive**: Works perfectly on all devices
- **🔧 User Settings**: Customize your experience with preferences
- **💾 Conversation Memory**: Remembers chat history and context
- **⚡ Fast & Efficient**: Optimized for performance

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- OpenAI API key

### Installation

1. **Clone or download the project**

   ```bash
   # If you have git installed
   git clone <repository-url>
   cd ai-chatbot
   ```
2. **Install Python dependencies**

   ```bash
   pip install -r requirements.txt
   ```
3. **Set up environment variables**

   ```bash
   # Copy the example file
   cp env_example.txt .env

   # Edit .env and add your OpenAI API key
   # OPENAI_API_KEY=your_actual_api_key_here
   ```
4. **Run the application**

   ```bash
   python app.py
   ```
5. **Open your browser**
   Navigate to `http://localhost:5000`

## 🔧 Configuration

### Environment Variables

Create a `.env` file in the root directory with the following variables:

```env
# Required
OPENAI_API_KEY=your_openai_api_key_here

# Optional
SECRET_KEY=your_secret_key_here
PORT=5000
FLASK_ENV=development
```

### Getting an OpenAI API Key

1. Visit [OpenAI Platform](https://platform.openai.com/)
2. Sign up or log in to your account
3. Navigate to API Keys section
4. Create a new API key
5. Copy the key and add it to your `.env` file

## 🎯 Usage

### Basic Chat

1. Open the application in your browser
2. Type your message in the input field
3. Press Enter or click the send button
4. The AI will respond with personalized answers

### Personalization Settings

1. Click the settings icon (⚙️) in the top-right corner
2. Fill in your preferences:
   - **Name**: Your preferred name
   - **Communication Style**: Professional, Casual, Friendly, or Formal
   - **Areas of Interest**: Topics you're interested in
3. Click "Save Preferences"

### Features

- **Real-time typing indicators**
- **Message timestamps**
- **Conversation history**
- **Clear chat functionality**
- **Mobile-responsive design**

## 🏗️ Project Structure

```
ai-chatbot/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── env_example.txt        # Environment variables template
├── README.md             # This file
└── templates/
    └── index.html        # Main chat interface
```

## 🔌 API Endpoints

### Chat

- `POST /api/chat` - Send a message and get AI response
- `GET /api/conversation/<user_id>` - Get conversation history

### User Preferences

- `POST /api/preferences` - Update user preferences
- `GET /api/preferences/<user_id>` - Get user preferences
- `POST /api/profile` - Update user profile

## 🛠️ Customization

### Adding New Features

The chatbot is designed to be easily extensible. You can:

1. **Add new AI models** by modifying the `PersonalizedChatbot` class
2. **Extend personalization** by adding new preference fields
3. **Integrate databases** for persistent storage
4. **Add authentication** for user management

### Styling

The interface uses modern CSS with:

- Flexbox and Grid layouts
- CSS animations and transitions
- Responsive design principles
- Custom color schemes

## 🔒 Security Considerations

- API keys are stored in environment variables
- Input validation and sanitization
- Rate limiting (can be enhanced)
- CORS configuration for web security

## 🚀 Deployment

### Local Development

```bash
python app.py
```

### Production Deployment

```bash
# Using Gunicorn
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app

# Using Docker (create Dockerfile)
docker build -t ai-chatbot .
docker run -p 5000:5000 ai-chatbot
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

If you encounter any issues:

1. Check that all dependencies are installed
2. Verify your OpenAI API key is correct
3. Ensure the `.env` file is properly configured
4. Check the console for error messages

## 🔮 Future Enhancements

- [ ] Database integration for persistent storage
- [ ] User authentication and accounts
- [ ] File upload and sharing
- [ ] Voice chat capabilities
- [ ] Multi-language support
- [ ] Advanced analytics and insights
- [ ] Integration with external services
- [ ] Mobile app version

---

**Built with ❤️ using Python, Flask, and OpenAI**

