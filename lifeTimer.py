import tkinter as tk
import datetime
import configparser
config=configparser.ConfigParser()
config.read("life_timer_setting.ini",encoding="utf-8")

# 生年月日
y = int(config["setting"]["year"])
m = int(config["setting"]["month"])
d = int(config["setting"]["day"])
birth=datetime.datetime(y,m,d)
#birth = datetime.datetime(1996, 9, 24)
# 目標年齢

target_age = int(config["setting"]["deathAge"])
# except Exception as e:
#     y = int(config["setting"]["DeadYear"])
#     m = int(config["setting"]["DeadMonth"])
#     d = int(config["setting"]["DeadDay"])
#     target_age = datetime.datetime(y, m, d)
#     target_date = datetime.datetime(birth.year + target_age, birth.month, birth.day)

target_date = datetime.datetime(birth.year + target_age, birth.month, birth.day)

def update_timer():
    now = datetime.datetime.now()
    remaining = target_date - now

    #years = remaining.days // 365
    #days = remaining.days % 365
    #hours = remaining.seconds // 3600
    #minutes = (remaining.seconds % 3600) // 60
    #seconds = remaining.seconds % 60
    seconds=(remaining.days *24*60*60)+remaining.seconds

    text = f"残り{seconds}秒"
    label.config(text=text)

    # 1000ms（1秒）ごとに更新
    root.after(1000, update_timer)

# ウィンドウ作成
root = tk.Tk()
root.title("人生カウントダウンタイマー")
root.geometry("250x60")

label = tk.Label(root, text="", font=("Meiryo", 20))
label.pack(expand=True)

update_timer()
root.mainloop()