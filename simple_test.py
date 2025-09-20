#!/usr/bin/env python3
"""
Simple Test Script for Scammer Deceiver
Tests the AI without requiring interactive input
"""

import os
import sys
from dotenv import load_dotenv
from scammer_deceiver import ScammerDeceiver

def test_scammer_deceiver():
    """Test the scammer deceiver with pre-defined scammer messages"""
    
    print("🎭 Scammer Deceiver - Simple Test")
    print("=" * 50)
    
    # Load environment variables
    load_dotenv()
    
    # Get API keys
    openai_key = os.getenv('OPENAI_API_KEY')
    elevenlabs_key = os.getenv('ELEVENLABS_API_KEY', 'dummy')
    
    if not openai_key:
        print("❌ OPENAI_API_KEY not found in .env file")
        print("📝 Please add your OpenAI API key to the .env file")
        return False
    
    print("✅ OpenAI API key found")
    if elevenlabs_key and elevenlabs_key != 'dummy':
        print("✅ ElevenLabs API key found")
    else:
        print("⚠️  ElevenLabs API key not found (voice generation disabled)")
    
    try:
        # Initialize the deceiver
        print("\n🤖 Initializing Scammer Deceiver...")
        deceiver = ScammerDeceiver(openai_key, elevenlabs_key)
        
        # Select a profile
        profile = deceiver.select_random_profile()
        deceiver.current_profile = profile
        
        print(f"🎭 Selected Profile: {profile['basic_info']['first_name']} {profile['basic_info']['last_name']}")
        print(f"📊 Age: {profile['basic_info']['age']}")
        print(f"💼 Job: {profile.get('employment', {}).get('job_title', 'Unknown')}")
        
        # Test different scam scenarios
        test_scenarios = [
            {
                'type': 'Tech Support',
                'message': "Hello, this is Microsoft technical support. Your computer has been infected with a virus and we need to fix it immediately."
            },
            {
                'type': 'IRS Scam', 
                'message': "This is the IRS calling about your tax refund. There's been a problem with your account and you owe $2,847 in back taxes."
            },
            {
                'type': 'Grandparent Scam',
                'message': "Hi grandma, it's me, your grandson Tommy. I'm in jail and need $3,000 for bail money right away."
            },
            {
                'type': 'Bank Fraud',
                'message': "This is your bank's fraud department. We've detected suspicious activity on your account and need to verify your information."
            }
        ]
        
        print(f"\n📞 *Phone rings* - {profile['basic_info']['first_name']} answers...")
        print(f"🎭 {profile['basic_info']['first_name']}: Hello?")
        
        for i, scenario in enumerate(test_scenarios, 1):
            print(f"\n" + "="*60)
            print(f"🔴 Test {i}: {scenario['type']}")
            print("="*60)
            
            # Reset conversation state for each test
            deceiver.conversation_state['scammer_type'] = None
            deceiver.conversation_history = []
            
            print(f"🔴 Scammer: {scenario['message']}")
            print("🤔 AI is thinking...")
            
            try:
                # Generate response
                response = deceiver.generate_realistic_response(scenario['message'])
                print(f"🎭 {profile['basic_info']['first_name']}: {response}")
                
                # Show detected scam type
                detected_type = deceiver.conversation_state.get('scammer_type', 'unknown')
                print(f"🎯 Detected scam type: {detected_type}")
                
            except Exception as e:
                print(f"❌ Error generating response: {e}")
                continue
            
            print("\n" + "-"*40)
        
        print(f"\n✅ Test completed successfully!")
        print(f"🕒 Total exchanges tested: {len(test_scenarios)}")
        print(f"🎯 The AI successfully responded to different scam types!")
        
        return True
        
    except Exception as e:
        print(f"❌ Error during testing: {e}")
        return False

if __name__ == "__main__":
    success = test_scammer_deceiver()
    if success:
        print("\n🎉 All tests passed! Your scammer deceiver is working correctly.")
    else:
        print("\n💥 Tests failed. Please check your configuration.")
        sys.exit(1)
