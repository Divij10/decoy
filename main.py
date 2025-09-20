"""
Scammer Deceiver - Main Application
Entry point for the scammer time-wasting system
"""

import os
import sys
import argparse
import asyncio
from dotenv import load_dotenv

def setup_environment():
    """Set up environment and check dependencies"""
    # Load environment variables
    load_dotenv()
    
    # Check if dataset exists
    if not os.path.exists('fake_profiles_dataset.json'):
        print("❌ Fake profiles dataset not found!")
        print("📝 Generating dataset now...")
        from dataset_generator import FakeDatasetGenerator
        generator = FakeDatasetGenerator()
        dataset = generator.generate_dataset(200)
        generator.save_dataset(dataset)
        print("✅ Dataset generated successfully!")
    
    # Check environment variables
    required_vars = ['OPENAI_API_KEY', 'ELEVENLABS_API_KEY']
    optional_vars = ['TWILIO_ACCOUNT_SID', 'TWILIO_AUTH_TOKEN']
    
    missing_required = []
    missing_optional = []
    
    for var in required_vars:
        if not os.getenv(var):
            missing_required.append(var)
    
    for var in optional_vars:
        if not os.getenv(var):
            missing_optional.append(var)
    
    if missing_required:
        print("❌ Missing required environment variables:")
        for var in missing_required:
            print(f"   - {var}")
        print("\n📝 Please create a .env file with your API keys.")
        print("📋 Use env_template.txt as a reference.")
        return False
    
    if missing_optional:
        print("⚠️  Missing optional environment variables (needed for automatic call handling):")
        for var in missing_optional:
            print(f"   - {var}")
        print("   You can still use manual mode without these.")
    
    return True

def run_dataset_generator():
    """Generate new fake profiles dataset"""
    print("🎭 Generating fake profiles dataset...")
    from dataset_generator import FakeDatasetGenerator
    
    generator = FakeDatasetGenerator()
    
    # Ask user for dataset size
    try:
        size = input("How many profiles to generate? (default: 200): ").strip()
        size = int(size) if size else 200
    except ValueError:
        size = 200
    
    dataset = generator.generate_dataset(size)
    filepath = generator.save_dataset(dataset)
    
    print(f"✅ Generated {size} fake profiles!")
    print(f"📁 Saved to: {filepath}")
    
    # Show sample profile
    sample = dataset['profiles'][0]
    print(f"\n📋 Sample profile:")
    print(f"   Name: {sample['basic_info']['first_name']} {sample['basic_info']['last_name']}")
    print(f"   Age: {sample['basic_info']['age']}")
    print(f"   Job: {sample['employment']['job_title']}")

def run_manual_mode():
    """Run in manual mode (text-based conversation)"""
    print("🎯 Starting manual scammer deceiver mode...")
    print("💬 You'll type what the scammer says, and the AI will respond.")
    print("🛑 Type 'quit' to exit.\n")
    
    from scammer_deceiver import ScammerDeceiver
    
    # Get API keys
    openai_key = os.getenv('OPENAI_API_KEY')
    elevenlabs_key = os.getenv('ELEVENLABS_API_KEY')
    
    if not openai_key:
        print("❌ OPENAI_API_KEY not found in environment")
        return
    
    # Initialize deceiver (ElevenLabs is optional for text mode)
    deceiver = ScammerDeceiver(openai_key, elevenlabs_key or "dummy")
    
    print("🎭 Selecting random profile...")
    profile = deceiver.select_random_profile()
    deceiver.current_profile = profile
    
    print(f"👤 Playing as: {profile['basic_info']['first_name']} {profile['basic_info']['last_name']}")
    print(f"📊 Age: {profile['basic_info']['age']}, Job: {profile.get('employment', {}).get('job_title', 'Unknown')}")
    print("\n" + "="*50)
    
    conversation_count = 0
    
    while True:
        try:
            # Get scammer input
            scammer_input = input("\n🔴 Scammer says: ").strip()
            
            if scammer_input.lower() in ['quit', 'exit', 'stop']:
                break
            
            if not scammer_input:
                continue
            
            # Generate response
            print("🤔 Thinking...")
            response = deceiver.generate_realistic_response(scammer_input)
            
            print(f"🎭 {profile['basic_info']['first_name']}: {response}")
            
            conversation_count += 1
            
        except KeyboardInterrupt:
            break
        except Exception as e:
            print(f"❌ Error: {e}")
            continue
    
    print(f"\n✅ Session ended after {conversation_count} exchanges.")
    print("🕒 Time wasted: Priceless! 😄")

