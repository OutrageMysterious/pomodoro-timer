import time
import os
import sys
import random
from colorama import Fore, Back, Style

min = 0
break_min = 0
print(Style.RESET_ALL)

total_sessions = 0

total_min = 0
total_break_min = 0
total_time = 0
show_time = 0
loading_time = 0



motivational_quotes = ["Keep going!", "Stay focused!", "Get off of Y0uTube!", "You can do it!", "Almost there!", "Don't give up!", "Keep pushing!", "Stay strong!", "Focus on your goals!", "Believe in yourself!", "One small step for man, one giant leap for mankind!"]    
x = 0
name = ""

def delete_last_line():
    # https://linustechtips.com/topic/1257798-delete-last-line-in-console-python-3/
    """From ^, deletes the last line in the terminal"""
    sys.stdout.write('\x1b[1A')
    sys.stdout.write('\x1b[2K')
    sys.stdout.flush()

def loading_loop():
    print("[█        ]")
    time.sleep(0.2)
    delete_last_line()
    print("[██       ]")
    time.sleep(0.2)
    delete_last_line()
    print("[███      ]")
    time.sleep(0.2)
    delete_last_line()
    print("[████     ]")
    time.sleep(0.2)
    delete_last_line()
    print("[█████    ]")
    time.sleep(0.2)
    delete_last_line()
    print("[██████   ]")
    time.sleep(0.2)
    delete_last_line()
    print("[███████  ]")
    time.sleep(0.2)
    delete_last_line()
    print("[█████████]")
    time.sleep(2)

