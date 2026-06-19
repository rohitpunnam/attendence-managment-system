# countdown level 1
import time
my_time = int(input("\033[97menter the time  : "))
while my_time > 0:
    seconds = my_time % 60
    minutes = int(my_time / 60) % 60
    hours = int(my_time / 3600)
    print(f"{hours}:{minutes:02}:{seconds:02}")
    time.sleep(1)
    my_time -= 1
print(f"\033[97mtimes up  \033[97m")

# using for loop
import time
my_time = int(input("\033[97menter the time  : "))
for x in range(my_time,0,-1):
    seconds = x % 60
    minutes = int(x / 60) % 60
    hours = int(x / 3600)
    print(f"{hours}:{minutes:02}:{seconds:02}")
    time.sleep(1)
   
print(f"\033[97mtimes up  \033[97m")



# countdown 
import time
import sys
my_time = int(input("\033[97menter the time  : "))

while my_time > 0:
    seconds = my_time % 60
    minutes = int(my_time / 60) % 60
    hours = int(my_time / 3600)
    if my_time <10:
        color = "\033[91m"
    elif my_time <30:
        color = "\033[93m"
    else:
        color = "\033[92m"
    reset = "\033[97m"
    blink = "\033[5m"
    print(f"{blink}{color}{hours}:{minutes:02}:{seconds:02}{reset}", end="\r")
    time.sleep(1)
    my_time -= 1

print(f"\n{blink}\033[97mtimes up  \033[97m")