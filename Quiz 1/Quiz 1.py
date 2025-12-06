print(" *** Seconds to HH MM SS ***")
seconds = int(input("Enter seconds : "))
print(f"{seconds:,} => ",end="")
if seconds >= 3600:
    hour = seconds // 3600
    if hour < 10:
        print(f"0{hour}:", end="")
    else:
        print(f"{hour}:", end="")
    seconds = seconds % 3600
else:
    print("00:",end="")

if seconds >= 60:
    minutes = seconds // 60
    if minutes < 10:
        print(f"0{minutes}:", end="")
    else:
        print(f"{minutes}:", end="")
    seconds = seconds % 60
else:
    print("00:", end="")
    
if seconds < 10:
    print(f"0{seconds}")
elif seconds == 0:
    print(f"00")
else:
    print(f"{seconds}")
print("===== End of program =====")