def countdown(minutes, break_minutes):
    numbers = [r"""
  /$$$$$$ 
 /$$$_  $$
| $$$$\ $$
| $$ $$ $$
| $$\ $$$$
| $$ \ $$$
|  $$$$$$/
 \______/ 
""", r"""
   /$$  
 /$$$$  
|_  $$  
  | $$  
  | $$  
  | $$  
 /$$$$$$
|______/        
""", r"""
  /$$$$$$ 
 /$$__  $$
|__/  \ $$
  /$$$$$$/
 /$$____/ 
| $$      
| $$$$$$$$
|________/
""", r"""
  /$$$$$$ 
 /$$__  $$
|__/  \ $$
   /$$$$$/
  |___  $$
 /$$  \ $$
|  $$$$$$/
 \______/        
""", r"""
 /$$   /$$
| $$  | $$
| $$  | $$
| $$$$$$$$
|_____  $$
      | $$
      | $$
      |__/      
""", r"""
 /$$$$$$$ 
| $$____/ 
| $$      
| $$$$$$$ 
|_____  $$
 /$$  \ $$
|  $$$$$$/
 \______/ 
""", r"""
  /$$$$$$ 
 /$$__  $$
| $$  \__/
| $$$$$$$ 
| $$__  $$
| $$  \ $$
|  $$$$$$/
 \______/ 
""", r"""
 /$$$$$$$$
|_____ $$/
     /$$/ 
    /$$/  
   /$$/   
  /$$/    
 /$$/     
|__/      
""", r"""
  /$$$$$$ 
 /$$__  $$
| $$  \ $$
|  $$$$$$/
 >$$__  $$
| $$  \ $$
|  $$$$$$/
 \______/ 
""", r"""
  /$$$$$$ 
 /$$__  $$
| $$  \ $$
|  $$$$$$$
 \____  $$
 /$$  \ $$
|  $$$$$$/
 \______/ 
"""]
    number_width = max(
        len(line) for number in numbers for line in number.splitlines()
    )

    colon_lines = [
    " ",
    " ",
    " /$$",
    "| $$",
    " ",
    " /$$",
    "| $$",
    " ",
    ]

    def render_time(seconds):
        time_text = f"{seconds // 60:02d}:{seconds % 60:02d}"
        parts = []

        for character in time_text:
            if character == ":":
                parts.append(colon_lines)
            else:
                parts.append(numbers[int(character)].splitlines())

        return "\n".join(
            " ".join(f"{line:<{number_width}}" for line in row).rstrip()
            for row in zip(*parts)
        )

    print(r"""
     ____  ____  _      ____  ____  ____  ____  ____    _____ _  _      _____ ____ 
    /  __\/  _ \/ \__/|/  _ \/  _ \/  _ \/  __\/  _ \  /__ __Y \/ \__/|/  __//  __\
    |  \/|| / \|| |\/||| / \|| | \|| / \||  \/|| / \|    / \ | || |\/|||  \  |  \/|
    |  __/| \_/|| |  ||| \_/|| |_/|| \_/||    /| \_/|    | | | || |  |||  /_ |    /
    \_/   \____/\_/  \|\____/\____/\____/\_/\_\\____/    \_/ \_/\_/  \|\____\\_/\_\
                
                """)
    show_time = 0
    x = f"Quote of the day: {random.choice(motivational_quotes)}"
    print(x)
    for i in range(minutes * 60, 0, -1):
        t = (minutes * 60 - i) / (minutes * 60) * 100
        print(f"Time remaining (focus):\n{render_time(i)}")
        print(
            f"\nYou're {t:.2f}% "
            "done with your focus time!"
        )
        if show_time != 30:
            print(x)
            show_time += 1
            if show_time == 30:
                show_time = 0
                x = f"Quote of the day: {random.choice(motivational_quotes)}"

        print("")
        if t >= 90:
            print("[█████████]")
        elif t >= 80:
            print("[████████ ]")
        elif t >= 70:
            print("[███████  ]")
        elif t >= 60:
            print("[██████   ]")
        elif t >= 50:
            print("[█████    ]")
        elif t >= 40:
            print("[████     ]")
        elif t >= 30:
            print("[███      ]")
        elif t >= 20:
            print("[██       ]")
        elif t >= 10:
            print("[█        ]")
        elif t >= 0:
            print("[         ]")

        
        
        time.sleep(1)
        os.system("clear")

    print(Fore.GREEN + "Congratulations! Focus time complete! Now take a break.")
    time.sleep(3)
    os.system("clear")
    print("Starting break timer in 3...")
    time.sleep(1)
    print("Starting break timer in 2...")
    time.sleep(1)
    print("Starting break timer in 1...")
    time.sleep(1)
    os.system("clear")
    print(Style.RESET_ALL)

    show_time = 0
    x = f"Quote of the day: {random.choice(motivational_quotes)}"

    for i in range(break_minutes * 60, 0, -1):
        t = (break_minutes * 60 - i) / (break_minutes * 60) * 100
        print(f"Time remaining (break):\n{render_time(i)}")
        print(
            f"\nYou're {t:.2f}% "
            "done with your break time!"
        )
        if show_time != 30:
            print(x)
            show_time += 1
            if show_time == 30:
                show_time = 0
                x = f"Quote of the day: {random.choice(motivational_quotes)}"


        if t >= 90:
            print("[█████████]")
        elif t >= 80:
            print("[████████ ]")
        elif t >= 70:
            print("[███████  ]")
        elif t >= 60:
            print("[██████   ]")
        elif t >= 50:
            print("[█████    ]")
        elif t >= 40:
            print("[████     ]")
        elif t >= 30:
            print("[███      ]")
        elif t >= 20:
            print("[██       ]")
        elif t >= 10:
            print("[█        ]")
        elif t >= 0:
                    print("[         ]")
        
        time.sleep(1)
        os.system("clear")
    print(Fore.GREEN + "Pomodoro complete! Take a break or start another session.")
    time.sleep(3)
    os.system("clear")
    print("Returning in 3...")
    time.sleep(1)
    print("Returning in 2...")
    time.sleep(1)
    print("Returning in 1...")
    time.sleep(1)
    os.system("clear")
    print(Style.RESET_ALL)