def run_call_handler():
    """Run automatic call handler"""
    print("📞 Starting automatic call handler...")
    
    # Check Twilio credentials
    twilio_sid = os.getenv('TWILIO_ACCOUNT_SID')
    twilio_token = os.getenv('TWILIO_AUTH_TOKEN')
    
    if not twilio_sid or not twilio_token:
        print("❌ Twilio credentials not found!")
        print("📝 You need TWILIO_ACCOUNT_SID and TWILIO_AUTH_TOKEN in your .env file")
        print("🔗 Sign up at: https://www.twilio.com/")
        return
    
    from call_handler import CallHandler
    
    # Get API keys
    openai_key = os.getenv('OPENAI_API_KEY')
    elevenlabs_key = os.getenv('ELEVENLABS_API_KEY')
    
    # Create call handler
    handler = CallHandler(twilio_sid, twilio_token, openai_key, elevenlabs_key)
    
    # Configure phone number if provided
    webhook_url = os.getenv('WEBHOOK_URL')
    phone_number = os.getenv('PHONE_NUMBER')
    
    if webhook_url and phone_number:
        print(f"📱 Configuring phone number: {phone_number}")
        handler.setup_phone_number(phone_number, webhook_url)
    else:
        print("⚠️  No phone number configured. Set WEBHOOK_URL and PHONE_NUMBER in .env")
        print("🔧 You can still test webhooks manually")
    
    print("🌐 Starting webhook server...")
    print("📡 Make sure your webhook URL is publicly accessible (use ngrok for testing)")
    
    # Run server
    handler.run_server()

def show_help():
    """Show help information"""
    help_text = """
🎭 Scammer Deceiver - Waste Scammers' Time!

MODES:
  dataset    Generate fake profiles dataset
  manual     Text-based conversation mode (type scammer messages)
  auto       Automatic call handling mode (requires Twilio)

SETUP:
  1. Copy env_template.txt to .env
  2. Fill in your API keys:
     - OpenAI API key (required)
     - ElevenLabs API key (for realistic voices)
     - Twilio credentials (for automatic call handling)
  
  3. Run: python main.py dataset (to generate fake profiles)
  4. Test with: python main.py manual
  5. Deploy with: python main.py auto

API KEYS NEEDED:
  🤖 OpenAI: https://platform.openai.com/api-keys
  🎤 ElevenLabs: https://elevenlabs.io/ (for realistic voices)
  📞 Twilio: https://www.twilio.com/ (for call handling)

EXAMPLES:
  python main.py dataset          # Generate fake profiles
  python main.py manual           # Start text conversation
  python main.py auto             # Start call handler
  python main.py --help           # Show this help

The goal is to waste scammers' time by pretending to be a confused but interested victim!
"""
    print(help_text)

def main():
    """Main application entry point"""
    parser = argparse.ArgumentParser(description='Scammer Deceiver - Waste Scammers\' Time!')
    parser.add_argument('mode', nargs='?', choices=['dataset', 'manual', 'auto', 'help'], 
                       default='help', help='Operation mode')
    
    args = parser.parse_args()
    
    print("🎭 Scammer Deceiver v1.0")
    print("🎯 Wasting scammers' time, one call at a time!\n")
    
    if args.mode == 'help':
        show_help()
        return
    
    if args.mode == 'dataset':
        run_dataset_generator()
        return
    
    # For manual and auto modes, check environment
    if not setup_environment():
        return
    
    if args.mode == 'manual':
        run_manual_mode()
    elif args.mode == 'auto':
        run_call_handler()

if __name__ == "__main__":
    main()
