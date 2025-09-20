"""
Fake Dataset Generator for Scammer Time Wasting
Generates realistic fake personal information to mislead scammers
"""

import json
import random
from faker import Faker
from datetime import datetime, timedelta
import os

class FakeDatasetGenerator:
    def __init__(self):
        self.fake = Faker('en_US')
        self.fake.seed_instance(42)  # For reproducible results
        
        # Common scammer target demographics
        self.age_ranges = {
            'elderly': (65, 85),
            'middle_aged': (40, 64),
            'young_adult': (25, 39)
        }
        
        # Job categories that scammers often target
        self.job_categories = {
            'retired': ['Retired Teacher', 'Retired Nurse', 'Retired Engineer', 'Retired Manager'],
            'professional': ['Software Engineer', 'Doctor', 'Lawyer', 'Accountant', 'Manager'],
            'service': ['Cashier', 'Waiter', 'Sales Associate', 'Customer Service Rep'],
            'trades': ['Electrician', 'Plumber', 'Mechanic', 'Carpenter']
        }
        
        # Common concerns/vulnerabilities scammers exploit
        self.concerns = [
            "worried about my grandchildren's safety",
            "concerned about my retirement savings",
            "anxious about medical bills",
            "worried about home security",
            "concerned about identity theft",
            "anxious about computer viruses",
            "worried about tax problems"
        ]
        
        # Realistic financial situations
        self.financial_situations = [
            {"savings": "limited", "income": "fixed", "concerns": "medical expenses"},
            {"savings": "moderate", "income": "stable", "concerns": "retirement planning"},
            {"savings": "comfortable", "income": "good", "concerns": "investment security"},
            {"savings": "struggling", "income": "variable", "concerns": "debt management"}
        ]
        
    def generate_person(self, demographic='elderly'):
        """Generate a complete fake person profile"""
        
        # Basic demographics
        gender = random.choice(['male', 'female'])
        age_min, age_max = self.age_ranges.get(demographic, (65, 85))
        age = random.randint(age_min, age_max)
        
        if gender == 'male':
            first_name = self.fake.first_name_male()
        else:
            first_name = self.fake.first_name_female()
            
        last_name = self.fake.last_name()
        
        # Contact information
        phone = self.fake.phone_number()
        email = f"{first_name.lower()}.{last_name.lower()}@{random.choice(['gmail.com', 'yahoo.com', 'hotmail.com', 'aol.com'])}"
        
        # Address
        address = {
            'street': self.fake.street_address(),
            'city': self.fake.city(),
            'state': self.fake.state(),
            'zip_code': self.fake.zipcode(),
            'country': 'United States'
        }
        
        # Employment based on age
        if age >= 65:
            job_category = 'retired'
            employment_status = 'retired'
        else:
            job_category = random.choice(['professional', 'service', 'trades'])
            employment_status = 'employed'
            
        job_title = random.choice(self.job_categories[job_category])
        
        # Family situation
        family = self.generate_family_situation(age, gender)
        
        # Financial profile
        financial = random.choice(self.financial_situations)
        
        # Personal details that make conversations realistic
        hobbies = random.sample([
            'gardening', 'reading', 'cooking', 'watching TV', 'playing cards',
            'knitting', 'fishing', 'golf', 'church activities', 'volunteering'
        ], random.randint(2, 4))
        
        # Health concerns (common for elderly targets)
        health_concerns = []
        if age >= 60:
            health_concerns = random.sample([
                'arthritis', 'high blood pressure', 'diabetes', 'heart condition',
                'vision problems', 'hearing difficulties', 'memory concerns'
            ], random.randint(0, 3))
        
        return {
            'basic_info': {
                'first_name': first_name,
                'last_name': last_name,
                'age': age,
                'gender': gender,
                'phone': phone,
                'email': email
            },
            'address': address,
            'employment': {
                'status': employment_status,
                'job_title': job_title,
                'category': job_category
            },
            'family': family,
            'financial': financial,
            'personal': {
                'hobbies': hobbies,
                'health_concerns': health_concerns,
                'main_concerns': random.sample(self.concerns, random.randint(1, 3))
            },
            'conversation_traits': self.generate_conversation_traits(age, demographic)
        }
    
    def generate_family_situation(self, age, gender):
        """Generate realistic family situation"""
        family = {}
        
        # Marital status
        if age >= 65:
            marital_status = random.choices(
                ['married', 'widowed', 'divorced', 'single'],
                weights=[0.6, 0.25, 0.1, 0.05]
            )[0]
        else:
            marital_status = random.choices(
                ['married', 'single', 'divorced'],
                weights=[0.7, 0.2, 0.1]
            )[0]
        
        family['marital_status'] = marital_status
        
        # Children and grandchildren
        if age >= 40:
            has_children = random.choice([True, False]) if age < 50 else True
            if has_children:
                num_children = random.randint(1, 4)
                children = []
                for i in range(num_children):
                    child_age = random.randint(max(1, age - 45), age - 18)
                    child_name = self.fake.first_name()
                    children.append({
                        'name': child_name,
                        'age': child_age,
                        'relationship': 'child'
                    })
                family['children'] = children
                
                # Grandchildren for older people
                if age >= 55 and random.choice([True, False]):
                    num_grandchildren = random.randint(1, 6)
                    grandchildren = []
                    for i in range(num_grandchildren):
                        grandchild_age = random.randint(1, 25)
                        grandchild_name = self.fake.first_name()
                        grandchildren.append({
                            'name': grandchild_name,
                            'age': grandchild_age,
                            'relationship': 'grandchild'
                        })
                    family['grandchildren'] = grandchildren
        
        return family
    
    def generate_conversation_traits(self, age, demographic):
        """Generate traits that affect how the person talks"""
        traits = {
            'speech_pace': 'slow' if age >= 70 else random.choice(['normal', 'slow']),
            'tech_savvy': 'low' if age >= 65 else random.choice(['medium', 'high']),
            'suspicion_level': random.choice(['low', 'medium', 'high']),
            'chattiness': random.choice(['low', 'medium', 'high']),
            'hearing': 'poor' if age >= 75 and random.choice([True, False]) else 'good'
        }
        
        # Common phrases and speech patterns
        if age >= 65:
            traits['common_phrases'] = [
                "Oh my goodness", "Well, I never", "Back in my day",
                "Let me get my glasses", "Hold on, dear", "What did you say?",
                "I'm not very good with computers", "Can you speak up?"
            ]
        else:
            traits['common_phrases'] = [
                "Hmm, let me think", "That's interesting", "I'm not sure about that",
                "Can you hold on a second?", "I need to check on something"
            ]
        
        return traits
    
    def generate_dataset(self, num_profiles=100):
        """Generate a complete dataset of fake profiles"""
        dataset = {
            'metadata': {
                'generated_on': datetime.now().isoformat(),
                'total_profiles': num_profiles,
                'demographics_distribution': {
                    'elderly': int(num_profiles * 0.6),  # Primary target
                    'middle_aged': int(num_profiles * 0.3),
                    'young_adult': int(num_profiles * 0.1)
                }
            },
            'profiles': []
        }
        
        # Generate profiles with realistic demographic distribution
        for i in range(num_profiles):
            if i < dataset['metadata']['demographics_distribution']['elderly']:
                demographic = 'elderly'
            elif i < (dataset['metadata']['demographics_distribution']['elderly'] + 
                     dataset['metadata']['demographics_distribution']['middle_aged']):
                demographic = 'middle_aged'
            else:
                demographic = 'young_adult'
            
            profile = self.generate_person(demographic)
            profile['id'] = f"profile_{i+1:03d}"
            dataset['profiles'].append(profile)
        
        return dataset
    
    def save_dataset(self, dataset, filename='fake_profiles_dataset.json'):
        """Save dataset to JSON file"""
        filepath = os.path.join(os.path.dirname(__file__), filename)
        with open(filepath, 'w') as f:
            json.dump(dataset, f, indent=2)
        print(f"Dataset saved to {filepath}")
        return filepath

if __name__ == "__main__":
    generator = FakeDatasetGenerator()
    
    # Generate dataset
    print("Generating fake profiles dataset...")
    dataset = generator.generate_dataset(200)  # Generate 200 profiles
    
    # Save to file
    filepath = generator.save_dataset(dataset)
    
    # Show sample profile
    print("\nSample profile:")
    sample_profile = dataset['profiles'][0]
    print(json.dumps(sample_profile, indent=2))
    
    print(f"\nGenerated {len(dataset['profiles'])} fake profiles for scammer deception!")
