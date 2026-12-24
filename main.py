import time
import os
import sys
import random


min = 0
break_min = 0
show_time = 0
motivational_quotes = ["Keep going!", "Stay focused!", "Get off of that Y0uTube!", "You can do it!", "Almost there!", "Don't give up!", "Keep pushing!", "Stay strong!", "Focus on your goals!", "Believe in yourself!", "One small step for man, one giant leap for mankind!"]    
x = 0

def delete_last_line():
    # https://linustechtips.com/topic/1257798-delete-last-line-in-console-python-3/
    """Use this function to delete the last line in the STDOUT"""
    sys.stdout.write('\x1b[1A')
    sys.stdout.write('\x1b[2K')
    sys.stdout.flush()

def loading_loop():
    print("[=        ]")
    time.sleep(0.2)
    delete_last_line()
    print("[==       ]")
    time.sleep(0.2)
    delete_last_line()
    print("[===      ]")
    time.sleep(0.2)
    delete_last_line()
    print("[====     ]")
    time.sleep(0.2)
    delete_last_line()
    print("[=====    ]")
    time.sleep(0.2)
    delete_last_line()
    print("[======   ]")
    time.sleep(0.2)
    delete_last_line()
    print("[=======  ]")
    time.sleep(0.2)
    delete_last_line()
    print("[=========]")
    time.sleep(2)

def countdown(minutes, break_minutes):
    show_time = 0
    x = random.choice(f"Quote(s) of the day: {motivational_quotes}\n")
    for i in range(minutes * 60, 0, -1):
        print(f"Time remaining (focus): {i // 60}:{i % 60:02d}")
        if show_time != 30:
            print(x)
            show_time += 1
            if show_time == 30:
                show_time = 0
                x = random.choice(f"Quote(s) of the day: {motivational_quotes}\n")
        time.sleep(1)
        os.system("clear")

    show_time = 0
    x = random.choice(f"Quote(s) of the day: {motivational_quotes}\n")
    for i in range(break_minutes * 60, 0, -1):
        print(f"Time remaining (break): {i // 60}:{i % 60:02d}")
        if show_time != 30:
            print(x)
            show_time += 1
            if show_time == 30:
                show_time = 0
                x = random.choice(f"Quote(s) of the day: {motivational_quotes}\n")
        time.sleep(1)
        os.system("clear")
    print("Pomodoro complete! Take a break or start another session.")
    time.sleep(1)
    

        



os.system("clear")


while True:
    option = 0
    print("~~~Pomodoro Timer~~~")
    print("Select an option:")
    print("[1] Start Pomodoro")
    print("[2] Custom Pomodoro")
    print("[3] Exit")
    try:
        option = int(input("> "))
    except ValueError:
        print("Invalid input. Please enter a number.")
        time.sleep(1)
        os.system("clear")

    else:
        loading_loop()
        os.system("clear")
        while True:
            if option == 1:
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
                break
                            
            elif option == 2:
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
                        os.system("clear")
                        break
                if min != 0:
                    countdown(min, break_min)

                
            elif option == 3:
                print("uhh... thanks for using my pomodoro timer!")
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
            
        
