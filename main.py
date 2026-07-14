from agent import CarMaintenanceAgent
from utils import print_welcome, print_goodbye, get_user_input

def main():
    print_welcome()
    
    agent = CarMaintenanceAgent()
    print("✅ Agent is ready! Type your car problem or 'help' for commands.\n")
    
    while True:
        user_input = get_user_input("\nYour description: ").strip()
        
        if user_input.lower() in ['exit', 'quit', 'bye']:
            print_goodbye()
            break
        
        if user_input.lower() == 'help':
            print("\nCommands:")
            print("  • Describe any car problem (e.g. brakes squealing, coolant low)")
            print("  • 'status'     → Show current car details")
            print("  • 'reset'      → Clear car details")
            print("  • 'help'       → Show this help")
            print("  • 'exit'       → Quit")
            continue
        
        if user_input.lower() == 'status':
            print(f"\nCurrent Car Details: {agent.car_details if agent.car_details else 'No details saved yet'}")
            continue
        
        if user_input.lower() == 'reset':
            agent.car_details = {}
            print("✅ Car details cleared.")
            continue
        
        if not user_input:
            print("Please describe the problem.")
            continue
        
        # Get advice
        advice = agent.get_advice(user_input)
        agent.show_explanation(advice)
        
               # Clarification when needed
        if len(advice.get("rules_used", [])) == 0 or advice["urgency"] == "Low":
            agent.ask_clarification_if_needed(advice)
        
        # Show preventive advice if we have mileage
        if "mileage" in agent.car_details:
            agent.give_preventive_advice()
            
        print("\n" + "-"*70)

if __name__ == "__main__":
    main()