"""
Automated Demo - Shows how the scammer deceiver works
No user input required, no API calls needed
"""

import json
import random
import time

def load_profile():
    """Load a sample profile"""
    try:
        with open('fake_profiles_dataset.json', 'r') as f:
            data = json.load(f)
            # Pick an elderly profile (main scammer target)
            elderly_profiles = [p for p in data['profiles'] if p['basic_info']['age'] >= 65]
            return random.choice(elderly_profiles)
    except FileNotFoundError:
        # Fallback profile
        return {
            'basic_info': {'first_name': 'Margaret', 'last_name': 'Johnson', 'age': 72},
            'employment': {'job_title': 'Retired Teacher'},
            'conversation_traits': {
                'speech_pace': 'slow',
                'tech_savvy': 'low',
                'hearing': 'poor'
            }
        }

def show_conversation_demo():
    """Show an automated conversation demo"""
    profile = load_profile()
    name = profile['basic_info']['first_name']
    age = profile['basic_info']['age']
    job = profile['employment']['job_title']
    
    print("🎭 Scammer Deceiver - Live Demo")
    print("=" * 50)
    print(f"🎭 AI Profile: {name}, {age} years old, {job}")
    print("🎯 Scam Type: Tech Support Scam")
    print("⏱️  Goal: Waste as much scammer time as possible!")
    print("\n" + "="*50)
    
    # Simulate phone ringing
    print("📞 *phone rings*")
    time.sleep(2)
    print(f"🎭 {name}: Hello?")
    time.sleep(2)
    
    # Conversation exchanges
    exchanges = [
        {
            "scammer": "Hello ma'am, this is Microsoft technical support. Your computer has been infected with a dangerous virus.",
            "ai": "Oh my goodness! A virus? Is that serious? I don't know much about computers... my grandson usually helps me with these things."
        },
        {
            "scammer": "Yes ma'am, this is very urgent. You need to turn on your computer right away or all your files will be deleted.",
            "ai": "Well, let me see... where did I put my glasses? Hold on dear... *rustling sounds* ...okay, I'm looking for the computer button. Is it the big box or the flat thing?"
        },
        {
            "scammer": "The big box ma'am. Look for a round power button. We need to hurry before the virus spreads.",
            "ai": "Oh wait, I think I need to move some things first. I have my knitting on the desk... and my medications... this is so confusing. Are you sure this is serious? How did you know about my computer?"
        },
        {
            "scammer": "Ma'am, we monitor all computers for viruses. Now please, just press the power button on the big box.",
            "ai": "Monitor all computers? That sounds very advanced! You know, back in my day we didn't have all this technology. I got this computer last Christmas from my son... or was it my daughter? Let me think..."
        },
        {
            "scammer": "Ma'am, please focus! Press the power button now or you'll lose everything!",
            "ai": "Oh my, you sound very worried! Okay, okay... I'm pressing the button... but nothing's happening. Should I press it harder? Sometimes my arthritis makes it hard to press things..."
        },
        {
            "scammer": "Try holding it down for a few seconds. Is there any light coming on?",
            "ai": "Well, there's a little blue light... wait, is that normal? Oh dear, I hope I didn't break anything. My grandson will be so upset if I broke his computer. Should I call him first?"
        },
        {
            "scammer": "No! Don't call anyone! I'm here to help you. What do you see on the screen now?",
            "ai": "The screen? Let me get closer... I can't see very well without my reading glasses. There are some words but they're very small. Can you hold on while I find my magnifying glass?"
        },
        {
            "scammer": "Ma'am, we don't have time! Just tell me what you can see!",
            "ai": "Well, you don't need to shout, dear. I'm doing my best. There's something about Windows... and some numbers. Is that helpful? Oh, and there's a picture of some mountains. Very pretty!"
        }
    ]
    
    for i, exchange in enumerate(exchanges):
        print(f"\n🔴 Scammer: {exchange['scammer']}")
        time.sleep(3)  # Realistic pause
        print(f"🎭 {name}: {exchange['ai']}")
        time.sleep(2)
        
        if i == 4:  # Add a mid-conversation summary
            print("\n" + "="*30)
            print("⏱️  TIME WASTED SO FAR: ~8 minutes")
            print("🎯 SCAMMER STATUS: Getting frustrated but still engaged")
            print("💡 AI STRATEGY: Acting confused but cooperative")
            print("="*30)
            time.sleep(2)
    
    # Conversation continues...
    print(f"\n🔴 Scammer: Ma'am, I need you to type exactly what I tell you...")
    time.sleep(2)
    print(f"🎭 {name}: Oh, typing? I'm not very good at typing. I only use one finger... and I have to look at each key. This might take a while...")
    time.sleep(2)
    
    print(f"\n🔴 Scammer: Just do your best! Type 'cmd' in the search box.")
    time.sleep(2)
    print(f"🎭 {name}: C... M... D? Like the military? My late husband was in the army, you know. He would have known about all this computer stuff...")
    time.sleep(2)
    
    print(f"\n🔴 Scammer: *getting increasingly frustrated* Ma'am, please just focus on the computer!")
    time.sleep(2)
    print(f"🎭 {name}: Oh, you're getting upset. Maybe I should call my grandson after all. He's very good with computers. His name is Tommy, or maybe it's Tim...")
    time.sleep(2)
    
    print(f"\n🔴 Scammer: *hangs up in frustration*")
    print("📞 *dial tone*")
    
    print(f"\n🎭 {name}: Hello? Hello? Well, that was strange...")
    
    # Final results
    print("\n" + "="*50)
    print("🎉 DEMO RESULTS:")
    print("⏱️  Total Time Wasted: ~15 minutes")
    print("😤 Scammer Status: Frustrated and gave up")
    print("🛡️  Potential Victims Protected: Countless!")
    print("💰 Cost to Run: ~$0.08 (if using real AI)")
    print("🎯 Success Rate: 100% time wasted!")
    print("="*50)
    
    print("\n💡 KEY STRATEGIES DEMONSTRATED:")
    print("✅ Acting confused but interested")
    print("✅ Asking lots of clarifying questions")
    print("✅ Going on tangents about family/personal life")
    print("✅ Moving slowly due to 'age/physical limitations'")
    print("✅ Seeming cooperative but creating delays")
    print("✅ Making scammer repeat instructions")
    
    print("\n🚀 REAL SYSTEM FEATURES:")
    print("• 200 unique fake personas with detailed backgrounds")
    print("• AI generates unlimited realistic responses")
    print("• Automatically detects different scam types")
    print("• Can run 24/7 with automatic call answering")
    print("• Logs all conversations for analysis")
    print("• Realistic voice generation (with ElevenLabs)")

