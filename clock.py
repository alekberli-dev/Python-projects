import time

second = 0
minute = 0


while True:
    if minute > 0:
        if minute < 10:
            if second == 0:
                print(f"0{minute}:0{second}")
            else:
                print(f"0{minute}:{second}")
        else:
            if second == 0:
                print(f"{minute}:0{second}")
            else:
                print(f"{minute}:{second}")
    else:
        if second < 10:
            print(f"00:0{second}")
        else:
            print(f"00:{second}")
    second = second + 1
    time.sleep(1)
    if second == 60:
        minute = minute + 1
        second = 0




