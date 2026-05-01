# Real-Time System Health Dashboard 🚀

A full-stack system monitoring solution built with **Python**, **Flask**, and **Bootstrap**. This tool provides real-time insights into a computer's CPU, RAM, and Disk usage via a web-based dashboard.

## 🌟 Features
- **Real-time Monitoring:** Automatically updates system metrics every 2 seconds without refreshing the page.
- **Web Interface:** Clean, dark-themed dashboard using Bootstrap 5.
- **REST API:** Backend API endpoint (`/api/stats`) that serves system data in JSON format.
- **Cross-Platform:** Works on Windows, Linux, and macOS (powered by `psutil`).

## 🛠️ Tech Stack
- **Backend:** Python 3.x, Flask
- **Frontend:** HTML5, CSS3, JavaScript (Fetch API), Bootstrap 5
- **Data Collection:** psutil library

## ⚙️ Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/YOUR_USERNAME/system-health-dashboard.git](https://github.com/YOUR_USERNAME/system-health-dashboard.git)
   cd system-health-dashboard
   Install dependencies:

Bash
pip install flask psutil
Run the application:

Bash
python app.py
Access the Dashboard:
Open your browser and navigate to http://127.0.0.1:8080 (or http://localhost:8080).

📁 Project Structure
Plaintext
├── app.py              # Main Flask application & Backend Logic
├── templates/
│   └── index.html      # Dashboard UI & Frontend Script
└── system_logs.txt     # (Optional) Log file for historical data
📝 Challenges Overcome
Handled Python interpreter environment conflicts and package installation issues.

Integrated asynchronous JavaScript (AJAX) to fetch real-time data from the Python backend.

Implemented directory-specific template rendering in Flask to resolve TemplateNotFound errors.
