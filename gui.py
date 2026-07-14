# gui.py - Improved Version with better integration

import tkinter as tk
from tkinter import scrolledtext, messagebox
from agent import CarMaintenanceAgent

class CarMaintenanceGUI:
    def __init__(self):
        self.agent = CarMaintenanceAgent()
        
        self.root = tk.Tk()
        self.root.title("🚗 Car Maintenance Advice Agent")
        self.root.geometry("980x750")
        self.root.configure(bg="#2c3e50")
        
        self.create_widgets()
        
    def create_widgets(self):
        # Header
        header = tk.Frame(self.root, bg="#34495e", height=90)
        header.pack(fill=tk.X)
        header.pack_propagate(False)
        
        tk.Label(header, text="🚗 Car Maintenance Advice Agent", 
                font=("Arial", 18, "bold"), bg="#34495e", fg="white").pack(pady=12)
        tk.Label(header, text="Classical Symbolic AI • Built for Ethiopian Cars", 
                font=("Arial", 10), bg="#34495e", fg="#bdc3c7").pack()
        
        # Chat Area
        self.chat_area = scrolledtext.ScrolledText(self.root, wrap=tk.WORD, font=("Consolas", 11),
                                                  bg="#ecf0f1", fg="#2c3e50", padx=10, pady=10)
        self.chat_area.pack(padx=15, pady=10, fill=tk.BOTH, expand=True)
        self.chat_area.config(state='disabled')
        
        # Input Area
        input_frame = tk.Frame(self.root, bg="#2c3e50")
        input_frame.pack(padx=15, pady=8, fill=tk.X)
        
        self.entry = tk.Entry(input_frame, font=("Arial", 12), relief="solid")
        self.entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 8))
        self.entry.bind("<Return>", self.send_message)
        
        tk.Button(input_frame, text="Send", font=("Arial", 11, "bold"),
                 bg="#27ae60", fg="white", width=12, command=self.send_message).pack(side=tk.RIGHT)
        
        # Control Buttons
        btn_frame = tk.Frame(self.root, bg="#2c3e50")
        btn_frame.pack(pady=8)
        
        tk.Button(btn_frame, text="New Chat", bg="#3498db", fg="white", width=12,
                 command=self.new_chat).pack(side=tk.LEFT, padx=5)
        
        tk.Button(btn_frame, text="Car Status", bg="#9b59b6", fg="white", width=12,
                 command=self.show_car_status).pack(side=tk.LEFT, padx=5)
        
        tk.Button(btn_frame, text="Preventive Advice", bg="#f39c12", fg="white", width=15,
                 command=self.show_preventive_advice).pack(side=tk.LEFT, padx=5)
        
        # Status Bar
        self.status_bar = tk.Label(self.root, text="Ready | No car details saved", 
                                  bg="#34495e", fg="white", font=("Arial", 10))
        self.status_bar.pack(side=tk.BOTTOM, fill=tk.X, pady=5)
        
        self.add_system_message("👋 Welcome! Describe your car problem.\nExamples: 'Brakes are squealing', 'Coolant is low', 'Engine overheating'")
    
    def add_system_message(self, text):
        self.chat_area.config(state='normal')
        self.chat_area.insert(tk.END, text + "\n\n")
        self.chat_area.config(state='disabled')
        self.chat_area.see(tk.END)
    
    def add_user_message(self, text):
        self.chat_area.config(state='normal')
        self.chat_area.insert(tk.END, f"You → {text}\n\n")
        self.chat_area.config(state='disabled')
        self.chat_area.see(tk.END)
    
    def add_agent_message(self, text):
        self.chat_area.config(state='normal')
        self.chat_area.insert(tk.END, f"Agent 🤖\n{text}\n\n")
        self.chat_area.config(state='disabled')
        self.chat_area.see(tk.END)
    
    def send_message(self, event=None):
        user_input = self.entry.get().strip()
        if not user_input:
            return
        
        self.add_user_message(user_input)
        self.entry.delete(0, tk.END)
        
        advice = self.agent.get_advice(user_input)
        
        response = f"Diagnosis: {advice['diagnosis']}\n"
        response += f"Urgency: {advice['urgency']}   |   Category: {advice['category']}\n\n"
        response += f"Action:\n{advice['action']}\n\n"
        response += f"Explanation: {advice['explanation']}\n\n"
        response += f"Safety: {advice['safety_note']}"
        
        self.add_agent_message(response)
        
        # Update status bar
        model = self.agent.car_details.get("model", "Unknown")
        mileage = self.agent.car_details.get("mileage", "—")
        self.status_bar.config(text=f"Car: {model} | Mileage: {mileage} km")
        
        # Auto clarification for weak matches
        if len(advice.get("rules_used", [])) == 0 or advice["urgency"] == "Low":
            self.add_system_message("ℹ️ Please provide more details (car model and mileage).")
    
    def show_car_status(self):
        if not self.agent.car_details:
            messagebox.showinfo("Car Status", "No car details saved yet.\nDescribe a problem first to set your car info.")
            return
        
        info = f"Model   : {self.agent.car_details.get('model', 'Not set')}\n"
        info += f"Mileage : {self.agent.car_details.get('mileage', 'Not set')} km"
        messagebox.showinfo("Current Car Details", info)
    
    def show_preventive_advice(self):
        if not self.agent.car_details or "mileage" not in self.agent.car_details:
            messagebox.showwarning("Preventive Advice", 
                "Please set your car mileage first.\nDescribe any problem and provide mileage when asked.")
            return
        
        mileage = self.agent.car_details["mileage"]
        model = self.agent.car_details.get("model", "your car")
        if not model or model == "your car":
            model = "your car"
        
        text = f"🛡️ PREVENTIVE MAINTENANCE RECOMMENDATION\n\n"
        text += f"Vehicle: {model}\n"
        text += f"Current Mileage: {mileage:,} km\n\n"
        
        if mileage >= 150000:
            text += "🔴 CRITICAL:\n"
            text += "• Timing belt/chain replacement is overdue\n"
            text += "• Consider major engine service\n\n"
        elif mileage >= 100000:
            text += "🟠 IMPORTANT:\n"
            text += "• Timing belt inspection/replacement due soon\n"
            text += "• Check suspension and steering\n\n"
        else:
            text += "🟢 Regular Maintenance:\n"
        
        text += "🔹 Recommended for Ethiopian conditions:\n"
        text += "• Engine oil + filter change every 5,000–8,000 km\n"
        text += "• Check coolant level and radiator hoses regularly\n"
        text += "• Inspect brake pads and tires frequently\n"
        text += "• Clean or replace air filter more often due to dust\n"
        
        if "Toyota" in model or "Hilux" in model or "Isuzu" in model:
            text += "\n💡 Tip for Toyota/Isuzu vehicles:\n"
            text += "• Use 15W-40 oil in dusty areas like Jimma\n"
            text += "• Check clutch around 120,000–150,000 km"
        
        self.add_agent_message(text)
        
    def new_chat(self):
        if messagebox.askyesno("New Chat", "Start a new conversation?"):
            self.chat_area.config(state='normal')
            self.chat_area.delete(1.0, tk.END)
            self.chat_area.config(state='disabled')
            self.add_system_message("🆕 New conversation started. How can I help you today?")
    
    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    app = CarMaintenanceGUI()
    app.run()