print(" *** Transform second ***")
seconds = int(input("Enter seconds : "))
try:
    seconds = float(seconds)
    seconds = int(seconds)
except:
    print(f"! ! ! please enter a whole number ==> {seconds}")
    print(f"This number ({seconds}) is not VALID !!!")
    print("===== program end =====")
    quit()
if seconds < 0:
    print(f"This number ({seconds}) is not VALID !!!")
    print("===== program end =====")
    quit()

print(f"{seconds:,} seconds ==> ", end="")

if seconds >= 604800:
    weeks = seconds // 604800
    seconds = seconds % 604800
    if weeks == 1:
        print(f"{weeks} week ",end="")
    else:
        print(f"{weeks} weeks ",end="")

if seconds >= 86400:
    days = seconds // 86400
    seconds = seconds % 86400
    if days == 1:
        print(f"{days} day ",end="")
    else:
        print(f"{days} days ",end="")

if seconds >= 3600:
    hours = seconds // 3600
    seconds = seconds % 3600
    if hours == 1:
        print(f"{hours} hour ", end="")
    else:
        print(f"{hours} hours ", end="")

if seconds >= 60:
    minutes = seconds // 60
    seconds = seconds % 60
    if minutes == 1:
        print(f"{minutes} minute ", end="")
    else:
        print(f"{minutes} minutes ", end="")

if seconds != 0:
    if seconds == 1:
        print(f"{seconds} second")
    else:
        print(f"{seconds} seconds")
else:
    print()
    
print("===== program end =====")