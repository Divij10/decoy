"""
Call Handler - Automatically answers calls and routes them to the scammer deceiver
Uses Twilio for phone integration and call management
"""

import asyncio
import json
import os
from typing import Optional
from twilio.rest import Client
from twilio.twiml.voice_response import VoiceResponse, Gather
from fastapi import FastAPI, Request, Form
from fastapi.responses import Response
import uvicorn
from scammer_deceiver import ScammerDeceiver
import threading
import queue
import time

class CallHandler:
    def __init__(self, twilio_account_sid: str, twilio_auth_token: str, 
                 openai_api_key: str, elevenlabs_api_key: str):
        """Initialize call handler with API credentials"""
        self.twilio_client = Client(twilio_account_sid, twilio_auth_token)
        self.deceiver = ScammerDeceiver(openai_api_key, elevenlabs_api_key)
        
        # Call state management
        self.active_calls = {}
        self.call_queue = queue.Queue()
        
        # FastAPI app for webhook handling
        self.app = FastAPI(title="Scammer Deceiver Call Handler")
        self.setup_routes()
        
        # Settings
        self.settings = {
            'auto_answer': True,
            'screening_enabled': True,
            'max_call_duration': 30,  # minutes
            'webhook_url': None  # Set this to your public URL
        }
    
    def setup_routes(self):
        """Setup FastAPI routes for Twilio webhooks"""
        
        @self.app.post("/webhook/incoming")
        async def handle_incoming_call(request: Request):
            """Handle incoming call webhook from Twilio"""
            form_data = await request.form()
            call_sid = form_data.get('CallSid')
            from_number = form_data.get('From')
            to_number = form_data.get('To')
            
            print(f"Incoming call from {from_number} to {to_number}")
            
            # Check if we should answer this call
            if self.should_answer_call(from_number):
                return await self.answer_call(call_sid, from_number)
            else:
                return self.reject_call()
        
        @self.app.post("/webhook/gather")
        async def handle_gather(request: Request):
            """Handle speech input from caller"""
            form_data = await request.form()
            call_sid = form_data.get('CallSid')
            speech_result = form_data.get('SpeechResult', '')
            
            if call_sid in self.active_calls:
                return await self.process_caller_speech(call_sid, speech_result)
            else:
                return self.end_call()
        
        @self.app.post("/webhook/status")
        async def handle_call_status(request: Request):
            """Handle call status updates"""
            form_data = await request.form()
            call_sid = form_data.get('CallSid')
            call_status = form_data.get('CallStatus')
            
            if call_status in ['completed', 'busy', 'failed', 'no-answer']:
                self.cleanup_call(call_sid)
            
            return Response(content="OK", media_type="text/plain")
    
    def should_answer_call(self, from_number: str) -> bool:
        """Determine if we should answer this call (basic screening)"""
        if not self.settings['auto_answer']:
            return False
        
        # Basic screening logic
        if self.settings['screening_enabled']:
            # Check against known scammer patterns
            scammer_indicators = [
                # Common scammer area codes/prefixes
                from_number.startswith('+1800'),  # Toll-free numbers
                from_number.startswith('+1888'),
                from_number.startswith('+1877'),
                # Add more patterns as needed
            ]
            
            # For now, answer calls that might be scammers
            # In production, you might want more sophisticated screening
            return any(scammer_indicators) or True  # Answer all for testing
        
        return True
    
    async def answer_call(self, call_sid: str, from_number: str) -> Response:
        """Answer the call and start the deception process"""
        print(f"Answering call {call_sid} from {from_number}")
        
        # Initialize call state
        self.active_calls[call_sid] = {
            'from_number': from_number,
            'start_time': time.time(),
            'deceiver_profile': None,
            'conversation_count': 0
        }
        
        # Create initial TwiML response
        response = VoiceResponse()
        
        # Add a brief pause to seem more natural
        response.pause(length=2)
        
        # Initial greeting (will be customized based on detected scam type)
        response.say("Hello?", voice='alice', language='en-US')
        
        # Start gathering speech input
        gather = Gather(
            input='speech',
            action='/webhook/gather',
            speech_timeout=5,
            speech_model='experimental_conversations'
        )
        
        # Add a pause for the caller to respond
        gather.pause(length=1)
        response.append(gather)
        
        # If no speech detected, prompt again
        response.say("Hello? Is anyone there?", voice='alice', language='en-US')
        response.redirect('/webhook/gather')
        
        return Response(content=str(response), media_type="application/xml")
    
    def reject_call(self) -> Response:
        """Reject the call"""
        response = VoiceResponse()
        response.reject()
        return Response(content=str(response), media_type="application/xml")
    
    async def process_caller_speech(self, call_sid: str, speech_result: str) -> Response:
        """Process speech from the caller and generate response"""
        if not speech_result.strip():
            # No speech detected, prompt again
            response = VoiceResponse()
            response.say("I'm sorry, I didn't hear anything. Could you repeat that?", 
                        voice='alice', language='en-US')
            
            gather = Gather(
                input='speech',
                action='/webhook/gather',
                speech_timeout=5,
                speech_model='experimental_conversations'
            )
            response.append(gather)
            return Response(content=str(response), media_type="application/xml")
        
        print(f"Caller said: {speech_result}")
        
        # Check call duration and limits
        call_info = self.active_calls.get(call_sid, {})
        elapsed_time = time.time() - call_info.get('start_time', time.time())
        
        if elapsed_time > (self.settings['max_call_duration'] * 60):
            print(f"Call {call_sid} exceeded maximum duration, ending call")
            return self.end_call()
        
        # Generate response using the deceiver
        try:
            # Generate realistic response
            ai_response = self.deceiver.generate_realistic_response(speech_result)
            
            # Update conversation count
            call_info['conversation_count'] += 1
            
            # Create TwiML response
            response = VoiceResponse()
            
            # Add realistic delay
            pause_duration = self.calculate_response_delay()
            response.pause(length=pause_duration)
            
            # Speak the AI response
            response.say(ai_response, voice=self.get_voice_for_profile(), language='en-US')
            
            # Continue gathering input
            gather = Gather(
                input='speech',
                action='/webhook/gather',
                speech_timeout=10,  # Longer timeout to let scammer talk
                speech_model='experimental_conversations'
            )
            response.append(gather)
            
            # If no response, end call naturally
            response.say("Well, I think I need to go now. Goodbye!", 
                        voice=self.get_voice_for_profile(), language='en-US')
            response.hangup()
            
            print(f"AI Response: {ai_response}")
            return Response(content=str(response), media_type="application/xml")
            
        except Exception as e:
            print(f"Error processing speech: {e}")
            return self.handle_error_response()
    
    def calculate_response_delay(self) -> int:
        """Calculate realistic response delay based on profile"""
        if self.deceiver.current_profile:
            age = self.deceiver.current_profile['basic_info']['age']
            if age >= 70:
                return 3  # Longer pause for elderly
            elif age >= 50:
                return 2
            else:
                return 1
        return 2
    
    def get_voice_for_profile(self) -> str:
        """Get appropriate Twilio voice for current profile"""
        if not self.deceiver.current_profile:
            return 'alice'  # Default
        
        age = self.deceiver.current_profile['basic_info']['age']
        gender = self.deceiver.current_profile['basic_info']['gender']
        
        # Map to available Twilio voices
        if age >= 65:
            return 'alice' if gender == 'female' else 'man'
        else:
            return 'alice' if gender == 'female' else 'man'
    
    def handle_error_response(self) -> Response:
        """Handle errors with a natural response"""
        response = VoiceResponse()
        response.pause(length=2)
        response.say("I'm sorry, could you repeat that? I'm having trouble hearing you.", 
                    voice='alice', language='en-US')
        
        gather = Gather(
            input='speech',
            action='/webhook/gather',
            speech_timeout=5
        )
        response.append(gather)
        
        return Response(content=str(response), media_type="application/xml")
    
    def end_call(self) -> Response:
        """End the call naturally"""
        response = VoiceResponse()
        response.say("Well, I have to go now. Take care!", voice='alice', language='en-US')
        response.hangup()
        return Response(content=str(response), media_type="application/xml")
    
    def cleanup_call(self, call_sid: str):
        """Clean up call state when call ends"""
        if call_sid in self.active_calls:
            call_info = self.active_calls[call_sid]
            duration = time.time() - call_info['start_time']
            
            print(f"Call {call_sid} ended after {duration/60:.1f} minutes")
            print(f"Conversation exchanges: {call_info['conversation_count']}")
            
            # Save call log
            self.save_call_log(call_sid, call_info, duration)
            
            # Remove from active calls
            del self.active_calls[call_sid]
    
    def save_call_log(self, call_sid: str, call_info: dict, duration: float):
        """Save call log for analysis"""
        log_data = {
            'call_sid': call_sid,
            'from_number': call_info['from_number'],
            'start_time': call_info['start_time'],
            'duration_seconds': duration,
            'duration_minutes': duration / 60,
            'conversation_exchanges': call_info['conversation_count'],
            'profile_used': self.deceiver.current_profile,
            'scam_type_detected': self.deceiver.conversation_state.get('scammer_type'),
            'conversation_history': self.deceiver.conversation_history
        }
        
        filename = f"call_log_{call_sid}_{int(time.time())}.json"
        with open(filename, 'w') as f:
            json.dump(log_data, f, indent=2)
        
        print(f"Call log saved to {filename}")
    
    def setup_phone_number(self, phone_number: str, webhook_url: str):
        """Configure Twilio phone number with webhooks"""
        try:
            # Update phone number configuration
            phone_number_resource = self.twilio_client.incoming_phone_numbers.list(
                phone_number=phone_number
            )[0]
            
            phone_number_resource.update(
                voice_url=f"{webhook_url}/webhook/incoming",
                voice_method='POST',
                status_callback=f"{webhook_url}/webhook/status",
                status_callback_method='POST'
            )
            
            print(f"Phone number {phone_number} configured with webhooks")
            self.settings['webhook_url'] = webhook_url
            
        except Exception as e:
            print(f"Error configuring phone number: {e}")
    
    def run_server(self, host: str = "0.0.0.0", port: int = 8000):
        """Run the webhook server"""
        print(f"Starting call handler server on {host}:{port}")
        print("Make sure to configure your Twilio webhooks to point to this server")
        
        uvicorn.run(self.app, host=host, port=port)

