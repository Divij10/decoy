"""
Interactive test - You play the scammer, AI responds in real-time
"""

import os
import json
from dotenv import load_dotenv
from scammer_deceiver import ScammerDeceiver

def main():
    print("🎭 Scammer Deceiver - Interactive Test")
    print("=" * 50)
    print("🎯 You play the scammer, AI will respond as a confused victim")
    print("💬 Type what a scammer would say, see realistic AI responses")
    print("🛑 Type 'quit' to exit\n")
    
    # Load environment
    load_dotenv()
    openai_key = os.getenv('OPENAI_API_KEY')
    elevenlabs_key = os.getenv('ELEVENLABS_API_KEY', 'dummy')
    
    # Initialize deceiver
    deceiver = ScammerDeceiver(openai_key, elevenlabs_key)
    
    # Select profile
    profile = deceiver.select_random_profile()
    deceiver.current_profile = profile
    
    name = profile['basic_info']['first_name']
    age = profile['basic_info']['age']
    job = profile['employment']['job_title']
    
    print(f"🎭 AI is playing: {name} {profile['basic_info']['last_name']}")
    print(f"📊 Age: {age}, Job: {job}")
    print(f"🧠 Tech Level: {profile['conversation_traits']['tech_savvy']}")
    print(f"👂 Hearing: {profile['conversation_traits']['hearing']}")
    print("\n" + "="*50)
    
    # Start conversation
    print("📞 *phone rings*")
    print(f"🎭 {name}: Hello?")
    
    conversation_count = 0
    
    while True:
        try:
            # Get your scammer input
            scammer_input = input(f"\n🔴 You (Scammer): ").strip()
            
            if scammer_input.lower() in ['quit', 'exit', 'stop']:
                print(f"\n🎭 {name}: Well, I have to go now. Goodbye!")
                break
            
            if not scammer_input:
                continue
            
            # Generate AI response
            print("🤔 *thinking*...")
            response = deceiver.generate_realistic_response(scammer_input)
            
            print(f"🎭 {name}: {response}")
            
            conversation_count += 1
            
            # Show progress
            if conversation_count % 3 == 0:
                print(f"\n💡 Time wasted so far: ~{conversation_count * 2} minutes")
                print("🎯 Keep going to waste more scammer time!\n")
            
        except KeyboardInterrupt:
            print(f"\n\n🎭 {name}: Oh, I think someone's at the door. I have to go!")
            break
        except Exception as e:
            print(f"❌ Error: {e}")
            continue
    
    print(f"\n✅ Session ended after {conversation_count} exchanges!")
    print(f"🕒 Estimated time wasted: ~{conversation_count * 2} minutes")
    print("🛡️ Great job protecting real victims by wasting scammer time!")

if __name__ == "__main__":
    main()
