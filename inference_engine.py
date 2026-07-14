# inference_engine.py
# Fixed & Improved Inference Engine for classical rule-based AI agent

from knowledge_base import KnowledgeBase

class InferenceEngine:
    def __init__(self):
        self.kb = KnowledgeBase()
        self.rules = self.kb.get_all_rules()
    
    def match_rule(self, input_data):
        """Stronger and more accurate matching logic"""
        if isinstance(input_data, list):
            text = " ".join([str(item).lower() for item in input_data])
        else:
            text = str(input_data).lower().strip()
        
        triggered = []
        
        for rule in self.rules:
            score = 0
            conditions = [c.lower() for c in rule["if_conditions"]]
            
            for condition in conditions:
                if condition in text:
                    score += 30
                elif any(word in text for word in condition.split()):
                    score += 15
            
            # Special priority bonuses
            if rule["id"] == "B1":      # spongy brakes
                if any(d in text for d in ["spongy", "soft", "floor", "failed"]):
                    score += 50
            elif rule["id"] == "B2":    # squealing
                if any(d in text for d in ["squealing", "squeak", "squeaking"]):
                    score += 40
            elif rule["id"].startswith("C"):   # Cooling rules
                if any(d in text for d in ["steam", "white smoke", "boiling", "overheating", "coolant"]):
                    score += 45
            elif rule["id"] == "E3":    # knocking
                if any(d in text for d in ["knocking", "knock"]):
                    score += 40
            
            if score >= 25:
                triggered.append((score, rule))
        
        triggered.sort(key=lambda x: x[0], reverse=True)
        return [rule for score, rule in triggered]
    
    def generate_advice(self, input_data, car_details=None):
        """input_data can be user string or list of symptoms"""
        triggered = self.match_rule(input_data)
        
        if not triggered:
            return {
                "diagnosis": "I need clearer symptoms.",
                "urgency": "Low",
                "action": "Please describe the problem more clearly.\nExamples:\n- Brakes are squealing\n- Engine is overheating\n- Car does not start",
                "explanation": "The agent matches symptoms to production rules.",
                "safety_note": "When unsure, consult a mechanic.",
                "rules_used": [],
                "category": "General"
            }
        
        best_rule = triggered[0]
        
        advice = {
            "diagnosis": best_rule["then"]["possible_cause"],
            "urgency": best_rule["then"]["urgency"],
            "action": best_rule["then"]["action"],
            "explanation": best_rule["then"]["explanation"],
            "safety_note": best_rule["then"]["safety_note"],
            "rules_used": [best_rule["id"]],
            "category": best_rule["category"]
        }
        
        return advice