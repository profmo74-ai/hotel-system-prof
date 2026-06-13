from flask import Flask, render_template, request, redirect, session
import json
import os

app = Flask(__name__)
app.secret_key = "hotel_secret_key"

DATA_FILE = "rooms.json"

def load_rooms():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    else:
        rooms = []

        for i in range(101, 106):
            rooms.append({"id": i, "guest": "", "from": "", "to": "", "status": "متاح"})
        for i in range(201, 203):
            rooms.append({"id": i, "guest": "", "from": "", "to": "", "status": "متاح"})
        for i in range(301, 315):
            rooms.append({"id": i, "guest": "", "from": "", "to": "", "status": "متاح"})

        return rooms

rooms = load_rooms()

def save_rooms():
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(rooms, f, ensure_ascii=False, indent=4)

# 🔐 Login
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        if request.form['username'] == "admin" and request.form['password'] == "1234":
            session['logged_in'] = True
            return redirect('/')
        return "بيانات غلط"

    return render_template('login.html')

# 🚪 Logout
@app.route('/logout')
def logout():
    session.clear()
    return redirect('/login')

# 🏨 Dashboard
@app.route('/')
def index():
    if not session.get('logged_in'):
        return redirect('/login')

    search = request.args.get('search', '')
    status_filter = request.args.get('status', '')

    filtered = rooms

    if search:
        filtered = [r for r in filtered if search in str(r["id"])]

    if status_filter:
        filtered = [r for r in filtered if r["status"] == status_filter]

    return render_template('index.html', rooms=filtered)

# 📅 CALENDAR (الجديد)
@app.route('/calendar')
def calendar():
    if not session.get('logged_in'):
        return redirect('/login')

    return render_template('calendar.html', rooms=rooms)

# 🟢 Booking
@app.route('/book/<int:room_id>', methods=['POST'])
def book(room_id):
    for r in rooms:
        if r["id"] == room_id:
            r["guest"] = request.form['guest']
            r["from"] = request.form['from']
            r["to"] = request.form['to']
            r["status"] = "محجوز"
    save_rooms()
    return redirect('/')

# 🟢 Clear room
@app.route('/clear/<int:room_id>')
def clear(room_id):
    for r in rooms:
        if r["id"] == room_id:
            r["guest"] = ""
            r["from"] = ""
            r["to"] = ""
            r["status"] = "متاح"
    save_rooms()
    return redirect('/')

# 🚀 تشغيل السيرفر
if __name__ == '__main__':
if __name__ == "__main__":
    app.run()