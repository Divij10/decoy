"""
Scammer Deceiver - AI Voice System for Wasting Scammers' Time
Uses realistic AI voice and conversation patterns to keep scammers engaged
"""

import json
import random
import time
import os
import asyncio
from typing import Dict, List, Optional
import openai

# Optional imports - make ElevenLabs optional
try:
    from elevenlabs.client import ElevenLabs
    from elevenlabs import VoiceSettings
    ELEVENLABS_AVAILABLE = True
except ImportError:
    try:
        # Fallback to older API
        from elevenlabs import generate, set_api_key, voices
        ELEVENLABS_AVAILABLE = True
        ELEVENLABS_OLD_API = True
    except ImportError:
        ELEVENLABS_AVAILABLE = False
        print("⚠️  ElevenLabs not available - voice generation disabled")

try:
    import speech_recognition as sr
    from pydub import AudioSegment
    from pydub.playback import play
    AUDIO_AVAILABLE = True
except ImportError:
    AUDIO_AVAILABLE = False
    print("⚠️  Audio libraries not available - voice input/output disabled")

import io

class ScammerDeceiver:
    def __init__(self, openai_api_key: str, elevenlabs_api_key: str = None):
        """Initialize the scammer deceiver with API keys"""
        self.openai_client = openai.OpenAI(api_key=openai_api_key)
        
        # Set up ElevenLabs if available and key provided
        if ELEVENLABS_AVAILABLE and elevenlabs_api_key and elevenlabs_api_key != "dummy":
            try:
                self.elevenlabs_client = ElevenLabs(api_key=elevenlabs_api_key)
                self.elevenlabs_enabled = True
            except:
                # Fallback to old API
                try:
                    set_api_key(elevenlabs_api_key)
                    self.elevenlabs_client = None
                    self.elevenlabs_enabled = True
                except:
                    self.elevenlabs_enabled = False
        else:
            self.elevenlabs_enabled = False
            self.elevenlabs_client = None
        
        # Load fake profiles dataset
        self.profiles = self.load_profiles()
        self.current_profile = None
        self.conversation_history = []
        
        # Voice settings for realistic speech
        self.voice_settings = {
            'stability': 0.7,
            'similarity_boost': 0.8,
            'style': 0.3,
            'use_speaker_boost': True
        }
        
        # Conversation state
        self.conversation_state = {
            'scammer_type': None,  # 'tech_support', 'irs', 'grandparent', 'romance', etc.
            'engagement_level': 'high',
            'suspicion_raised': False,
            'time_wasted': 0,
            'key_info_shared': []
        }
        
        # Speech recognition (only if audio available)
        if AUDIO_AVAILABLE:
            self.recognizer = sr.Recognizer()
            self.microphone = sr.Microphone()
            # Optimize for voice activity detection
            self.recognizer.energy_threshold = 200  # Lower threshold = more sensitive
            self.recognizer.pause_threshold = 1.2   # Wait 1.2 seconds of silence before stopping
            self.recognizer.dynamic_energy_threshold = True  # Auto-adjust to ambient noise
        else:
            self.recognizer = None
            self.microphone = None
        
    def load_profiles(self) -> List[Dict]:
        """Load fake profiles from dataset"""
        try:
            with open('fake_profiles_dataset.json', 'r') as f:
                data = json.load(f)
                return data['profiles']
        except FileNotFoundError:
            print("Warning: No profiles dataset found. Run dataset_generator.py first.")
            return []
    
    def select_random_profile(self) -> Dict:
        """Select a random profile for this conversation"""
        if not self.profiles:
            # Fallback profile if dataset not available
            return {
                'basic_info': {'first_name': 'Margaret', 'last_name': 'Johnson', 'age': 72},
                'conversation_traits': {
                    'speech_pace': 'slow',
                    'tech_savvy': 'low',
                    'suspicion_level': 'medium',
                    'chattiness': 'high',
                    'hearing': 'poor',
                    'common_phrases': ["Oh my goodness", "What did you say?", "Hold on, dear"]
                }
            }
        
        # Weight selection towards elderly profiles (primary scammer targets)
        elderly_profiles = [p for p in self.profiles if p['basic_info']['age'] >= 65]
        if elderly_profiles and random.random() < 0.8:
            return random.choice(elderly_profiles)
        else:
            return random.choice(self.profiles)
    
    def detect_scammer_type(self, scammer_message: str) -> str:
        """Detect what type of scam is being attempted"""
        message_lower = scammer_message.lower()
        
        if any(word in message_lower for word in ['computer', 'virus', 'microsoft', 'windows', 'tech support']):
            return 'tech_support'
        elif any(word in message_lower for word in ['irs', 'tax', 'refund', 'government', 'audit']):
            return 'irs'
        elif any(word in message_lower for word in ['grandson', 'granddaughter', 'jail', 'arrested', 'bail']):
            return 'grandparent'
        elif any(word in message_lower for word in ['social security', 'medicare', 'benefits']):
            return 'social_security'
        elif any(word in message_lower for word in ['bank', 'account', 'fraud', 'suspicious activity']):
            return 'bank_fraud'
        elif any(word in message_lower for word in ['lottery', 'winner', 'prize', 'congratulations']):
            return 'lottery'
        else:
            return 'unknown'
    
    def generate_realistic_response(self, scammer_message: str) -> str:
        """Generate a realistic response based on the current profile and scam type"""
        
        if not self.current_profile:
            self.current_profile = self.select_random_profile()
            print(f"Selected profile: {self.current_profile['basic_info']['first_name']} {self.current_profile['basic_info']['last_name']}, age {self.current_profile['basic_info']['age']}")
        
        # Handle edge cases first
        edge_case_response = self.handle_edge_cases(scammer_message)
        if edge_case_response:
            return edge_case_response
        
        # Detect scammer type if not already detected
        if not self.conversation_state['scammer_type']:
            self.conversation_state['scammer_type'] = self.detect_scammer_type(scammer_message)
            print(f"Detected scam type: {self.conversation_state['scammer_type']}")
        
        # Add human-like behaviors
        human_behavior = self.add_human_behaviors()
        
        # Build context for GPT
        profile_context = self.build_profile_context()
        scam_context = self.build_scam_context()
        conversation_context = self.build_conversation_context()
        
        system_prompt = f"""You are {self.current_profile['basic_info']['first_name']} {self.current_profile['basic_info']['last_name']}, a {self.current_profile['basic_info']['age']}-year-old person.

{profile_context}

{scam_context}

{conversation_context}

{human_behavior}

CRITICAL INSTRUCTIONS:
1. Respond naturally like a real person - conversational and believable
2. NEVER repeat yourself or restart the conversation 
3. Build on what's already been discussed - remember the conversation flow
4. Keep responses short (1-2 sentences) and natural
5. Don't be overly suspicious immediately - be naturally trusting at first
6. If confused, ask specific questions about what they just said
7. Show mild curiosity mixed with some caution
8. Use age-appropriate language and reactions
9. If they ask for information, ask why they need it (normal response)
10. Sound like a real person having a phone conversation
11. If there's a BACKGROUND_SOUND, DISTRACTION, MEMORY, PHYSICAL, HEARING, TANGENT, STORY, or TECH_CONFUSION note above, incorporate it naturally into your response

Respond naturally as this person would, continuing the conversation from where it left off."""

        try:
            response = self.openai_client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": scammer_message}
                ],
                max_tokens=200,
                temperature=0.8
            )
            
            generated_response = response.choices[0].message.content
            
            # Add realistic hesitations and filler words
            generated_response = self.add_realistic_speech_patterns(generated_response)
            
            # Log conversation for context
            self.conversation_history.append({
                'timestamp': time.time(),
                'scammer': scammer_message,
                'response': generated_response
            })
            
            return generated_response
            
        except Exception as e:
            print(f"Error generating response: {e}")
            return self.get_fallback_response(scammer_message)
    
    def build_profile_context(self) -> str:
        """Build context about the current profile"""
        profile = self.current_profile
        basic = profile['basic_info']
        traits = profile.get('conversation_traits', {})
        
        context = f"""PROFILE DETAILS:
- Name: {basic['first_name']} {basic['last_name']}
- Age: {basic['age']}
- Speech pace: {traits.get('speech_pace', 'normal')}
- Tech savviness: {traits.get('tech_savvy', 'medium')}
- Hearing: {traits.get('hearing', 'good')}
- Chattiness: {traits.get('chattiness', 'medium')}"""

        if 'employment' in profile:
            context += f"\n- Job: {profile['employment']['job_title']} ({profile['employment']['status']})"
        
        if 'family' in profile and 'children' in profile['family']:
            context += f"\n- Has {len(profile['family']['children'])} children"
            
        if 'family' in profile and 'grandchildren' in profile['family']:
            context += f"\n- Has {len(profile['family']['grandchildren'])} grandchildren"
        
        if 'personal' in profile and 'hobbies' in profile['personal']:
            context += f"\n- Hobbies: {', '.join(profile['personal']['hobbies'])}"
        
        common_phrases = traits.get('common_phrases', [])
        if common_phrases:
            context += f"\n- Common phrases: {', '.join(common_phrases[:3])}"
            
        return context
    
    def build_scam_context(self) -> str:
        """Build context about the detected scam type"""
        scam_type = self.conversation_state['scammer_type']
        
        scam_contexts = {
            'tech_support': "The scammer is pretending to be from tech support, claiming there's a virus or problem with your computer. Show confusion about computers but gradual interest.",
            'irs': "The scammer is pretending to be from the IRS or government, claiming tax problems. Show worry about getting in trouble but confusion about the process.",
            'grandparent': "The scammer is pretending your grandchild is in trouble and needs money. Show extreme concern but ask lots of questions about details.",
            'social_security': "The scammer claims there's a problem with your Social Security benefits. Show concern about losing benefits but confusion about the process.",
            'bank_fraud': "The scammer claims there's fraudulent activity on your bank account. Show worry but ask for clarification and verification.",
            'lottery': "The scammer claims you've won a lottery or prize. Show excitement but confusion about how you entered.",
            'unknown': "The scammer's approach is unclear. Be generally confused and ask them to explain what they want."
        }
        
        return scam_contexts.get(scam_type, scam_contexts['unknown'])
    
    def build_conversation_context(self) -> str:
        """Build context from conversation history"""
        if not self.conversation_history:
            return "This is the beginning of the conversation. You just answered the phone."
        
        recent_history = self.conversation_history[-5:]  # Last 5 exchanges for better context
        context = "CONVERSATION SO FAR:\n"
        for i, entry in enumerate(recent_history, 1):
            context += f"{i}. Caller: {entry['scammer']}\n   You responded: {entry['response']}\n"
        
        context += "\nIMPORTANT: Continue this conversation naturally. Don't repeat yourself or restart. Build on what's already been said."
        return context
    
    def add_realistic_speech_patterns(self, response: str) -> str:
        """Add realistic speech patterns and hesitations"""
        profile = self.current_profile
        traits = profile.get('conversation_traits', {})
        age = profile['basic_info']['age']
        
        # Make it more natural - less forced patterns
        modified_response = response
        
        # Add natural filler words occasionally (much less frequent)
        if age >= 70 and random.random() < 0.15:  # Reduced from 30% to 15%
            natural_fillers = ["Well", "Um", "Let me think", "Oh", "Hmm"]
            if not modified_response.startswith(tuple(natural_fillers)):
                filler = random.choice(natural_fillers)
                modified_response = f"{filler}, {modified_response.lower()}"
        
        # Add realistic interruptions based on personality
        if traits.get('chattiness') == 'high' and random.random() < 0.1:
            # Add natural tangents
            tangents = [
                "You know, this reminds me of when my neighbor...",
                "Oh, speaking of that, my grandson always says...",
                "That's interesting because just yesterday..."
            ]
            if random.random() < 0.5:
                modified_response = modified_response + " " + random.choice(tangents)
        
        # Add memory lapses for very elderly
        if age >= 75 and random.random() < 0.1:
            memory_phrases = [
                "Now what was I saying?",
                "Where did I put my glasses?",
                "What were we talking about again?"
            ]
            if random.random() < 0.5:
                modified_response = modified_response + " " + random.choice(memory_phrases)
        
        return modified_response
    
    def get_fallback_response(self, scammer_message: str) -> str:
        """Fallback responses if AI fails"""
        fallbacks = [
            "I'm sorry, could you repeat that? I didn't quite understand.",
            "Hold on, let me get my glasses so I can think about this better.",
            "Oh my, this is all very confusing. Can you explain it more simply?",
            "I'm not very good with these things. Could you speak a bit slower?",
            "Let me make sure I understand... you're saying what exactly?"
        ]
        return random.choice(fallbacks)
    
    def handle_edge_cases(self, scammer_message: str) -> Optional[str]:
        """Handle edge cases like unclear speech, interruptions, etc."""
        message = scammer_message.strip().lower()
        
        # Handle very short or unclear messages
        if len(message) < 3 or message in ['hi', 'hello', 'hey', 'um', 'uh', 'unclear_speech_detected']:
            if message == 'unclear_speech_detected':
                responses = [
                    "I'm sorry, I didn't catch what you said. Can you repeat that?",
                    "Hello? I'm having trouble hearing you clearly.",
                    "Could you speak up? I didn't understand what you said.",
                    "I'm sorry, the connection seems poor. What did you say?"
                ]
            else:
                responses = [
                    "Hello? Who is this?",
                    "Yes, hello?",
                    "I'm sorry, I didn't catch that. Who's calling?",
                    "Hello there, can you speak up please?"
                ]
            return random.choice(responses)
        
        # Handle incomplete sentences (common with voice recognition)
        if message.endswith(('the', 'a', 'an', 'and', 'or', 'but', 'so', 'can', 'could', 'would', 'should')):
            responses = [
                "I'm sorry, I think you got cut off. Can you repeat that?",
                "Hello? Are you still there?",
                "I didn't hear the end of what you said. Could you say that again?",
                "Sorry, I think the line cut out. What were you saying?"
            ]
            return random.choice(responses)
        
        # Handle aggressive or rude language
        if any(word in message for word in ['hurry', 'quickly', 'now', 'immediately', 'urgent']):
            if random.random() < 0.3:  # 30% chance to react to pressure
                responses = [
                    "Slow down there, young man. What's the rush?",
                    "Hold on, I don't like being rushed. What's this about?",
                    "Now wait a minute, why are you in such a hurry?",
                    "I don't appreciate being pressured. Explain yourself."
                ]
                return random.choice(responses)
        
        # Handle repeated questions (scammer getting frustrated)
        if len(self.conversation_history) >= 2:
            last_two = [entry['scammer'].lower() for entry in self.conversation_history[-2:]]
            if any(message in prev for prev in last_two):
                responses = [
                    "You already asked me that. I'm getting confused.",
                    "Didn't we just talk about this? My memory isn't what it used to be.",
                    "I think you asked me this before. Can you be more patient with me?",
                    "You're repeating yourself, dear. I'm trying to keep up."
                ]
                return random.choice(responses)
        
        return None
    
    def add_human_behaviors(self) -> str:
        """Add realistic human behaviors and interruptions"""
        if not self.current_profile:
            return ""
        
        age = self.current_profile['basic_info']['age']
        traits = self.current_profile.get('conversation_traits', {})
        behaviors = []
        
        # Age-related behaviors
        if age >= 70:
            if random.random() < 0.15:  # 15% chance
                behaviors.extend([
                    "BACKGROUND_SOUND: *coughing*",
                    "BACKGROUND_SOUND: *clearing throat*",
                    "DISTRACTION: Wait, let me turn down the TV.",
                    "DISTRACTION: Hold on, someone's at the door.",
                    "MEMORY: Now what were we talking about?",
                    "PHYSICAL: Let me get my glasses.",
                    "PHYSICAL: Hold on, I need to sit down."
                ])
        
        # Hearing issues
        if traits.get('hearing') == 'poor' and random.random() < 0.2:
            behaviors.extend([
                "HEARING: What was that? Can you speak louder?",
                "HEARING: I'm having trouble hearing you.",
                "HEARING: This phone connection isn't very good."
            ])
        
        # Chatty personality
        if traits.get('chattiness') == 'high' and random.random() < 0.25:
            behaviors.extend([
                "TANGENT: That reminds me of my grandson...",
                "TANGENT: You know, back in my day...",
                "TANGENT: Speaking of which, my neighbor just told me...",
                "STORY: That's funny, just yesterday I was..."
            ])
        
        # Technology confusion
        if traits.get('tech_savvy') == 'low' and random.random() < 0.2:
            behaviors.extend([
                "TECH_CONFUSION: I don't understand all this computer stuff.",
                "TECH_CONFUSION: Technology is so complicated these days.",
                "TECH_CONFUSION: My grandkid usually helps me with these things."
            ])
        
        if behaviors:
            return random.choice(behaviors)
        return ""
    
    def generate_speech(self, text: str) -> bytes:
        """Generate realistic speech audio from text"""
        # Try OpenAI TTS first (best quality and most realistic)
        try:
            return self.generate_openai_speech(text)
        except Exception as e:
            print(f"Error with OpenAI TTS: {e}")
            print("Trying ElevenLabs fallback...")
        
        # Try ElevenLabs as fallback if available
        if self.elevenlabs_enabled:
            try:
                # Select appropriate voice based on profile
                voice_name = self.select_voice()
                
                if self.elevenlabs_client:
                    # Use new API
                    voice_settings = VoiceSettings(
                        stability=0.7,
                        similarity_boost=0.8,
                        style=0.3,
                        use_speaker_boost=True
                    )
                    
                    audio = self.elevenlabs_client.generate(
                        text=text,
                        voice=voice_name,
                        model="eleven_monolingual_v1",
                        voice_settings=voice_settings
                    )
                    
                    # Convert generator to bytes if needed
                    if hasattr(audio, '__iter__') and not isinstance(audio, bytes):
                        audio_bytes = b"".join(audio)
                        return audio_bytes
                    else:
                        return audio
                else:
                    # Use old API
                    audio = generate(
                        text=text,
                        voice=voice_name,
                        model="eleven_monolingual_v1",
                        stream=False
                    )
                    return audio
                
            except Exception as e:
                print(f"Error with ElevenLabs: {e}")
                print("Falling back to system text-to-speech...")
        
        # Final fallback to system text-to-speech
        return self.generate_system_speech(text)
    
    def generate_openai_speech(self, text: str) -> bytes:
        """Generate speech using OpenAI's TTS API with human-like features"""
        try:
            # Select appropriate voice based on profile
            voice_name = self.select_openai_voice()
            
            # Add human-like elements to the text
            humanized_text = self.add_human_speech_elements(text)
            
            # Calculate speed based on profile
            speech_speed = self.calculate_speech_speed()
            
            # Generate speech using OpenAI's highest quality model
            response = self.openai_client.audio.speech.create(
                model="tts-1-hd",  # Higher quality model
                voice=voice_name,
                input=humanized_text,
                speed=speech_speed
            )
            
            # Get the audio content
            audio_content = response.content
            
            print(f"🔊 Generated HD speech using OpenAI voice: {voice_name} (speed: {speech_speed})")
            return audio_content
            
        except Exception as e:
            print(f"Error generating OpenAI speech: {e}")
            raise e
    
    def add_human_speech_elements(self, text: str) -> str:
        """Add subtle human-like speech elements based on profile"""
        if not self.current_profile:
            return text
        
        age = self.current_profile['basic_info']['age']
        traits = self.current_profile.get('conversation_traits', {})
        
        # Keep it mostly natural - only add subtle elements
        humanized = text
        
        # Very occasionally add natural hesitations for elderly (much less frequent)
        if age >= 70 and random.random() < 0.1:  # Only 10% chance, was 30%
            if random.random() < 0.5:
                humanized = "Um, " + humanized
            else:
                humanized = "Well, " + humanized
        
        # Only add hearing issues very rarely and naturally
        if traits.get('hearing') == 'poor' and random.random() < 0.15:
            if '?' in humanized:
                humanized = humanized.replace('?', '? Sorry, could you repeat that?', 1)
        
        return humanized
    
    def calculate_speech_speed(self) -> float:
        """Calculate natural speech speed based on profile"""
        if not self.current_profile:
            return 1.0
        
        age = self.current_profile['basic_info']['age']
        traits = self.current_profile.get('conversation_traits', {})
        
        # Base speed adjustments by age
        if age >= 80:
            base_speed = 0.85  # Much slower for very elderly
        elif age >= 70:
            base_speed = 0.9   # Slower for elderly
        elif age >= 60:
            base_speed = 0.95  # Slightly slower
        else:
            base_speed = 1.0   # Normal speed
        
        # Adjust for hearing issues
        if traits.get('hearing') == 'poor':
            base_speed *= 0.9  # Even slower if hearing impaired
        
        # Adjust for speech pace trait
        pace = traits.get('speech_pace', 'normal')
        if pace == 'slow':
            base_speed *= 0.85
        elif pace == 'fast':
            base_speed *= 1.1
        
        # Keep within reasonable bounds
        return max(0.75, min(1.25, base_speed))
    
    def select_openai_voice(self) -> str:
        """Select appropriate OpenAI voice based on current profile"""
        if not self.current_profile:
            return "nova"  # Default female voice
        
        age = self.current_profile['basic_info']['age']
        gender = self.current_profile['basic_info']['gender']
        traits = self.current_profile.get('conversation_traits', {})
        
        # OpenAI voices with characteristics:
        # alloy - neutral, versatile
        # echo - male, clear  
        # fable - male, warm, older
        # onyx - male, deep, younger
        # nova - female, warm, mature
        # shimmer - female, soft, younger
        
        if gender == 'female':
            if age >= 75:
                return "nova"    # Warmer, more mature female voice for elderly
            elif age >= 50:
                # Mix it up for middle-aged women
                return random.choice(["nova", "alloy"])
            else:
                return "shimmer" # Softer, younger female voice
        else:
            if age >= 75:
                return "fable"   # Warm, older-sounding male voice
            elif age >= 50:
                # Mix it up for middle-aged men  
                return random.choice(["fable", "echo"])
            else:
                return random.choice(["onyx", "echo"])  # Younger male voices
        
        # Note: We could also consider traits like:
        # - chattiness: might affect voice selection
        # - hearing: already handled in speech speed
        # - tech_savvy: could influence voice choice
    
    def generate_system_speech(self, text: str) -> bytes:
        """Generate speech using system text-to-speech (macOS)"""
        import subprocess
        import tempfile
        import os
        
        try:
            # Create temporary file for audio
            with tempfile.NamedTemporaryFile(suffix='.aiff', delete=False) as temp_file:
                temp_path = temp_file.name
            
            # Select appropriate voice for macOS
            system_voice = self.select_system_voice()
            
            # Use macOS 'say' command to generate speech
            cmd = ['say', '-v', system_voice, '-o', temp_path, text]
            result = subprocess.run(cmd, capture_output=True, text=True)
            
            if result.returncode == 0:
                # Read the generated audio file
                with open(temp_path, 'rb') as f:
                    audio_data = f.read()
                
                # Clean up temp file
                os.unlink(temp_path)
                
                print(f"🔊 Generated speech using system voice: {system_voice}")
                return audio_data
            else:
                print(f"Error with system TTS: {result.stderr}")
                return None
                
        except Exception as e:
            print(f"Error generating system speech: {e}")
            return None
    
    def select_system_voice(self) -> str:
        """Select appropriate system voice based on current profile"""
        if not self.current_profile:
            return "Alex"  # Default voice
        
        age = self.current_profile['basic_info']['age']
        gender = self.current_profile['basic_info']['gender']
        
        # Map to available macOS voices
        if gender == 'female':
            if age >= 65:
                return "Victoria"  # Older female voice
            else:
                return "Samantha"  # Default female voice
        else:
            if age >= 65:
                return "Fred"      # Older male voice  
            else:
                return "Alex"      # Default male voice
    
    def select_voice(self) -> str:
        """Select appropriate voice based on current profile"""
        if not self.current_profile:
            return "Dorothy"  # Default elderly female voice
        
        age = self.current_profile['basic_info']['age']
        gender = self.current_profile['basic_info']['gender']
        
        # Voice selection based on age and gender
        if age >= 65:
            if gender == 'female':
                return "Dorothy"  # Elderly female
            else:
                return "Antoni"   # Elderly male
        elif age >= 40:
            if gender == 'female':
                return "Bella"    # Middle-aged female
            else:
                return "Josh"     # Middle-aged male
        else:
            if gender == 'female':
                return "Elli"     # Young female
            else:
                return "Adam"     # Young male
    
    def listen_for_scammer(self, timeout: int = 30) -> str:
        """Listen for scammer's voice input with voice activity detection"""
        if not AUDIO_AVAILABLE:
            print("🔇 Audio input disabled (speech recognition not available)")
            return ""
            
        try:
            with self.microphone as source:
                print("🎤 Listening... (speak whenever you're ready)")
                # Adjust for ambient noise
                self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
                
                # Use voice activity detection - stops when you stop talking
                audio = self.recognizer.listen(
                    source,
                    timeout=10,  # Wait up to 10 seconds for speech to start
                    phrase_time_limit=None  # No limit - will stop when you stop talking
                )
            
            print("🔄 Processing what you said...")
            
            # Recognize speech with better error handling
            try:
                scammer_message = self.recognizer.recognize_google(audio, language='en-US')
                print(f"🔴 You said: '{scammer_message}'")
                return scammer_message.strip()
            except sr.UnknownValueError:
                # Try alternative recognition methods
                try:
                    # Try with different settings
                    scammer_message = self.recognizer.recognize_google(audio, language='en-US', show_all=False)
                    print(f"🔴 You said: '{scammer_message}'")
                    return scammer_message.strip()
                except:
                    # Return a partial result that triggers edge case handling
                    print("⚠️  Unclear speech detected")
                    return "unclear_speech_detected"
            
        except sr.WaitTimeoutError:
            print("⏰ No speech detected - speak to continue")
            return ""
        except sr.RequestError as e:
            print(f"❌ Speech recognition error: {e}")
            return ""
    
    def play_response(self, audio_bytes: bytes):
        """Play the generated audio response"""
        if audio_bytes:
            try:
                audio_segment = AudioSegment.from_mp3(io.BytesIO(audio_bytes))
                play(audio_segment)
            except Exception as e:
                print(f"Error playing audio: {e}")
    
    def add_realistic_delay(self):
        """Add realistic delays to simulate human thinking/reaction time"""
        profile = self.current_profile
        if profile:
            age = profile['basic_info']['age']
            # Older people typically respond slower
            if age >= 70:
                delay = random.uniform(2, 5)
            elif age >= 50:
                delay = random.uniform(1, 3)
            else:
                delay = random.uniform(0.5, 2)
        else:
            delay = random.uniform(1, 3)
        
        print(f"Thinking for {delay:.1f} seconds...")
        time.sleep(delay)
    
    async def handle_conversation(self, duration_minutes: int = 30):
        """Main conversation loop"""
        print(f"Starting scammer deception session for {duration_minutes} minutes...")
        print("Say 'STOP_DECEPTION' to end the session early")
        
        start_time = time.time()
        end_time = start_time + (duration_minutes * 60)
        
        while time.time() < end_time:
            try:
                # Listen for scammer
                scammer_message = self.listen_for_scammer()
                
                if not scammer_message:
                    continue
                
                # Check for stop command
                if "STOP_DECEPTION" in scammer_message.upper():
                    print("Stopping deception session...")
                    break
                
                # Add realistic delay
                self.add_realistic_delay()
                
                # Generate response
                response_text = self.generate_realistic_response(scammer_message)
                print(f"Responding: {response_text}")
                
                # Generate and play speech
                audio = self.generate_speech(response_text)
                if audio:
                    self.play_response(audio)
                else:
                    print("(Audio generation failed - would speak response)")
                
                # Log conversation
                self.conversation_history.append({
                    'timestamp': time.time(),
                    'scammer': scammer_message,
                    'response': response_text
                })
                
                # Update time wasted
                self.conversation_state['time_wasted'] = time.time() - start_time
                
            except KeyboardInterrupt:
                print("\nSession interrupted by user")
                break
            except Exception as e:
                print(f"Error in conversation loop: {e}")
                continue
        
        # Session summary
        total_time = time.time() - start_time
        print(f"\nSession completed!")
        print(f"Time wasted: {total_time/60:.1f} minutes")
        print(f"Exchanges: {len(self.conversation_history)}")
        print(f"Scam type detected: {self.conversation_state['scammer_type']}")
        
        # Save conversation log
        self.save_conversation_log()
    
    def save_conversation_log(self):
        """Save conversation log for analysis"""
        log_data = {
            'session_date': time.strftime('%Y-%m-%d %H:%M:%S'),
            'profile_used': self.current_profile,
            'conversation_state': self.conversation_state,
            'conversation_history': self.conversation_history,
            'total_time_wasted': self.conversation_state['time_wasted']
        }
        
        filename = f"scammer_log_{int(time.time())}.json"
        with open(filename, 'w') as f:
            json.dump(log_data, f, indent=2)
        
        print(f"Conversation log saved to {filename}")

# Example usage
if __name__ == "__main__":
    import os
    from dotenv import load_dotenv
    
    load_dotenv()
    
    # Get API keys from environment variables
    openai_key = os.getenv('OPENAI_API_KEY')
    elevenlabs_key = os.getenv('ELEVENLABS_API_KEY')
    
    if not openai_key or not elevenlabs_key:
        print("Please set OPENAI_API_KEY and ELEVENLABS_API_KEY environment variables")
        print("Create a .env file with:")
        print("OPENAI_API_KEY=your_openai_key")
        print("ELEVENLABS_API_KEY=your_elevenlabs_key")
        exit(1)
    
    # Create deceiver instance
    deceiver = ScammerDeceiver(openai_key, elevenlabs_key)
    
    # Start conversation
    asyncio.run(deceiver.handle_conversation(duration_minutes=30))
