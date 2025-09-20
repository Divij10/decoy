"""
Setup Script for Scammer Deceiver
Helps users get started with the project
"""

import os
import sys
import subprocess
import shutil

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required")
        print(f"   Current version: {sys.version}")
        return False
    print(f"✅ Python {sys.version.split()[0]} is compatible")
    return True

def install_dependencies():
    """Install required Python packages"""
    print("📦 Installing dependencies...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install dependencies: {e}")
        return False

def create_env_file():
    """Create .env file from template"""
    if os.path.exists('.env'):
        response = input("📁 .env file already exists. Overwrite? (y/N): ")
        if response.lower() != 'y':
            print("⏭️  Skipping .env creation")
            return True
    
    try:
        shutil.copy('env_template.txt', '.env')
        print("✅ Created .env file from template")
        print("📝 Please edit .env and add your API keys!")
        return True
    except FileNotFoundError:
        print("❌ env_template.txt not found")
        return False

def generate_dataset():
    """Generate fake profiles dataset"""
    if os.path.exists('fake_profiles_dataset.json'):
        response = input("📊 Dataset already exists. Regenerate? (y/N): ")
        if response.lower() != 'y':
            print("⏭️  Using existing dataset")
            return True
    
    print("🎭 Generating fake profiles dataset...")
    try:
        subprocess.check_call([sys.executable, "dataset_generator.py"])
        print("✅ Dataset generated successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to generate dataset: {e}")
        return False

def check_api_keys():
    """Check if API keys are configured"""
    if not os.path.exists('.env'):
        print("⚠️  .env file not found - API keys not configured")
        return False
    
    with open('.env', 'r') as f:
        content = f.read()
    
    required_keys = ['OPENAI_API_KEY']
    optional_keys = ['ELEVENLABS_API_KEY', 'TWILIO_ACCOUNT_SID', 'TWILIO_AUTH_TOKEN']
    
    missing_required = []
    missing_optional = []
    
    for key in required_keys:
        if f"{key}=your_" in content or f"{key}=" not in content:
            missing_required.append(key)
    
    for key in optional_keys:
        if f"{key}=your_" in content or f"{key}=" not in content:
            missing_optional.append(key)
    
    if missing_required:
        print("❌ Missing required API keys:")
        for key in missing_required:
            print(f"   - {key}")
        return False
    else:
        print("✅ Required API keys configured")
    
    if missing_optional:
        print("⚠️  Missing optional API keys (limits functionality):")
        for key in missing_optional:
            print(f"   - {key}")
    
    return True

def run_test():
    """Run a quick test of the system"""
    print("🧪 Running system test...")
    
    try:
        # Test dataset loading
        with open('fake_profiles_dataset.json', 'r') as f:
            import json
            data = json.load(f)
            profile_count = len(data['profiles'])
            print(f"✅ Dataset loaded: {profile_count} profiles")
        
        # Test basic imports
        sys.path.insert(0, '.')
        from dataset_generator import FakeDatasetGenerator
        from scammer_deceiver import ScammerDeceiver
        print("✅ Core modules import successfully")
        
        return True
        
    except Exception as e:
        print(f"❌ Test failed: {e}")
        return False

def show_next_steps():
    """Show user what to do next"""
    print("\n" + "="*50)
    print("🎉 Setup complete! Next steps:")
    print()
    print("1. 📝 Edit .env file with your API keys:")
    print("   - OpenAI API key (required)")
    print("   - ElevenLabs API key (for realistic voices)")
    print("   - Twilio credentials (for automatic calls)")
    print()
    print("2. 🧪 Test the system:")
    print("   python3 main.py manual")
    print()
    print("3. 📞 For automatic call handling:")
    print("   - Set up Twilio account and phone number")
    print("   - Configure webhooks (use ngrok for testing)")
    print("   - Run: python3 main.py auto")
    print()
    print("4. 📖 Read README.md for detailed instructions")
    print()
    print("🎯 Happy scammer deceiving! 😄")

def main():
    """Main setup process"""
    print("🎭 Scammer Deceiver Setup")
    print("=" * 30)
    
    steps = [
        ("Checking Python version", check_python_version),
        ("Installing dependencies", install_dependencies),
        ("Creating environment file", create_env_file),
        ("Generating dataset", generate_dataset),
        ("Running tests", run_test),
    ]
    
    for step_name, step_func in steps:
        print(f"\n📋 {step_name}...")
        if not step_func():
            print(f"❌ Setup failed at: {step_name}")
            print("🔧 Please fix the issue and run setup again")
            return False
    
    print(f"\n📋 Checking API keys...")
    check_api_keys()  # Non-blocking
    
    show_next_steps()
    return True

if __name__ == "__main__":
    main()
