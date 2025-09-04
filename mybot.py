from datetime import datetime
import random
import time
import sys

#thu vien thu ngay 
thu_tieng_nhat = {
    'Monday': '月曜日',
    'Tuesday': '火曜日',
    'Wednesday': '水曜日',
    'Thursday': '木曜日',
    'Friday': '金曜日',
    'Saturday': '土曜日',
    'Sunday': '日曜日'
}

#thu vien tinh toan
def is_math_expression(text):
    allowed_chars = "0123456789+-*/()."
    return all(char in allowed_chars for char in text) 

#thay doi toc do hien thi chu nhu nguowi nhap
def type_print(text):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(0.05)
    print()

class MyBot:
    def __init__(self, name="ダットさんのAIです"):
        self.name = name
        self.lucky_colors = ["🔴赤", "🟢緑", "🔵青", "🟡黄", "🟣紫", "🟠オレンジ", "⚪白", "⚫黒"]
        
    #挨拶（時間帯による）      
    def get_time_greeting(self):
        hour = datetime.now().hour
        if 5 <= hour < 11:
            return "おはようございます☀️"
        elif 11 <= hour < 18:
            return "こんにちは🌤️"
        else:
            return "こんばんは🌙"        
            
    #和暦変換
    def to_wareki(self, year):
        try:
            year = int(year)
            if year >= 2019:
                return f"令和{year - 2018}年"
            elif year >= 1989:
                return f"平成{year - 1988}年"
            elif year >= 1926:
                return f"昭和{year - 1925}年"
            else:
                return "対応していない年です。"
        except ValueError:
            return "西暦は数字で入力してください。"
        
    #天気予想（東京都）
    def weather_tokyo(self):
        fake_weather = ["☀️晴れ", "☁️くもり", "🌧️雨", "⛈️雷雨", "🌤️晴れ時々くもり"]
        return f"明日の東京都の天気は {random.choice(fake_weather)} の予想です📡"   
         
    #数あてゲーム
    def number_game(self):
        number = random.randint(1, 10)
        type_print("1から10の間の数字を当ててください！🎯")
        try:
            guess = int(input("あなたの予想："))
            if guess == number:
                return "正解！すごい！🎉"
            else:
                return f"残念...正解は {number} でした😢"
        except:
            return "数字で入力してください！" 
            
    #割り勘計算 
    def warikan(self, total, people):
        try:
            total = int(total)
            people = int(people)
            if people == 0:
                return "人数は1人以上にしてください⚠️"
            amount = total // people
            return f"一人あたり {amount} 円です💰"
        except:
            return "金額と人数は数字で入力してください💥"    
        
    #ラッキーカラー
    def lucky_color(self):
        return random.choice(self.lucky_colors)    
    
#bat dau chay chuong trinh vs bot
    def bonaoAI(self):
        type_print(f"{self.get_time_greeting()} 私は{self.name}です。終了したいときは「終了」と入力してください。")
        while True:
#neu de trong ko nhap gi thi yeu cau nhap            
            user_input = input("私: ").strip()
            if not user_input:
               type_print("Bot: 入力が空です。何か入力してください。")
               continue  
#khi muon ket thuc   
            elif "終了" in user_input or "bye" in user_input:
                type_print("Bot: さよなら。。。。")
                break
#cau chao hoi co the gap
            elif any(k in user_input.lower() for k in ["こんにちは", "hello", "xin chao", "おはよう", "こんばんは"]):
                type_print(f"Bot: {self.get_time_greeting()} 私は{self.name}です。")
#hoi ten
            elif "名前" in user_input:
                type_print(f"Bot: 私の名前は {self.name} です。")
#xem gio hien tai
            elif "何時" in user_input:
                now = datetime.now().strftime("今の時間は %H時%M分%S秒 です。")
                type_print(f"Bot: {now}")
#xem lich ngay hom nay
            elif "何日" in user_input:
                now = datetime.now()
                thu = thu_tieng_nhat[now.strftime("%A")]
                ngay = now.strftime("%Y年%m月%d日")
                type_print(f"Bot: 今日は{thu}、{ngay}です。")
#chuyen doi lich
            elif "西暦" in user_input and "年" in user_input:
                year_str = user_input.replace("西暦", "").replace("年", "").strip()
                result = self.to_wareki(year_str)
                type_print(f"Bot: {year_str}年 は日本の元号で {result} です。")
#thoi tiet
            elif "明日の天気" in user_input:
              type_print(self.weather_tokyo())
#tinh toan
            elif is_math_expression(user_input):
                try:
                    result = eval(user_input)
                    type_print(f"Bot: 答えは {result} です🧠")
                except:
                    type_print("Bot: 計算ができませんでした。")
#chia tien thanh toan
            elif "割り勘" in user_input:
                total = input("合計金額：")
                people = input("人数：")
                type_print(self.warikan(total, people))
#lucky color
            elif "color" in user_input or "カラー" in user_input:
                color = self.lucky_color()
                type_print(f"Bot: 今日のラッキーカラーは {color} です。")
#game doan so
            elif "数あてゲーム" in user_input or "ゲーム" in user_input:
                type_print(self.number_game())
#ko biet cau tra loi
            else:
                type_print("Bot: すみません。まだ分かりません。")

# ---- Khởi chạy chương trình ----
if __name__ == "__main__":
    bot = MyBot()
    bot.bonaoAI()
