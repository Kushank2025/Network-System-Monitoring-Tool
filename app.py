from flask import Flask, render_template, jsonify
import psutil

app = Flask(__name__)

@app.route('/')
def index():
    # Dashboard එකේ HTML page එක load කරනවා
    return render_template('index.html')

@app.route('/api/stats')
def stats():
    # JSON format එකෙන් system data ටික web page එකට යවනවා
    cpu = psutil.cpu_percent()
    ram = psutil.virtual_memory().percent
    disk = psutil.disk_usage('/').percent
    
    return jsonify({
        'cpu': cpu,
        'ram': ram,
        'disk': disk
    })

if __name__ == '__main__':
   app.run(debug=True, port=8080)