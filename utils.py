# utils.py
# Helper functions with better formatting for the agent

def print_welcome():
    print("\n" + "="*75)
    print("   🚗 CAR MAINTENANCE ADVICE AGENT")
    print("   Classical Symbolic AI - No Neural Networks")
    print("   Designed for Common Cars in Ethiopia")
    print("="*75)
    print("I can help you with engine, brakes, cooling, tires, maintenance,")
    print("and many other car problems.\n")
    print("✅ Type your problem or type 'help' to see available commands.\n")

def print_goodbye():
    print("\n" + "="*60)
    print("Thank you for using the Car Maintenance Advice Agent!")
    print("Remember: For critical issues (brakes, overheating, steering),")
    print("always consult a qualified mechanic.")
    print("Safe driving! 👋")
    print("="*60)

def get_user_input(prompt="Your description: "):
    return input(prompt).strip()