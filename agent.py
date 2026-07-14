# agent.py
# Hybrid AI Agent - Symbolic Rules + Neural Network

from inference_engine import InferenceEngine
from neural_component import neural_analyzer

class CarMaintenanceAgent:
    def __init__(self):
        self.engine = InferenceEngine()
        self.car_details = {}
        self.conversation_history = []
        # Initialize neural component
        neural_analyzer.train_dummy()
    
    def set_car_details(self, make=None, model=None, year=None, mileage=None):
        if model:
            self.car_details["model"] = model.title()
        if mileage:
            self.car_details["mileage"] = mileage
        print(f"Car details updated: {self.car_details}")
    
    def get_advice(self, user_input):
        """Hybrid approach: Neural + Symbolic"""
        # Step 1: Use Neural Network for initial understanding
        predicted_category = neural_analyzer.predict_symptom_category(user_input)
        
        # Step 2: Use Symbolic Rule-based engine (our strong core)
        advice = self.engine.generate_advice(user_input, self.car_details)
        
        # Store in history
        symptoms = self.extract_symptoms(user_input)
        self.conversation_history.append({
            "user_input": user_input,
            "predicted_category": predicted_category,
            "advice": advice
        })
        
        return advice
    
    def extract_symptoms(self, user_input):
        """Better mileage and symptom extractor"""
        text = user_input.lower().strip()
        
        # If user types only a large number → treat as mileage
        if text.isdigit() and len(text) >= 5:
            self.car_details["mileage"] = int(text)
            return ["mileage_entered"]
        
        symptoms = []
        keywords = ["engine", "brake", "brakes", "coolant", "overheat", "steam", "smoke", 
                   "battery", "tire", "flat", "oil", "squeal", "spongy", "knocking", 
                   "gear", "clutch", "headlight", "vibration", "ac", "pulls"]
        
        for word in keywords:
            if word in text:
                symptoms.append(word)
        
        if not symptoms:
            symptoms = [text]
        return symptoms
    
    def show_explanation(self, advice):
        """Clean explanation"""
        print("\n" + "="*70)
        print("🔧 CAR MAINTENANCE ADVICE")
        print("="*70)
        print(f"Diagnosis      : {advice['diagnosis']}")
        print(f"Urgency        : {advice['urgency']}")
        print(f"Category       : {advice['category']}")
        print(f"Rules Used     : {advice['rules_used']}")
        print("-" * 70)
        print(f"Recommended Action:")
        print(f"   {advice['action']}")
        print(f"\nExplanation:")
        print(f"   {advice['explanation']}")
        print(f"\nSafety Note:")
        print(f"   {advice['safety_note']}")
        print("="*70)
    
    def ask_clarification_if_needed(self, advice):
        if len(advice.get("rules_used", [])) == 0 or advice["urgency"] == "Low":
            print("\n" + "="*60)
            print("📋 I NEED MORE DETAILS FOR ACCURATE ADVICE")
            print("="*60)
            model = input("What is the make and model of your car? ").strip()
            if model:
                self.car_details["model"] = model.title()
            
            mileage = input("What is the current mileage (km)? ").strip()
            if mileage.isdigit():
                self.car_details["mileage"] = int(mileage)
            
            print(f"\n✅ Car details saved: {self.car_details}")
    
    def give_preventive_advice(self):
        """Preventive advice based on mileage"""
        if "mileage" not in self.car_details:
            return
        
        mileage = self.car_details["mileage"]
        model = self.car_details.get("model", "your car")
        
        print("\n" + "="*75)
        print("🛡️  PREVENTIVE MAINTENANCE RECOMMENDATION")
        print("="*75)
        print(f"Vehicle     : {model}")
        print(f"Mileage     : {mileage:,} km")
        print("-" * 75)
        
        if mileage >= 150000:
            print("🔴 Timing belt replacement is overdue")
        elif mileage >= 100000:
            print("🟠 Timing belt inspection due soon")
        
        print("🔹 Recommended:")
        print("• Oil change every 5,000-8,000 km")
        print("• Check brakes and suspension regularly")
        print("• Clean air filter frequently due to dust")
        print("="*75)