# knowledge_base.py
# This file contains all the symbolic knowledge (facts + production rules)
# Classical AI - No Neural Networks

class KnowledgeBase:
    def __init__(self):
        self.rules = []
        self.load_rules()
    
    def load_rules(self):
        """Clean and more specific production rules - Order: most dangerous first"""
        
               # === BRAKING SYSTEM RULES ===
        # B1: Spongy / dangerous brakes (MUST come before B2)
        self.rules.append({
            "id": "B1",
            "category": "Brakes",
            "if_conditions": ["spongy", "brake pedal to floor", "brakes feel soft", "no brake pressure", "brakes failed", "brakes not working"],
            "then": {
                "possible_cause": "Low brake fluid or air in brake lines",
                "urgency": "Critical",
                "action": "DO NOT DRIVE the car at all. Tow or push to nearest mechanic immediately.",
                "explanation": "Spongy brakes mean almost no stopping power - very dangerous on Ethiopian roads.",
                "safety_note": "This is a major safety failure. Do not attempt any DIY fix."
            }
        })
        
        # B2: Squealing brakes (warning only)
        self.rules.append({
            "id": "B2",
            "category": "Brakes",
            "if_conditions": ["squealing", "squeak", "squeaking", "brakes squeal", "brakes make noise when braking", "squeal when braking"],
            "then": {
                "possible_cause": "Worn brake pads",
                "urgency": "High",
                "action": "Get brake pads inspected and replaced soon (before they damage the discs).",
                "explanation": "Squealing is the early warning sound from wear indicators. Very common on dusty Ethiopian roads.",
                "safety_note": "Replace pads soon to avoid expensive brake disc damage."
            }
        })
        # === ENGINE RULES ===
        self.rules.append({
            "id": "E1",
            "category": "Engine",
            "if_conditions": ["does not start", "no start", "won't start", "battery light on"],
            "then": {
                "possible_cause": "Weak or dead battery",
                "urgency": "Medium",
                "action": "Try jump start or charge the battery. Clean terminals if corroded.",
                "explanation": "Battery problems are very common in hot Ethiopian weather and when car is parked long.",
                "safety_note": "If it still doesn't start after jump, tow to mechanic."
            }
        })
        
        self.rules.append({
            "id": "E2",
            "category": "Engine",
            "if_conditions": ["overheating", "overheat", "too hot", "coolant low"],
            "then": {
                "possible_cause": "Low coolant or radiator/hose leak",
                "urgency": "Critical",
                "action": "Stop driving immediately. Let engine cool completely before adding water or coolant.",
                "explanation": "Overheating can destroy the engine fast in Ethiopia's hot and dusty conditions.",
                "safety_note": "Never open the radiator cap while the engine is hot."
            }
        })
        
        # === ROUTINE MAINTENANCE ===
        self.rules.append({
            "id": "R1",
            "category": "Routine",
            "if_conditions": ["oil change", "change oil", "oil due", "engine oil"],
            "then": {
                "possible_cause": "Engine oil and filter change due",
                "urgency": "Medium",
                "action": "Change engine oil and oil filter as soon as possible.",
                "explanation": "Dust on Ethiopian roads makes oil dirty much faster than normal.",
                "safety_note": "Use 10W-40 or 15W-40 for most Toyota, Isuzu, Suzuki and common cars."
            }
        })
               # === COOLING SYSTEM RULES (Very important in Ethiopia) ===
        self.rules.append({
            "id": "C1",
            "category": "Cooling",
            "if_conditions": ["coolant low", "coolant is low", "low coolant", "overheating", "overheat", "too hot", "temperature high", "radiator problem"],
            "then": {
                "possible_cause": "Low coolant level or leak in radiator/hoses",
                "urgency": "Critical",
                "action": "Stop driving immediately. Let the engine cool down completely before adding coolant or clean water.",
                "explanation": "Cooling system failure is very dangerous in hot Ethiopian climate and dusty conditions. It can destroy the engine.",
                "safety_note": "Never open the radiator cap when the engine is hot - risk of severe burns."
            }
        })
        # === ELECTRICAL SYSTEM RULES ===
        self.rules.append({
            "id": "EL1",
            "category": "Electrical",
            "if_conditions": ["battery dead", "battery weak", "lights dim", "alternator", "car won't start"],
            "then": {
                "possible_cause": "Weak battery or faulty alternator",
                "urgency": "Medium",
                "action": "Check battery charge. Test alternator if battery keeps dying.",
                "explanation": "Batteries and alternators fail faster in high heat.",
                "safety_note": "If car won't start, try jump start first."
            }
        })
        
        # === TIRES & SUSPENSION RULES (Important on Ethiopian roads) ===
        self.rules.append({
            "id": "T1",
            "category": "Tires",
            "if_conditions": ["tire puncture", "flat tire", "low tire pressure", "vibration"],
            "then": {
                "possible_cause": "Flat tire or low pressure",
                "urgency": "High",
                "action": "Stop safely and change to spare tire or repair puncture.",
                "explanation": "Punctures are very common on Ethiopian roads with potholes and debris.",
                "safety_note": "Do not drive on flat tire - it can damage the rim."
            }
        })
        
        # More Routine / Preventive rules with mileage
        self.rules.append({
            "id": "R2",
            "category": "Routine",
            "if_conditions": ["timing belt", "mileage over 100000", "100000 km"],
            "then": {
                "possible_cause": "Timing belt or chain due for replacement",
                "urgency": "High",
                "action": "Check and replace timing belt if over 100,000 km.",
                "explanation": "Timing belt failure can cause major engine damage.",
                "safety_note": "Most Toyota and Isuzu cars need this every 100,000 km."
            }
        })
                # === ELECTRICAL SYSTEM RULES ===
        self.rules.append({
            "id": "EL1",
            "category": "Electrical",
            "if_conditions": ["battery dead", "battery weak", "lights dim", "car won't charge", "alternator not working"],
            "then": {
                "possible_cause": "Weak battery or faulty alternator",
                "urgency": "Medium",
                "action": "Test the battery. If it keeps dying, check the alternator.",
                "explanation": "Batteries fail faster in high temperatures common in Ethiopia.",
                "safety_note": "A failing alternator can leave you stranded."
            }
        })
        
        # === TIRES & WHEELS RULES ===
        self.rules.append({
            "id": "T1",
            "category": "Tires",
            "if_conditions": ["flat tire", "puncture", "low tire pressure", "tire vibration", "uneven wear"],
            "then": {
                "possible_cause": "Flat tire or low pressure",
                "urgency": "High",
                "action": "Stop safely and replace with spare tire or repair the puncture.",
                "explanation": "Punctures and tire problems are very common on Ethiopian roads with potholes and stones.",
                "safety_note": "Do not drive on a flat tire - it can damage the wheel rim."
            }
        })
        
        # === SUSPENSION & STEERING RULES (Important for Ethiopian roads) ===
        self.rules.append({
            "id": "S1",
            "category": "Suspension",
            "if_conditions": ["car shaking", "vibration when driving", "steering wheel shaking", "bouncing", "hard steering"],
            "then": {
                "possible_cause": "Worn shock absorbers or steering problem",
                "urgency": "Medium",
                "action": "Have suspension and steering checked at a garage.",
                "explanation": "Bad roads and heavy loads in Ethiopia wear out suspension quickly.",
                "safety_note": "Poor steering or suspension can be dangerous at high speed."
            }
        })
        
        # === FACTS about common cars in Ethiopia (Static Knowledge) ===
        self.facts = {
            "common_models": ["Toyota Hilux", "Toyota Corolla", "Isuzu D-Max", "Suzuki Vitara", "Toyota Land Cruiser", "Isuzu NPR", "Mazda", "Honda"],
            "oil_change_interval": "Every 5,000 - 8,000 km or 6 months (shorter in dusty areas)",
            "timing_belt_interval": "Every 100,000 km for most Toyota and Isuzu",
            "recommended_oil": "10W-40 or 15W-40 for petrol and diesel engines",
            "brake_pad_life": "20,000 - 40,000 km depending on driving conditions"
        }
                # === GENERAL / UNCLEAR SYMPTOM RULE (Forces clarification) ===
        self.rules.append({
            "id": "G1",
            "category": "General",
            "if_conditions": ["strange noise", "weird noise", "unusual noise", "making noise", "odd sound"],
            "then": {
                "possible_cause": "Unclear symptom - needs more details",
                "urgency": "Low",
                "action": "I need more specific information to diagnose properly.",
                "explanation": "Many different problems can cause strange noises (engine, suspension, exhaust, brakes, etc.).",
                "safety_note": "Describe the noise: When does it happen? (while accelerating, braking, at idle, over bumps?)"
            }
        })
                # === FACTS about common cars in Ethiopia ===
        self.facts = {
            "common_models": ["Toyota Hilux", "Toyota Corolla", "Isuzu D-Max", "Suzuki Vitara", "Toyota Land Cruiser", "Isuzu NPR"],
            "oil_change_interval": "Every 5,000 - 8,000 km or 6 months (shorter in dusty areas like Jimma region)",
            "timing_belt_interval": "Every 90,000 - 100,000 km for most Toyota and Isuzu",
            "recommended_oil": "10W-40 or 15W-40 (synthetic recommended for high temperature)",
            "brake_pad_life": "20,000 - 35,000 km depending on road conditions",
            "coolant_check": "Every 10,000 km or before long trips in hot weather"
        }
                # === MORE ENGINE RULES ===
        self.rules.append({
            "id": "E3",
            "category": "Engine",
            "if_conditions": ["knocking sound", "engine knocking", "knocking noise"],
            "then": {
                "possible_cause": "Worn bearings or low oil pressure",
                "urgency": "High",
                "action": "Stop driving if noise is loud. Check engine oil level immediately.",
                "explanation": "Knocking sound often indicates serious engine wear. Common in older Toyota and Isuzu engines.",
                "safety_note": "Continued driving with knocking can cause major engine damage."
            }
        })
        
        # === ELECTRICAL SYSTEM (Improved) ===
        self.rules.append({
            "id": "EL2",
            "category": "Electrical",
            "if_conditions": ["headlights dim", "lights weak", "battery keeps dying"],
            "then": {
                "possible_cause": "Faulty alternator or bad battery",
                "urgency": "Medium",
                "action": "Test battery and alternator at a garage.",
                "explanation": "Alternator problems are common in hot climates like Ethiopia.",
                "safety_note": "Driving with a failing alternator can leave you stranded."
            }
        })
        
        # === SUSPENSION & STEERING ===
        self.rules.append({
            "id": "S2",
            "category": "Suspension",
            "if_conditions": ["car pulls to one side", "steering wheel vibration", "hard to turn"],
            "then": {
                "possible_cause": "Worn tires, alignment issue or steering problem",
                "urgency": "Medium",
                "action": "Check wheel alignment and tire condition.",
                "explanation": "Bad roads in Ethiopia cause fast wear on suspension and steering.",
                "safety_note": "Poor steering control is dangerous, especially at high speed."
            }
        })
        
        # === TRANSMISSION & CLUTCH ===
        self.rules.append({
            "id": "TR1",
            "category": "Transmission",
            "if_conditions": ["gear hard to shift", "clutch slipping", "grinding when changing gear"],
            "then": {
                "possible_cause": "Worn clutch or transmission problem",
                "urgency": "High",
                "action": "Avoid forcing gears. Take to mechanic for clutch inspection.",
                "explanation": "Clutch wear is very common in stop-and-go traffic and hilly areas.",
                "safety_note": "Driving with slipping clutch can damage the transmission."
            }
        })
        
        # === FUEL SYSTEM ===
        self.rules.append({
            "id": "F1",
            "category": "Fuel",
            "if_conditions": ["car loses power", "poor acceleration", "engine hesitates"],
            "then": {
                "possible_cause": "Dirty fuel filter or bad fuel quality",
                "urgency": "Medium",
                "action": "Replace fuel filter and use good quality fuel.",
                "explanation": "Low quality fuel is a common issue in some areas of Ethiopia.",
                "safety_note": "Using bad fuel can damage injectors and engine over time."
            }
        })
                # === OVERHEATING + LOW COOLANT COMBINED RULE ===
        self.rules.append({
            "id": "C2",
            "category": "Cooling",
            "if_conditions": ["steam from engine", "white smoke", "boiling radiator"],
            "then": {
                "possible_cause": "Severe overheating - possible head gasket failure",
                "urgency": "Critical",
                "action": "STOP DRIVING IMMEDIATELY. Tow the car to a mechanic.",
                "explanation": "White smoke or steam from engine is a very serious sign in hot Ethiopian weather.",
                "safety_note": "Continuing to drive can cause complete engine failure."
            }
        })
                # === ADDITIONAL IMPORTANT RULES FOR ETHIOPIA ===

        # Engine - Black Smoke
        self.rules.append({
            "id": "E4",
            "category": "Engine",
            "if_conditions": ["black smoke", "black exhaust", "lots of smoke"],
            "then": {
                "possible_cause": "Rich fuel mixture or clogged air filter",
                "urgency": "Medium",
                "action": "Check and clean/replace air filter. Check fuel injector if possible.",
                "explanation": "Black smoke is common when using low quality diesel or dirty air filter.",
                "safety_note": "Long term rich mixture can damage the engine."
            }
        })

        # Battery / Starting Problems
        self.rules.append({
            "id": "EL3",
            "category": "Electrical",
            "if_conditions": ["clicking sound when starting", "slow cranking"],
            "then": {
                "possible_cause": "Weak battery or poor connection",
                "urgency": "Medium",
                "action": "Clean battery terminals and try jump start.",
                "explanation": "Clicking sound usually means battery is too weak to turn the starter.",
                "safety_note": "Replace battery if it is more than 3 years old."
            }
        })

        # Tire & Wheel Problems
        self.rules.append({
            "id": "T2",
            "category": "Tires",
            "if_conditions": ["car vibrates at high speed", "wobbling", "steering wheel shakes"],
            "then": {
                "possible_cause": "Unbalanced wheels or damaged tire",
                "urgency": "Medium",
                "action": "Get wheels balanced and aligned.",
                "explanation": "Wheel balancing issues are very common after hitting potholes.",
                "safety_note": "Vibration at high speed can be dangerous."
            }
        })

        # AC / Cooling Fan Issues
        self.rules.append({
            "id": "C3",
            "category": "Cooling",
            "if_conditions": ["ac not cooling", "air conditioner weak"],
            "then": {
                "possible_cause": "Low refrigerant or faulty AC compressor",
                "urgency": "Low",
                "action": "Check refrigerant level and AC system.",
                "explanation": "AC problems increase in hot Ethiopian weather.",
                "safety_note": "Driving without AC is uncomfortable but not dangerous."
            }
        })

        # General High Mileage Rule
        self.rules.append({
            "id": "R3",
            "category": "Routine",
            "if_conditions": ["high mileage", "old car", "many kilometers"],
            "then": {
                "possible_cause": "General wear and tear",
                "urgency": "Medium",
                "action": "Perform full service: oil, filters, brakes, suspension check.",
                "explanation": "Cars with high mileage need more frequent attention.",
                "safety_note": "Preventive maintenance saves money in the long run."
            }
        })
    def get_all_rules(self):
        return self.rules