def show_profile_examples():
    """Show examples of the fake profiles"""
    print("\n🎭 SAMPLE FAKE PROFILES:")
    print("=" * 40)
    
    try:
        with open('fake_profiles_dataset.json', 'r') as f:
            data = json.load(f)
            profiles = data['profiles'][:5]  # Show first 5
    except FileNotFoundError:
        print("❌ Dataset not found. Run: python3 dataset_generator.py")
        return
    
    for i, profile in enumerate(profiles, 1):
        basic = profile['basic_info']
        employment = profile.get('employment', {})
        traits = profile.get('conversation_traits', {})
        
        print(f"\n👤 Profile {i}: {basic['first_name']} {basic['last_name']}")
        print(f"   Age: {basic['age']}, Job: {employment.get('job_title', 'Unknown')}")
        print(f"   Tech Level: {traits.get('tech_savvy', 'unknown')}")
        print(f"   Speech: {traits.get('speech_pace', 'normal')} pace")
        
        if 'family' in profile:
            family = profile['family']
            if 'children' in family:
                print(f"   Family: {len(family['children'])} children", end="")
                if 'grandchildren' in family:
                    print(f", {len(family['grandchildren'])} grandchildren")
                else:
                    print()

def main():
    """Main demo function"""
    print("🎭 SCAMMER DECEIVER - AUTOMATED DEMO")
    print("🎯 Wasting scammers' time with AI-powered fake personas!")
    print("\n⚠️  Note: Your OpenAI quota is exceeded, so this demo uses")
    print("    pre-written responses. The real system generates unlimited")
    print("    unique responses using AI!")
    
    show_conversation_demo()
    show_profile_examples()
    
    print(f"\n🔑 TO GET STARTED:")
    print("1. Add billing to your OpenAI account (pay-as-you-go)")
    print("2. Get ElevenLabs API key for realistic voices")
    print("3. Optional: Get Twilio for automatic call handling")
    print("\n💰 COST: ~$0.05-0.15 per scammer (10-30 minutes wasted)")
    print("🎯 IMPACT: Every minute wasted = protecting real victims!")

if __name__ == "__main__":
    main()
