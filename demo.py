"""
Demo Script for Scammer Deceiver
Shows how the system works without requiring API keys
"""

import json
import random
import time
from dataset_generator import FakeDatasetGenerator

class ScammerDeceiverDemo:
    def __init__(self):
        """Initialize demo with fake profiles"""
        self.load_or_generate_profiles()
        self.current_profile = None
        self.conversation_history = []
        
        # Common scammer opening lines
        self.scammer_openers = [
            "Hello, this is Microsoft technical support. Your computer has been infected with a virus.",
            "This is the IRS calling about your tax refund. There's been a problem with your account.",
            "Hi grandma, it's me, your grandson. I'm in jail and need bail money.",
            "This is your bank's fraud department. We've detected suspicious activity on your account.",
            "Congratulations! You've won the lottery! You just need to pay the processing fees.",
            "This is Social Security Administration. Your benefits have been suspended.",
        ]
        
        # Pre-written realistic responses for demo
        self.demo_responses = {
            "tech_support": [
                "Oh my goodness! A virus? Is that serious? I don't know much about computers...",
                "Well, let me see... where did I put my glasses? Hold on dear...",
                "I'm looking for the computer button. Is it the big box or the flat thing?",
                "This is so confusing. Are you sure this is serious? How did you know about my computer?",
                "My grandson usually helps me with these things. Should I call him first?",
            ],
            "irs": [
                "Oh no! The IRS? Am I in trouble? I always try to pay my taxes on time...",
                "A refund problem? But I haven't gotten my refund yet this year...",
                "What kind of problem? I'm very worried about getting in trouble with the government.",
                "Should I call my accountant? He usually handles all my tax stuff...",
                "I don't understand all this tax business. Can you explain it more simply?",
            ],
            "grandparent": [
                "Oh my goodness! Which grandson? I have several... Is it Tommy? Or maybe Jake?",
                "Jail?! What happened? Are you hurt? This is terrible!",
                "Wait, you sound different. Do you have a cold? Your voice seems strange...",
                "How much bail money? I need to check with your grandfather first...",
                "Which jail are you in? I need to write this down... where did I put my pen?",
            ],
            "bank_fraud": [
                "Suspicious activity? What kind of activity? I only use my card at the grocery store...",
                "Which account? I have my checking and my savings... both are affected?",
                "Should I go to the bank branch? I usually talk to Susan there, she knows me...",
                "How do I know you're really from my bank? This is very concerning...",
                "Can you hold on? I need to find my account statements to check...",
            ],
            "lottery": [
                "I won the lottery? But I don't remember entering any lottery...",
                "How much did I win? This is so exciting! I need to tell my husband!",
                "Processing fees? I thought lottery winnings were free... that's confusing...",
                "Which lottery was this? The state lottery? I buy tickets sometimes at the gas station...",
                "How do I know this is real? I've heard about scams like this on the news...",
            ],
            "social_security": [
                "My benefits are suspended? But I need that money for my medications!",
                "What did I do wrong? I've been getting Social Security for years...",
                "Who do I need to talk to? Should I go to the Social Security office?",
                "This is very scary. I depend on that money. How do I fix this?",
                "Can you hold on while I get my Social Security card to check the number?",
            ]
        }
    
    def load_or_generate_profiles(self):
        """Load existing profiles or generate new ones"""
        try:
            with open('fake_profiles_dataset.json', 'r') as f:
                data = json.load(f)
                self.profiles = data['profiles']
                print(f"📊 Loaded {len(self.profiles)} existing profiles")
        except FileNotFoundError:
            print("📊 No existing dataset found, generating profiles...")
            generator = FakeDatasetGenerator()
            dataset = generator.generate_dataset(50)  # Smaller dataset for demo
            generator.save_dataset(dataset)
            self.profiles = dataset['profiles']
            print(f"✅ Generated {len(self.profiles)} new profiles")
    
    def detect_scam_type(self, message):
        """Detect scam type from message"""
        message_lower = message.lower()
        
        if any(word in message_lower for word in ['computer', 'virus', 'microsoft', 'windows', 'tech support']):
            return 'tech_support'
        elif any(word in message_lower for word in ['irs', 'tax', 'refund', 'government']):
            return 'irs'
        elif any(word in message_lower for word in ['grandson', 'granddaughter', 'jail', 'arrested', 'bail']):
            return 'grandparent'
        elif any(word in message_lower for word in ['bank', 'account', 'fraud', 'suspicious']):
            return 'bank_fraud'
        elif any(word in message_lower for word in ['lottery', 'winner', 'prize', 'congratulations']):
            return 'lottery'
        elif any(word in message_lower for word in ['social security', 'benefits', 'suspended']):
            return 'social_security'
        else:
            return 'general'
    
    def select_profile(self):
        """Select a random profile for the conversation"""
        # Prefer elderly profiles (main scammer targets)
        elderly_profiles = [p for p in self.profiles if p['basic_info']['age'] >= 65]
        if elderly_profiles and random.random() < 0.8:
            profile = random.choice(elderly_profiles)
        else:
            profile = random.choice(self.profiles)
        
        return profile
    
    def get_demo_response(self, scam_type, response_number):
        """Get a pre-written response for the demo"""
        responses = self.demo_responses.get(scam_type, [
            "I'm sorry, I don't understand. Could you explain that again?",
            "This is very confusing. Let me think about this...",
            "I'm not sure what you mean. Can you speak more slowly?",
            "Hold on, I need to get my glasses to think about this better.",
            "I think I need to ask my family about this first..."
        ])
        
        if response_number < len(responses):
            return responses[response_number]
        else:
            return random.choice(responses)
    
    def add_personality_touches(self, response, profile):
        """Add personality touches to the response"""
        age = profile['basic_info']['age']
        traits = profile.get('conversation_traits', {})
        
        # Add hesitations for elderly
        if age >= 70 and random.random() < 0.3:
            hesitations = ["Um...", "Well...", "Let me see...", "Oh..."]
            response = random.choice(hesitations) + " " + response
        
        # Add hearing issues
        if traits.get('hearing') == 'poor' and random.random() < 0.2:
            response = "What did you say? " + response
        
        # Add common phrases
        common_phrases = traits.get('common_phrases', [])
        if common_phrases and random.random() < 0.2:
            phrase = random.choice(common_phrases[:3])
            response = phrase + "... " + response
        
        return response
    
    def run_demo_conversation(self):
        """Run an interactive demo conversation"""
        print("\n🎭 Scammer Deceiver Demo")
        print("=" * 40)
        print("This demo shows how the AI responds to scammers")
        print("You can play the role of a scammer, or watch an automated demo")
        print()
        
        mode = input("Choose mode:\n1. Interactive (you play the scammer)\n2. Automated demo\nChoice (1/2): ").strip()
        
        if mode == "1":
            self.run_interactive_demo()
        else:
            self.run_automated_demo()
    
    def run_interactive_demo(self):
        """Run interactive demo where user plays the scammer"""
        print("\n🎯 Interactive Demo Mode")
        print("You play the scammer, the AI will respond as a confused victim")
        print("Type 'quit' to end the demo\n")
        
        # Select profile
        self.current_profile = self.select_profile()
        basic = self.current_profile['basic_info']
        
        print(f"🎭 AI is playing: {basic['first_name']} {basic['last_name']}")
        print(f"📊 Age: {basic['age']}, Job: {self.current_profile.get('employment', {}).get('job_title', 'Unknown')}")
        print("\n" + "="*50)
        
        response_count = 0
        
        # AI answers the phone
        print(f"📞 *phone rings*")
        time.sleep(1)
        print(f"🎭 {basic['first_name']}: Hello?")
        
        while True:
            # Get scammer input
            scammer_input = input("\n🔴 Scammer: ").strip()
            
            if scammer_input.lower() in ['quit', 'exit', 'stop']:
                print(f"\n🎭 {basic['first_name']}: Well, I have to go now. Goodbye!")
                break
            
            if not scammer_input:
                continue
            
            # Detect scam type and generate response
            scam_type = self.detect_scam_type(scammer_input)
            
            # Add realistic delay
            print("🤔 *thinking*...")
            time.sleep(random.uniform(1, 3))
            
            # Get demo response
            base_response = self.get_demo_response(scam_type, response_count)
            
            # Add personality touches
            final_response = self.add_personality_touches(base_response, self.current_profile)
            
            print(f"🎭 {basic['first_name']}: {final_response}")
            
            response_count += 1
            
            # End after too many exchanges for demo purposes
            if response_count >= 8:
                print(f"\n🎭 {basic['first_name']}: I think I need to go now. This is all very confusing...")
                break
        
        print(f"\n✅ Demo completed! The AI kept the conversation going for {response_count} exchanges.")
    
    def run_automated_demo(self):
        """Run automated demo with pre-scripted conversation"""
        print("\n🤖 Automated Demo Mode")
        print("Watch a realistic conversation between a scammer and the AI")
        print()
        
        # Select profile and scammer opener
        self.current_profile = self.select_profile()
        basic = self.current_profile['basic_info']
        scammer_opener = random.choice(self.scammer_openers)
        scam_type = self.detect_scam_type(scammer_opener)
        
        print(f"🎭 AI Profile: {basic['first_name']} {basic['last_name']}, {basic['age']} years old")
        print(f"🎯 Detected Scam: {scam_type.replace('_', ' ').title()}")
        print(f"📊 Employment: {self.current_profile.get('employment', {}).get('job_title', 'Unknown')}")
        print("\n" + "="*60)
        
        # Simulate conversation
        print("📞 *phone rings*")
        time.sleep(2)
        print(f"🎭 {basic['first_name']}: Hello?")
        time.sleep(2)
        
        print(f"\n🔴 Scammer: {scammer_opener}")
        time.sleep(3)
        
        # Generate 5-6 exchanges
        for i in range(5):
            base_response = self.get_demo_response(scam_type, i)
            final_response = self.add_personality_touches(base_response, self.current_profile)
            
            print(f"🎭 {basic['first_name']}: {final_response}")
            time.sleep(3)
            
            # Generate scammer follow-up
            if i < 4:  # Don't generate scammer response for last exchange
                scammer_followups = {
                    'tech_support': [
                        "Ma'am, this is very urgent. You need to turn on your computer right now.",
                        "The virus is spreading to other computers. Can you see the computer screen?",
                        "I need you to press the Windows key and R at the same time.",
                        "Now I need you to type 'teamviewer' so I can fix your computer."
                    ],
                    'irs': [
                        "Ma'am, you owe $3,847 in back taxes. You need to pay immediately.",
                        "If you don't pay today, the police will come to arrest you.",
                        "You need to buy iTunes gift cards to pay the fine.",
                        "Go to the store right now and buy $500 in gift cards."
                    ],
                    'grandparent': [
                        "Grandma, I need $2,000 for bail money right away.",
                        "You can't tell mom and dad, they'll be so disappointed in me.",
                        "I need you to wire the money to this address immediately.",
                        "Please grandma, I'm scared and I need your help right now."
                    ]
                }
                
                followups = scammer_followups.get(scam_type, [
                    "You need to act quickly before it's too late.",
                    "This is very urgent, ma'am. Time is running out.",
                    "I need you to follow my instructions exactly.",
                    "Can you do what I'm asking you to do right now?"
                ])
                
                if i < len(followups):
                    scammer_response = followups[i]
                else:
                    scammer_response = random.choice(followups)
                
                time.sleep(2)
                print(f"\n🔴 Scammer: {scammer_response}")
                time.sleep(2)
        
        print(f"\n🎭 {basic['first_name']}: Well, I think I need to talk to my family about this first...")
        print("🔴 Scammer: *hangs up in frustration*")
        
        print("\n" + "="*60)
        print("✅ Demo completed!")
        print(f"🕒 Time wasted: ~{random.randint(8, 15)} minutes")
        print("🎯 The AI successfully kept the scammer engaged with confused but interested responses!")
        print("💡 In a real scenario, this conversation could go on much longer...")

def main():
    """Main demo function"""
    demo = ScammerDeceiverDemo()
    demo.run_demo_conversation()

if __name__ == "__main__":
    main()
