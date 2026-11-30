import time

timer_min = 0
timer_hour = 0

while True:
    try:
        timer = int(input('Set a countdown timer: '))
        if timer > 0:
            break
        else:
            print('Enter a number above 0')
    except ValueError:
        print('Enter a number')


if timer > 59:
    timer_min = timer // 60
    timer = timer - timer_min * 60
if timer_min > 59:
    timer_hour = timer_min // 60
    timer_min = timer_min - timer_hour * 60

while True:
    print(f'{timer_hour:02}:{timer_min:02}:{timer:02}')
    if timer == 0 and timer_min > 0:
        timer_min -= 1
        timer = 59
    elif timer_min == 0 and timer_hour > 0:
        timer_hour -= 1
        timer_min = 59
        timer = 59
    elif timer == 0 and timer_min == 0 and timer_hour > 0:
        timer_hour -= 1
        timer_min = 59
        timer = 59
    elif timer > 0 and timer_min > 0:
        timer -= 1
    elif timer_min == 0 and timer_hour == 0:
        timer -= 1
    elif timer_min == 0 and timer > 0 and timer_hour > 0:
        timer -= 1
    time.sleep(1)
    if timer == 0 and timer_min == 0 and timer_hour == 0:
        print(f'00:00:{timer:02}')
        break