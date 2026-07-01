import sys
import time

# کۆدەکان بۆ ڕەنگکردنی دەق
RED = "\033[91m"
GREEN = "\033[92m"
RESET = "\033[0m"

def main():
    # نیشاندانی ناوی A R A N بە ڕەنگی سوور
    print(f"{RED}")
    print("  _   _   ___   _   _  ")
    print(" / \ | | | _ \ | \ | | ")
    print("/ _ \| | |   / |  \| | ")
    print("/_/ \_\_| |_|_\ |_|\_| ")
    print(f"{RESET}")

    # داواکردنی پاسۆرد
    password = input(f"{GREEN}Enter Password: {RESET}")
    
    if password == "$$$$$$$$":
        print(f"{GREEN}Access Granted!{RESET}")
        time.sleep(1)
        
        # لیستەی هەڵبژاردنەکان
        print(f"\n{RED}--- SELECT AN OPTION ---{RESET}")
        print("1- 1000 view")
        print("2- 2000 view")
        print("3- 4000 view")
        print("4- 6000 view")
        print("5- 10K view")
        
        choice = input(f"\n{GREEN}Enter your choice (1-5): {RESET}")
        
        if choice in ['1', '2', '3', '4', '5']:
            print(f"\n{GREEN}Processing request for option {choice}...{RESET}")
            # لێرەدا دەتوانیت لۆجیکی زیاتر دابنێیت
            time.sleep(2)
            print("Done!")
        else:
            print(f"{RED}Invalid choice!{RESET}")
            
    else:
        print(f"{RED}Incorrect Password! Access Denied.{RESET}")

if __name__ == "__main__":
    main()