def timer(minutes):
    numbers = [r"""
      /$$$$$$ 
     /$$$_  $$
    | $$$$\ $$
    | $$ $$ $$
    | $$\ $$$$
    | $$ \ $$$
    |  $$$$$$/
     \______/ 
    """, r"""
       /$$  
     /$$$$  
    |_  $$  
      | $$  
      | $$  
      | $$  
     /$$$$$$
    |______/        
    """, r"""
      /$$$$$$ 
     /$$__  $$
    |__/  \ $$
      /$$$$$$/
     /$$____/ 
    | $$      
    | $$$$$$$$
    |________/
    """, r"""
      /$$$$$$ 
     /$$__  $$
    |__/  \ $$
       /$$$$$/
      |___  $$
     /$$  \ $$
    |  $$$$$$/
     \______/        
    """, r"""
     /$$   /$$
    | $$  | $$
    | $$  | $$
    | $$$$$$$$
    |_____  $$
          | $$
          | $$
          |__/      
    """, r"""
     /$$$$$$$ 
    | $$____/ 
    | $$      
    | $$$$$$$ 
    |_____  $$
     /$$  \ $$
    |  $$$$$$/
     \______/ 
    """, r"""
      /$$$$$$ 
     /$$__  $$
    | $$  \__/
    | $$$$$$$ 
    | $$__  $$
    | $$  \ $$
    |  $$$$$$/
     \______/ 
    """, r"""
     /$$$$$$$$
    |_____ $$/
         /$$/ 
        /$$/  
       /$$/   
      /$$/    
     /$$/     
    |__/      
    """, r"""
      /$$$$$$ 
     /$$__  $$
    | $$  \ $$
    |  $$$$$$/
     >$$__  $$
    | $$  \ $$
    |  $$$$$$/
     \______/ 
    """, r"""
      /$$$$$$ 
     /$$__  $$
    | $$  \ $$
    |  $$$$$$$
     \____  $$
     /$$  \ $$
    |  $$$$$$/
     \______/ 
    """]
    number_width = max(
        len(line) for number in numbers for line in number.splitlines()
    )  

    colon_lines = [
    " ",
    " ",
    " /$$",
    "| $$",
    " ",
    " /$$",
    "| $$",
    " ",
    ]

    def render_time(seconds):
        time_text = f"{seconds // 60:02d}:{seconds % 60:02d}"
        parts = []

        for character in time_text:
            if character == ":":
                parts.append(colon_lines)
            else:
                parts.append(numbers[int(character)].splitlines())

        return "\n".join(
            " ".join(f"{line:<{number_width}}" for line in row).rstrip()
            for row in zip(*parts)
        )
    

    show_time = 0
    x = f"Quote of the day: {random.choice(motivational_quotes)}"
    print(x)
    for i in range(minutes * 60, 0, -1):
        t = (minutes * 60 - i) / (minutes * 60) * 100
        print(f"Time remaining:\n{render_time(i)}")
        print(
            f"\nYou're {t:.2f}% "
            "done with your time!"
        )
        if show_time != 30:
            print(x)
            show_time += 1
            if show_time == 30:
                show_time = 0
                x = f"Quote of the day: {random.choice(motivational_quotes)}"

        print("")
        if t >= 90:
            print("[█████████]")
        elif t >= 80:
            print("[████████ ]")
        elif t >= 70:
            print("[███████  ]")
        elif t >= 60:
            print("[██████   ]")
        elif t >= 50:
            print("[█████    ]")
        elif t >= 40:
            print("[████     ]")
        elif t >= 30:
            print("[███      ]")
        elif t >= 20:
            print("[██       ]")
        elif t >= 10:
            print("[█        ]")
        elif t >= 0:
            print("[         ]")

        
        
        time.sleep(1)
        os.system("clear")
        print(Fore.GREEN + "Pomodoro complete! Take a break or start another session.")
        time.sleep(3)
        os.system("clear")
        print("Returning in 3...")
        time.sleep(1)
        print("Returning in 2...")
        time.sleep(1)
        print("Returning in 1...")
        time.sleep(1)
        os.system("clear")
        print(Style.RESET_ALL)


os.system("clear")

