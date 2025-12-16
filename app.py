from flask import Flask, render_template, request, jsonify
import datetime
import time
import threading
import winsound

app = Flask(__name__)

alarm_running = False

def alarm_clock(hour, minute):
    global alarm_running
    alarm_running = True

    while alarm_running:
        now = datetime.datetime.now()
        if now.hour == hour and now.minute == minute:
            winsound.Beep(5500, 30000)
            alarm_running = False
        time.sleep(1)

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/set_alarm', methods=['POST'])
def set_alarm():
    data = request.get_json()
    hour = int(data['hour'])
    minute = int(data['minute'])

    threading.Thread(
        target=alarm_clock,
        args=(hour, minute),
        daemon=True
    ).start()

    return jsonify({"status": f"Alarm set for {hour:02d}:{minute:02d}"})

if __name__ == '__main__':
    app.run(debug=True)
