import asyncio
import sys
import os

# Add current directory to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

try:
    import kenobe_core
except ImportError as e:
    print(f"Error importing compiled module: {e}")
    sys.exit(1)

async def main():
    # Check expiry first
    valid, days = kenobe_core.check_expiry()
    if not valid:
        sys.exit(1)
        
    # Show logo
    kenobe_core.show_logo()
    
    # Main menu loop
    while True:
        kenobe_core.show_menu()
        choice = input().strip()
        
        if choice == '1':
            kenobe_core.portal_url = kenobe_core.fetch_portal()
        elif choice == '2':
            print("Enter Portal URL: ", end="")
            kenobe_core.portal_url = input().strip()
        elif choice == '3':
            print("Enter Mode (6, 7, 8, ascii-lower, all): ", end="")
            kenobe_core.mode = input().strip()
        elif choice == '4':
            if not kenobe_core.portal_url:
                print("Please set Portal URL first!")
                continue
            await kenobe_core.run_bruteforce(kenobe_core.mode, kenobe_core.portal_url, kenobe_core.speed)
        elif choice == '5':
            # Recheck logic if needed, but the original script handles mostly in run_bruteforce
            print("Recheck functionality not fully separated in core. Run scanner instead.")
        elif choice == '6':
            kenobe_core.view_results()
        elif choice == '7':
            print("Exiting...")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\nInterrupted by user.")
