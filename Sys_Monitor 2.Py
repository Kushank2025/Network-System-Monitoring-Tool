import psutil
import time # Time module eka loop ekata oona
from datetime import datetime

LOG_FILE = "system_logs.txt"

def get_size(bytes, suffix="B"):
    factor = 1024
    for unit in ["", "K", "M", "G", "T", "P"]:
        if bytes < factor:
            return f"{bytes:.2f}{unit}{suffix}"
        bytes /= factor

def log_message(message):
    with open(LOG_FILE, "a") as f:
        f.write(message + "\n")
    print(message)

def monitor_system():
    # Loop ekak athule thama check wenne
    try:
        print("Monitoring started... (Press Ctrl+C to stop)")
        while True:
            timestamp = datetime.now().strftime('%H:%M:%S')
            
            cpu = psutil.cpu_percent(interval=1)
            svmem = psutil.virtual_memory()
            disk = psutil.disk_usage('/').percent
            
            report = f"[{timestamp}] CPU: {cpu}% | RAM: {svmem.percent}% | Disk: {disk}%"
            
            # Simple Alerting Logic
            if svmem.percent > 80:
                report += " --> [WARNING: HIGH RAM USAGE!]"
            
            log_message(report)
            
            # Thappara 5k nawathila ayeth run wenna
            time.sleep(5) 
            
    except KeyboardInterrupt:
        print("\nMonitoring stopped by user.")

if __name__ == "__main__":
    monitor_system()