# Configuration and setup utility
class CallHandlerSetup:
    @staticmethod
    def create_env_template():
        """Create environment template file"""
        template = """# API Keys for Scammer Deceiver
OPENAI_API_KEY=your_openai_api_key_here
ELEVENLABS_API_KEY=your_elevenlabs_api_key_here
TWILIO_ACCOUNT_SID=your_twilio_account_sid_here
TWILIO_AUTH_TOKEN=your_twilio_auth_token_here

# Server Configuration
WEBHOOK_URL=https://your-domain.com  # Your public URL for webhooks
PHONE_NUMBER=+1234567890  # Your Twilio phone number

# Settings
AUTO_ANSWER=true
SCREENING_ENABLED=true
MAX_CALL_DURATION=30  # minutes
"""
        with open('.env.template', 'w') as f:
            f.write(template)
        print("Created .env.template - copy to .env and fill in your API keys")
    
    @staticmethod
    def validate_setup():
        """Validate that all required components are set up"""
        required_files = [
            'fake_profiles_dataset.json',
            '.env'
        ]
        
        missing_files = []
        for file in required_files:
            if not os.path.exists(file):
                missing_files.append(file)
        
        if missing_files:
            print("Missing required files:")
            for file in missing_files:
                print(f"  - {file}")
            
            if 'fake_profiles_dataset.json' in missing_files:
                print("Run: python dataset_generator.py")
            if '.env' in missing_files:
                print("Copy .env.template to .env and fill in your API keys")
            
            return False
        
        return True

if __name__ == "__main__":
    import os
    from dotenv import load_dotenv
    
    # Create setup files if they don't exist
    if not os.path.exists('.env.template'):
        CallHandlerSetup.create_env_template()
    
    if not CallHandlerSetup.validate_setup():
        print("Setup incomplete. Please fix the issues above and try again.")
        exit(1)
    
    load_dotenv()
    
    # Get credentials
    twilio_sid = os.getenv('TWILIO_ACCOUNT_SID')
    twilio_token = os.getenv('TWILIO_AUTH_TOKEN')
    openai_key = os.getenv('OPENAI_API_KEY')
    elevenlabs_key = os.getenv('ELEVENLABS_API_KEY')
    webhook_url = os.getenv('WEBHOOK_URL')
    phone_number = os.getenv('PHONE_NUMBER')
    
    if not all([twilio_sid, twilio_token, openai_key, elevenlabs_key]):
        print("Missing required environment variables. Check your .env file.")
        exit(1)
    
    # Create call handler
    handler = CallHandler(twilio_sid, twilio_token, openai_key, elevenlabs_key)
    
    # Configure phone number if provided
    if webhook_url and phone_number:
        handler.setup_phone_number(phone_number, webhook_url)
    
    # Run server
    handler.run_server()