# main loop
while True:
    min = 0
    break_min = 0
    option = 0
    print(r""" Welcome to the...
     ____  ____  _      ____  ____  ____  ____  ____    _____ _  _      _____ ____ 
    /  __\/  _ \/ \__/|/  _ \/  _ \/  _ \/  __\/  _ \  /__ __Y \/ \__/|/  __//  __\
    |  \/|| / \|| |\/||| / \|| | \|| / \||  \/|| / \|    / \ | || |\/|||  \  |  \/|
    |  __/| \_/|| |  ||| \_/|| |_/|| \_/||    /| \_/|    | | | || |  |||  /_ |    /
    \_/   \____/\_/  \|\____/\____/\____/\_/\_\\____/    \_/ \_/\_/  \|\____\\_/\_\
                
                """)
    print("Select an option:")
    print("[1] Start Pomodoro")
    print("[2] Custom Pomodoro")
    print("[3] Normal Timer")
    print("[4] View User Stats")
    print("[5] Exit")
    try:
        option = int(input("> "))
    except ValueError:
        print("Invalid input. Please enter a number.")
        time.sleep(1)
        os.system("clear")

    else:
        loading_loop()
        loading_time += 3.4
        os.system("clear")
        while True:
            print(r""" Welcome to the...
 ____  ____  _      ____  ____  ____  ____  ____    _____ _  _      _____ ____ 
/  __\/  _ \/ \__/|/  _ \/  _ \/  _ \/  __\/  _ \  /__ __Y \/ \__/|/  __//  __\
|  \/|| / \|| |\/||| / \|| | \|| / \||  \/|| / \|    / \ | || |\/|||  \  |  \/|
|  __/| \_/|| |  ||| \_/|| |_/|| \_/||    /| \_/|    | | | || |  |||  /_ |    /
\_/   \____/\_/  \|\____/\____/\____/\_/\_\\____/    \_/ \_/\_/  \|\____\\_/\_\
            
            """)
            if option == 1:
                min = 0
                break_min = 0
                while True:
                    try:
                        print("Select length:")
                        print("[1] 25 minutes, 5 minutes break")
                        print("[2] 25 minutes, 15 minutes break")
                        print("[3] Back")
                        option = int(input("> "))
                    except ValueError:
                        print("Invalid input. Please enter a number.")
                        time.sleep(1)
                        os.system("clear")
                    else:
                        loading_loop()
                        loading_time += 3.4
                        os.system("clear")
                        if option == 1:
                            min = 25
                            break_min = 5
                            break
                        elif option == 2:
                            min = 25
                            break_min = 15
                            break
                        elif option == 3:             
                            option = -1
                            break
                if min != 0:
                    countdown(min, break_min)
                    total_min += min
                    total_break_min += break_min
                    total_time += min + break_min
                    total_sessions += 1
                break
                            
            elif option == 2:
                min = 0
                while True:
                    try:
                        print("Type length of focus time in minutes:")
                        min = int(input("> "))
                        print("Type length of break time in minutes:")
                        break_min = int(input("> "))
                    except ValueError:
                        print("Invalid input. Please enter a number for both inputs.")
                        time.sleep(1)
                        os.system("clear")
                    else:
                        loading_loop()
                        loading_time += 3.4
                        os.system("clear")
                        
                        if min <= 0 or break_min <= 0:
                            print("Invalid input. Please enter a positive number for both inputs.")
                            time.sleep(1)
                            os.system("clear")
                        else:
                            break

                countdown(min, break_min)
                total_min += min
                total_break_min += break_min
                total_time += min + break_min
                total_sessions += 1

                break

            elif option == 3:
                min = 0
                while True:
                    try:
                        print("Type length of timer in minutes:")
                        min = int(input("> "))
                    except ValueError:
                        print("Invalid input. Please enter a number for both inputs.")
                        time.sleep(1)
                        os.system("clear")
                    else:
                        loading_loop()
                        loading_time += 3.4
                        os.system("clear")
                        if min <= 0:
                            print("Invalid input. Please enter a positive number for both inputs.")
                            time.sleep(1)
                            os.system("clear")
                        else:
                            break

                timer(min)
                total_min += min
                total_time += min
                total_sessions += 1

                break

            elif option == 4:
                name = input("What's your name? \n> ")
                print(f"Hello, {name}! View your stats below:")
                time.sleep(1)
                print(f"Total sessions completed: {total_sessions}")
                time.sleep(2)
                if total_time > 60:
                    print(f"Total time spent: {total_time // 60} hours and {total_time % 60} minutes")
                else:
                    print(f"Total time spent: {total_time} minutes")
                time.sleep(2)
                print(f"That's a lot of time spent focusing! Keep it up!")
                time.sleep(1)
                print()
                
                if total_min > 60:
                    print(f"Total focus time (definitely not including breaks): {total_min // 60} hours and {total_min % 60} minutes")
                else:
                    print(f"Total focus time (definitely not including breaks): {total_min} minutes")
                time.sleep(2)

                if total_break_min > 60:
                    print(f"Total break time: {total_break_min // 60} hours and {total_break_min % 60} minutes")
                else:
                    print(f"Total break time: {total_break_min} minutes")
                time.sleep(2)


                print()

                try:
                    print(f"You spent {total_min/total_time*100:.2f}% of your time focusing and {total_break_min/total_time*100:.2f}% of your time on breaks. Nice work!")
                except ZeroDivisionError:
                    pass

                time.sleep(2)
                print(f"Total time spent on loading screens: {loading_time // 60} minutes and {loading_time % 60} seconds")
                time.sleep(10)
                os.system("clear")
                option = 0
                continue
                
                

            elif option == 5:
                print("Thanks for using my Pomodoro timer!")
                print("Made by OutrageMysterious. ")
                time.sleep(5)
                exit()

            elif option == -1:
                break
            else:
                print("Invalid option. Please select a valid option.")
                time.sleep(2)
                os.system("clear")
                break
            




        
