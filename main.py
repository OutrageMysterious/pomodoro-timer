import time
import os
import sys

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


option = 0
length = 0

os.system("clear")


while True:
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
        break

os.system("clear")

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
            break


elif option == 2:
    print("Type length of Pomodoro in minutes:")

else:
    print("Exiting...")


