import datetime
import time

import alarm_db
import pygame


def play_alarm():
  sound_file = "my_alarm.mp3"
  print("WAKE UP!!!!")
  pygame.mixer.init()
  alarm = pygame.mixer.Sound(sound_file)
  alarm.play()
  while pygame.mixer.get_busy():
    time.sleep(0.1)

def set_time():
  alarms = [row[0] for row in alarm_db.get_time()]
  for index, alarm in enumerate(alarms, start=1):
    print(f"{index}| {alarm}")
  while True:
    current_time = datetime.datetime.now().strftime("%H:%M:%S")
    print(f"Current time: {current_time}", end="\r", flush=True)
    time.sleep(1)

    if current_time in alarms:
      print()
      play_alarm()
      alarm_db.delete_alarm(current_time)
      alarms.remove(current_time)
      

if __name__ == "__main__":
  alarm_time = input("Enter the alarm time (HH:MM:SS): ")
  
  if alarm_db.add_alarm(alarm_time):
    print(f"Alarm for {alarm_time} has been set")
  else:
    print("Alarm already existing.")

  if alarm_db.get_time():
    set_time()