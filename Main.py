import os, time
os.system("clear")

if os.path.isfile("DATA"):
    pass
else:
    print("Auto Log in (Please use ATOM internet)..")
    time.sleep(1)
    import Login
    
print("Loading...🔄")
import Dashboard
print("_" * 25 + "\n")
choice = input("1: Log in (Please use ATOM internet)\n2: Play (City Run)\n0: exit\n\nchoice: ")
if (choice == "1"):
    import Login
elif (choice == "0"):
    exit()