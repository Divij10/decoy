# 🎭 Scammer Deceiver

**Waste scammers' time with AI-powered fake personas!**

This project automatically answers scam calls and keeps scammers engaged with realistic AI-generated conversations, wasting their time and protecting real victims.

## 🎯 Features

- **🎭 Realistic AI Personas**: 200+ fake profiles with detailed backgrounds, ages, jobs, and family situations
- **🗣️ Human-like Speech**: Advanced AI voice generation with natural delays and speech patterns
- **📞 Automatic Call Handling**: Integrates with Twilio to automatically answer and manage calls
- **🧠 Intelligent Responses**: GPT-4 powered conversations that adapt to different scam types
- **📊 Conversation Logging**: Track time wasted and analyze scammer patterns
- **🎚️ Multiple Modes**: Text-based testing, manual operation, or fully automatic

## 🚀 Quick Start

### 1. Installation

```bash
# Clone or download the project
cd decoy-phone

# Install dependencies
pip install -r requirements.txt
```

### 2. Setup API Keys

Copy the environment template:
```bash
cp env_template.txt .env
```

Edit `.env` with your API keys:
```env
# Required
OPENAI_API_KEY=sk-your-openai-key-here
ELEVENLABS_API_KEY=your-elevenlabs-key-here

# Optional (for automatic call handling)
TWILIO_ACCOUNT_SID=your-twilio-sid
TWILIO_AUTH_TOKEN=your-twilio-token
PHONE_NUMBER=+1234567890
WEBHOOK_URL=https://your-domain.com
```

### 3. Generate Fake Dataset

```bash
python main.py dataset
```

### 4. Test the System

**Text Mode (Recommended for testing):**
```bash
python main.py manual
```

**Automatic Call Handling:**
```bash
python main.py auto
```

## 🔑 API Keys Required

