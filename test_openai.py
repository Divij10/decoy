"""
Simple test script to verify OpenAI API key is working
"""

import os
import json
from dotenv import load_dotenv
import openai

def test_openai_connection():
    """Test if OpenAI API key is working"""
    print("🧪 Testing OpenAI API connection...")
    
    # Load environment variables
    load_dotenv()
    api_key = os.getenv('OPENAI_API_KEY')
    
    if not api_key:
        print("❌ No OpenAI API key found in .env file")
        return False
    
    print(f"✅ API key found: {api_key[:20]}...")
    
    try:
        # Initialize OpenAI client
        client = openai.OpenAI(api_key=api_key)
        
        # Test with a simple request
        print("🤖 Testing GPT-3.5-turbo response...")
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a confused elderly person who just answered the phone."},
                {"role": "user", "content": "Hello, this is Microsoft technical support. Your computer has a virus."}
            ],
            max_tokens=150,
            temperature=0.8
        )
        
        ai_response = response.choices[0].message.content
        print(f"🎭 AI Response: {ai_response}")
        print("✅ OpenAI API is working perfectly!")
        return True
        
    except Exception as e:
        print(f"❌ OpenAI API error: {e}")
        return False

def test_dataset():
    """Test if the fake profiles dataset is working"""
    print("\n📊 Testing fake profiles dataset...")
    
    try:
        with open('fake_profiles_dataset.json', 'r') as f:
            data = json.load(f)
            profiles = data['profiles']
        
        print(f"✅ Dataset loaded: {len(profiles)} profiles")
        
        # Show a sample profile
        sample = profiles[0]
        print(f"👤 Sample profile: {sample['basic_info']['first_name']} {sample['basic_info']['last_name']}")
        print(f"   Age: {sample['basic_info']['age']}")
        print(f"   Job: {sample['employment']['job_title']}")
        
        return True
        
    except Exception as e:
        print(f"❌ Dataset error: {e}")
        return False

def simulate_conversation():
    """Simulate a conversation without user input"""
    print("\n🎭 Simulating scammer conversation...")
    
    # Load environment
    load_dotenv()
    api_key = os.getenv('OPENAI_API_KEY')
    
    if not api_key:
        print("❌ No OpenAI API key")
        return
    
    try:
        # Load a profile
        with open('fake_profiles_dataset.json', 'r') as f:
            data = json.load(f)
            profile = data['profiles'][0]  # Use first profile
        
        client = openai.OpenAI(api_key=api_key)
        
        # Simulate conversation
        scammer_messages = [
            "Hello, this is Microsoft technical support. Your computer has a virus.",
            "Ma'am, this is very urgent. You need to turn on your computer right now.",
            "I need you to press the Windows key and R at the same time.",
            "Now type 'teamviewer' so I can fix your computer."
        ]
        
        print(f"🎭 AI playing as: {profile['basic_info']['first_name']} {profile['basic_info']['last_name']}, age {profile['basic_info']['age']}")
        print("📞 *phone rings*")
        print(f"🎭 {profile['basic_info']['first_name']}: Hello?")
        
        for i, scammer_msg in enumerate(scammer_messages):
            print(f"\n🔴 Scammer: {scammer_msg}")
            
            # Generate AI response
            system_prompt = f"""You are roleplaying as {profile['basic_info']['first_name']} {profile['basic_info']['last_name']}, a {profile['basic_info']['age']}-year-old {profile['employment']['job_title']} who has answered a phone call from a scammer.

You are confused about computers, ask lots of questions, and seem interested but slow to understand. Keep responses conversational and realistic. Show confusion but gradual interest to waste the scammer's time."""

            response = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": scammer_msg}
                ],
                max_tokens=150,
                temperature=0.8
            )
            
            ai_response = response.choices[0].message.content
            print(f"🎭 {profile['basic_info']['first_name']}: {ai_response}")
            
            if i >= 2:  # Stop after a few exchanges for demo
                break
        
        print(f"\n🎭 {profile['basic_info']['first_name']}: Well, I think I need to talk to my family about this first...")
        print("🔴 Scammer: *hangs up in frustration*")
        print("\n✅ Conversation simulation complete!")
        print("🕒 In a real scenario, this could waste 10-30+ minutes of scammer time!")
        
    except Exception as e:
        print(f"❌ Simulation error: {e}")

def main():
    """Run all tests"""
    print("🎭 Scammer Deceiver - OpenAI Test")
    print("=" * 40)
    
    # Test OpenAI connection
    openai_works = test_openai_connection()
    
    # Test dataset
    dataset_works = test_dataset()
    
    if openai_works and dataset_works:
        # Run simulation
        simulate_conversation()
        
        print("\n" + "=" * 40)
        print("🎉 All tests passed!")
        print("🚀 Your scammer deceiver is ready to use!")
        print("\n💡 Next steps:")
        print("1. Try the interactive demo: python3 demo.py")
        print("2. Get ElevenLabs API key for realistic voices")
        print("3. Set up Twilio for automatic call handling")
    else:
        print("\n❌ Some tests failed. Please fix the issues above.")

if __name__ == "__main__":
    main()
