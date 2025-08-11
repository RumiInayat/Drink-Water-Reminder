#pip install plyer pyttsx3

from plyer import notification as noti
import time,os,pyttsx3

engine = pyttsx3.init()
os.system('cls')

print("-"*4,"Drink Water Reminder","-"*4)
title = "Hello Sir!"
msg = "Its Time To Drink Water."

while True:
    noti.notify(title=f"{title}" , message=f"{msg}", timeout=10)
    engine.say("Sir, TIme to drink water.")
    print("-"*20)
    print("Notification Sent!")
    time.sleep(3600)  # convert the minutes to seconds 1hr = 3600s
    engine.runAndWait()