#!/usr/bin/env python3
"""
Voice Test Script for Scammer Deceiver
Tests both speech generation and recognition
"""

import os
import sys
import time
from dotenv import load_dotenv
from scammer_deceiver import ScammerDeceiver

def test_voice_generation():
    """Test ElevenLabs voice generation"""
    print("🎤 Testing Voice Generation...")
    
    # Load environment variables
    load_dotenv()
    
    # Get API keys
    openai_key = os.getenv('OPENAI_API_KEY')
    elevenlabs_key = os.getenv('ELEVENLABS_API_KEY')
    
    if not openai_key:
        print("❌ OPENAI_API_KEY not found in .env file")
        return False
    
    if not elevenlabs_key or elevenlabs_key == 'dummy':
        print("⚠️  ElevenLabs API key not found - will use system text-to-speech")
        elevenlabs_key = 'dummy'  # Use fallback
    
    try:
        # Initialize the deceiver
        print("🤖 Initializing Scammer Deceiver...")
        deceiver = ScammerDeceiver(openai_key, elevenlabs_key)
        
        print(f"🎵 Voice system status: {'ElevenLabs enabled' if deceiver.elevenlabs_enabled else 'Using system TTS fallback'}")
        
        # Select a profile
        profile = deceiver.select_random_profile()
        deceiver.current_profile = profile
        
        print(f"🎭 Selected Profile: {profile['basic_info']['first_name']} {profile['basic_info']['last_name']}")
        print(f"📊 Age: {profile['basic_info']['age']}, Gender: {profile['basic_info']['gender']}")
        
        # Test voice generation
        test_messages = [
            "Hello? Who is this?",
            "Oh my goodness, a virus on my computer? I don't understand these technical things very well.",
            "Tommy, is that really you? You sound different. What happened, dear?"
        ]
        
        print(f"\n🔊 Testing voice generation with {len(test_messages)} messages...")
        
        for i, message in enumerate(test_messages, 1):
            print(f"\n--- Test {i} ---")
            print(f"💬 Text: '{message}'")
            
            # Generate speech
            print("🎵 Generating speech...")
            audio_bytes = deceiver.generate_speech(message)
            
            if audio_bytes:
                print(f"✅ Generated {len(audio_bytes)} bytes of audio")
                
                # Try to play the audio
                print("🔊 Playing audio...")
                try:
                    deceiver.play_response(audio_bytes)
                    print("✅ Audio played successfully!")
                    time.sleep(2)  # Wait for audio to finish
                except Exception as e:
                    print(f"⚠️  Could not play audio: {e}")
            else:
                print("❌ Failed to generate speech")
                return False
        
        print(f"\n✅ Voice generation test completed successfully!")
        return True
        
    except Exception as e:
        print(f"❌ Error during voice testing: {e}")
        return False

def test_speech_recognition():
    """Test speech recognition (microphone input)"""
    print("\n🎙️  Testing Speech Recognition...")
    
    # Load environment variables
    load_dotenv()
    
    # Get API keys
    openai_key = os.getenv('OPENAI_API_KEY')
    elevenlabs_key = os.getenv('ELEVENLABS_API_KEY', 'dummy')
    
    try:
        # Initialize the deceiver
        deceiver = ScammerDeceiver(openai_key, elevenlabs_key)
        
        if not hasattr(deceiver, 'recognizer') or not deceiver.recognizer:
            print("❌ Speech recognition not available - audio libraries not properly installed")
            return False
        
        print("🎙️  Speech recognition is available!")
        print("📢 You can test this by saying something when prompted...")
        
        # Test listening (with short timeout for demo)
        print("\n🎤 Testing microphone input (5 second timeout)...")
        print("💬 Say something now...")
        
        result = deceiver.listen_for_scammer(timeout=5)
        
        if result:
            print(f"✅ Heard: '{result}'")
            
            # Generate a response to what was heard
            print("🤖 Generating AI response...")
            response = deceiver.generate_realistic_response(result)
            print(f"🎭 AI Response: {response}")
            
            # Generate speech for the response
            if deceiver.elevenlabs_enabled:
                print("🎵 Generating speech response...")
                audio = deceiver.generate_speech(response)
                if audio:
                    print("🔊 Playing AI response...")
                    deceiver.play_response(audio)
        else:
            print("⚠️  No speech detected (this is normal for testing)")
        
        return True
        
    except Exception as e:
        print(f"❌ Error during speech recognition test: {e}")
        return False

