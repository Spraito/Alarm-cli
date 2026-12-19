import sqlite3

connect = sqlite3.connect("alarm.db")
cursor = connect.cursor()
with open("schema.sql","r") as f:
  cursor.executescript(f.read())

def get_time():
  return cursor.execute("""SELECT "time" FROM alarms""").fetchall()

def delete_alarm(alarm_time: str):
  cursor.execute("""DELETE FROM "alarms" WHERE time = ?""", (alarm_time,))
  connect.commit()
  

def add_alarm(alarm_time:str):
  cursor.execute("""INSERT INTO "alarms"("time") VALUES (?)""", (alarm_time,))
  connect.commit()
  return cursor.lastrowid >=1