### OpenAI (Required)
- **What**: Powers the conversational AI
- **Cost**: ~$0.01-0.03 per conversation
- **Get it**: [OpenAI API Keys](https://platform.openai.com/api-keys)

### ElevenLabs (Recommended)
- **What**: Generates realistic human voices
- **Cost**: ~10,000 characters free, then $5/month
- **Get it**: [ElevenLabs](https://elevenlabs.io/)

### Twilio (Optional - for automatic calls)
- **What**: Handles phone calls automatically
- **Cost**: ~$0.0075 per minute + phone number rental
- **Get it**: [Twilio](https://www.twilio.com/)

## 🎭 How It Works

### 1. Profile Generation
The system creates realistic fake personas with:
- **Demographics**: Age, gender, location, job
- **Family**: Spouse, children, grandchildren
- **Personality**: Tech-savviness, hearing, chattiness
- **Background**: Hobbies, concerns, financial situation

### 2. Scam Detection
Automatically identifies scam types:
- **Tech Support**: "Your computer has a virus"
- **IRS/Tax**: "You owe back taxes"
- **Grandparent**: "Your grandchild is in jail"
- **Social Security**: "Your benefits are suspended"
- **Bank Fraud**: "Suspicious account activity"
- **Lottery**: "You've won a prize"

### 3. Realistic Responses
The AI generates responses that:
- Match the persona's age and background
- Show confusion about technical concepts
- Ask for clarification and repetition
- Share fake personal details gradually
- Include realistic delays and speech patterns

## 📞 Usage Modes

### Manual Mode (Text-based)
Perfect for testing and development:
```bash
python main.py manual
```
- Type what the scammer says
- See AI responses in real-time
- No phone setup required

### Automatic Mode (Call handling)
For production deployment:
```bash
python main.py auto
```
- Automatically answers incoming calls
- Requires Twilio setup and public webhook URL
- Fully hands-off operation

## 🛠️ Setup for Automatic Calls

### 1. Get a Twilio Phone Number
1. Sign up at [Twilio](https://www.twilio.com/)
2. Buy a phone number
3. Get your Account SID and Auth Token

### 2. Set Up Public Webhooks
You need a publicly accessible URL for Twilio webhooks.

**For testing (using ngrok):**
```bash
# Install ngrok
npm install -g ngrok

# Start your app
python main.py auto

# In another terminal, expose port 8000
ngrok http 8000

# Use the ngrok URL in your .env file
WEBHOOK_URL=https://abc123.ngrok.io
```

**For production:**
Deploy to a cloud service (Heroku, AWS, etc.) and use that URL.

### 3. Configure Your .env
```env
TWILIO_ACCOUNT_SID=ACxxxxx
TWILIO_AUTH_TOKEN=your_token
PHONE_NUMBER=+1234567890
WEBHOOK_URL=https://your-domain.com
```

## 🎯 Example Conversation

```
Scammer: "Hello, this is Microsoft technical support. Your computer has been infected with a virus."

AI (as Margaret, 72): "Oh my goodness! A virus? Is that serious? I don't know much about computers... my grandson usually helps me with these things."

Scammer: "Yes ma'am, it's very serious. We need to fix it right away. Can you turn on your computer?"

AI: "Well, let me see... where did I put my glasses? Hold on dear... okay, I'm looking for the computer button. Is it the big box or the flat thing?"

Scammer: "The big box, ma'am. Look for a round button."

AI: "Oh wait, I think I need to move some things first. I have my knitting on the desk... and my medications... this is so confusing. Are you sure this is serious? How did you know about my computer?"
```

*...and the conversation continues, wasting the scammer's time!*

## 📊 Conversation Logging

All conversations are automatically logged with:
- Call duration and time wasted
- Scammer phone number
- Detected scam type
- Profile used
- Full conversation transcript
- Success metrics

Logs are saved as JSON files for analysis.

## ⚙️ Configuration

Edit settings in your `.env` file:

```env
# Call handling
AUTO_ANSWER=true
SCREENING_ENABLED=true
MAX_CALL_DURATION=30

# Voice settings
VOICE_STABILITY=0.7
VOICE_SIMILARITY=0.8

# Logging
LOG_CONVERSATIONS=true
LOG_DIRECTORY=./logs
```

## 🛡️ Legal and Ethical Considerations

**This tool is designed to:**
- ✅ Waste scammers' time and resources
- ✅ Protect real victims by keeping scammers busy
- ✅ Gather intelligence on scammer tactics
- ✅ Operate passively (only responds to incoming calls)

**Important notes:**
- Only use on phone numbers you own
- Don't initiate calls to suspected scammers
- Be aware of local laws regarding call recording
- Use responsibly and ethically

## 🔧 Troubleshooting

### Common Issues

**"No profiles dataset found"**
```bash
python main.py dataset
```

**"Missing API keys"**
- Check your `.env` file
- Make sure you copied from `env_template.txt`

**"Twilio webhook errors"**
- Ensure your webhook URL is publicly accessible
- Check that your Twilio credentials are correct
- Verify phone number configuration

**"Voice generation failed"**
- Check ElevenLabs API key and credits
- System falls back to text-to-speech if needed

### Getting Help

1. Check the logs for error messages
2. Verify all API keys are working
3. Test in manual mode first
4. Check Twilio webhook logs

## 📈 Performance Tips

- **Cost Optimization**: Use manual mode for testing to avoid API costs
- **Voice Quality**: ElevenLabs provides the most realistic voices
- **Response Time**: Adjust delays in profiles for more realistic conversations
- **Scammer Retention**: Longer, more confused responses waste more time

## 🤝 Contributing

This project helps protect people from scams. Contributions welcome!

Areas for improvement:
- More sophisticated scam detection
- Additional voice providers
- Better conversation flows
- Enhanced logging and analytics
- Mobile app interface

## 📜 License

This project is for educational and protective purposes. Use responsibly and in accordance with local laws.

---

**🎯 Remember: Every minute a scammer spends talking to our AI is a minute they're not scamming a real person!**