def interactive_voice_chat():
    """Interactive voice chat mode"""
    print("\n🎪 Interactive Voice Chat Mode")
    print("=" * 50)
    print("This mode lets you have a voice conversation with the AI!")
    print("The AI will:")
    print("- Listen to what you say (as the 'scammer')")
    print("- Generate a realistic text response")
    print("- Speak the response using AI voice")
    print()
    
    # Load environment variables
    load_dotenv()
    
    # Get API keys
    openai_key = os.getenv('OPENAI_API_KEY')
    elevenlabs_key = os.getenv('ELEVENLABS_API_KEY')
    
    if not elevenlabs_key or elevenlabs_key == 'dummy':
        print("⚠️  ElevenLabs API key not found - will use system text-to-speech")
        elevenlabs_key = 'dummy'  # Use fallback
    
    try:
        # Initialize the deceiver
        deceiver = ScammerDeceiver(openai_key, elevenlabs_key)
        
        print(f"🎵 Voice system: {'ElevenLabs' if deceiver.elevenlabs_enabled else 'System TTS'}")
        
        if not hasattr(deceiver, 'recognizer') or not deceiver.recognizer:
            print("❌ Speech recognition not available")
            return False
        
        # Select profile
        profile = deceiver.select_random_profile()
        deceiver.current_profile = profile
        
        print(f"🎭 AI is playing: {profile['basic_info']['first_name']} {profile['basic_info']['last_name']}")
        print(f"📊 Age: {profile['basic_info']['age']}")
        
        # Initial greeting
        greeting = "Hello?"
        print(f"\n📞 *Phone rings*")
        print(f"🎭 {profile['basic_info']['first_name']}: {greeting}")
        
        # Generate and play greeting
        greeting_audio = deceiver.generate_speech(greeting)
        if greeting_audio:
            deceiver.play_response(greeting_audio)
        
        print(f"\n💡 Now you can speak as the scammer!")
        print("🛑 Say 'goodbye' to end the conversation")
        
        conversation_count = 0
        
        while conversation_count < 5:  # Limit to 5 exchanges for demo
            print(f"\n--- Exchange {conversation_count + 1} ---")
            print("🎤 Listening for your input (10 seconds)...")
            
            # Listen for input
            scammer_input = deceiver.listen_for_scammer(timeout=10)
            
            if not scammer_input:
                print("⏰ No input detected, ending conversation...")
                break
            
            print(f"🔴 You said: '{scammer_input}'")
            
            # Check for goodbye
            if 'goodbye' in scammer_input.lower() or 'bye' in scammer_input.lower():
                final_response = "Well, goodbye then!"
                print(f"🎭 {profile['basic_info']['first_name']}: {final_response}")
                final_audio = deceiver.generate_speech(final_response)
                if final_audio:
                    deceiver.play_response(final_audio)
                break
            
            # Generate response
            print("🤔 AI is thinking...")
            response = deceiver.generate_realistic_response(scammer_input)
            print(f"🎭 {profile['basic_info']['first_name']}: {response}")
            
            # Generate and play speech
            print("🎵 Generating speech...")
            audio = deceiver.generate_speech(response)
            if audio:
                print("🔊 Playing response...")
                deceiver.play_response(audio)
            
            conversation_count += 1
        
        print(f"\n✅ Voice chat completed after {conversation_count} exchanges!")
        return True
        
    except Exception as e:
        print(f"❌ Error during interactive chat: {e}")
        return False

def main():
    """Main function"""
    print("🎭 Scammer Deceiver - Voice Test Suite")
    print("=" * 50)
    
    print("Choose a test mode:")
    print("1. Test Voice Generation Only")
    print("2. Test Speech Recognition Only") 
    print("3. Interactive Voice Chat")
    print("4. Run All Tests")
    
    try:
        choice = input("\nEnter your choice (1-4): ").strip()
    except EOFError:
        # Default to voice generation test if no input
        choice = "1"
    
    success = False
    
    if choice == "1":
        success = test_voice_generation()
    elif choice == "2":
        success = test_speech_recognition()
    elif choice == "3":
        success = interactive_voice_chat()
    elif choice == "4":
        print("🔄 Running all tests...")
        success1 = test_voice_generation()
        success2 = test_speech_recognition()
        success = success1 and success2
    else:
        print("❌ Invalid choice, running voice generation test...")
        success = test_voice_generation()
    
    if success:
        print("\n🎉 Voice tests completed successfully!")
    else:
        print("\n💥 Some voice tests failed. Check your configuration.")
        sys.exit(1)

if __name__ == "__main__":
    main()
