# neural_component.py
# Neural Network component for symptom understanding
# Hybrid approach with symbolic AI

import torch
import torch.nn as nn
import torch.nn.functional as F
import json
import os

class SymptomClassifier(nn.Module):
    def __init__(self, vocab_size=500, embedding_dim=64, hidden_dim=128, num_classes=12):
        super(SymptomClassifier, self).__init__()
        self.embedding = nn.Embedding(vocab_size, embedding_dim)
        self.fc1 = nn.Linear(embedding_dim, hidden_dim)
        self.fc2 = nn.Linear(hidden_dim, hidden_dim)
        self.fc3 = nn.Linear(hidden_dim, num_classes)
        self.dropout = nn.Dropout(0.3)
        
    def forward(self, x):
        x = self.embedding(x)
        x = torch.mean(x, dim=1)        # Simple average pooling
        x = F.relu(self.fc1(x))
        x = self.dropout(x)
        x = F.relu(self.fc2(x))
        x = self.dropout(x)
        x = self.fc3(x)
        return x

class NeuralSymptomAnalyzer:
    def __init__(self):
        self.model = SymptomClassifier()
        self.symptom_categories = [
            "engine", "brakes", "cooling", "electrical", "tires", 
            "transmission", "suspension", "fuel", "overheating", 
            "starting", "smoke", "noise"
        ]
        self.is_trained = False
        
    def simple_tokenize(self, text):
        """Very simple tokenizer for now"""
        words = text.lower().split()
        vocab = {word: i+1 for i, word in enumerate(set(words))}
        tokens = [vocab.get(word, 0) for word in words]
        return torch.tensor([tokens], dtype=torch.long)
    
    def predict_symptom_category(self, user_input):
        """Predict the most likely category using neural network"""
        if not self.is_trained:
            # For now, fall back to keyword matching if model not trained
            text = user_input.lower()
            if "brake" in text or "squeal" in text:
                return "brakes"
            elif "coolant" in text or "overheat" in text or "steam" in text:
                return "cooling"
            elif "engine" in text and "knock" in text:
                return "engine"
            elif "tire" in text or "flat" in text:
                return "tires"
            else:
                return "general"
        
        # Future: Use actual model prediction
        tokens = self.simple_tokenize(user_input)
        with torch.no_grad():
            output = self.model(tokens)
            pred = torch.argmax(output, dim=1).item()
            return self.symptom_categories[pred % len(self.symptom_categories)]
    
    def train_dummy(self):
        """Dummy training for now - we can train properly later"""
        print("Neural network component initialized (dummy training)")
        self.is_trained = True

# Initialize global neural analyzer
neural_analyzer = NeuralSymptomAnalyzer()