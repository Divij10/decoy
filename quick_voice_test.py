#!/usr/bin/env python3
"""
Quick Voice Test - Simple way to test voice conversation
"""

import os
from dotenv import load_dotenv
from scammer_deceiver import ScammerDeceiver

def main():
    print("🎭 Quick Voice Chat Test")
    print("=" * 30)
    
    # Load environment
    load_dotenv()
    openai_key = os.getenv('OPENAI_API_KEY')
    elevenlabs_key = os.getenv('ELEVENLABS_API_KEY', 'dummy')
    
    # Initialize
    deceiver = ScammerDeceiver(openai_key, elevenlabs_key)
    profile = deceiver.select_random_profile()
    deceiver.current_profile = profile
    
    print(f"🎭 AI Character: {profile['basic_info']['first_name']} {profile['basic_info']['last_name']}")
    print(f"📊 Age: {profile['basic_info']['age']}, Gender: {profile['basic_info']['gender']}")
    print()
    print("How to use:")
    print("1. The AI will answer the phone")
    print("2. You speak into your microphone (as the scammer)")
    print("3. The AI will respond with voice")
    print("4. Say 'goodbye' to end")
    print()
    
    # AI answers phone
    greeting = "Hello?"
    print(f"📞 *Phone rings*")
    print(f"🎭 {profile['basic_info']['first_name']}: {greeting}")
    
    # Generate and play greeting
    audio = deceiver.generate_speech(greeting)
    if audio:
        deceiver.play_response(audio)
    
    print(f"\n🎤 Now speak into your microphone...")
    
    # Conversation loop
    for i in range(5):  # Max 5 exchanges
        print(f"\n--- Exchange {i+1} ---")
        print("🎤 Listening... (speak now)")
        
        # Listen for input with longer timeout
        scammer_input = deceiver.listen_for_scammer(timeout=30)
        
        if not scammer_input:
            print("⏰ No input detected")
            continue
        
        print(f"🔴 You said: '{scammer_input}'")
        
        # Check for goodbye
        if 'goodbye' in scammer_input.lower() or 'bye' in scammer_input.lower():
            final_response = "Well, goodbye then!"
            print(f"🎭 {profile['basic_info']['first_name']}: {final_response}")
            audio = deceiver.generate_speech(final_response)
            if audio:
                deceiver.play_response(audio)
            break
        
        # Generate AI response
        print("🤔 AI is thinking...")
        response = deceiver.generate_realistic_response(scammer_input)
        print(f"🎭 {profile['basic_info']['first_name']}: {response}")
        
        # Speak the response
        audio = deceiver.generate_speech(response)
        if audio:
            deceiver.play_response(audio)
    
    print(f"\n✅ Voice chat completed!")

if __name__ == "__main__":
    main()
