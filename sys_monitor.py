import psutil
from datetime import datetime
import os

# Me file ekata thama data record wenne
LOG_FILE = "system_logs.txt"

def get_size(bytes, suffix="B"):
    factor = 1024
    for unit in ["", "K", "M", "G", "T", "P"]:
        if bytes < factor:
            return f"{bytes:.2f}{unit}{suffix}"
        bytes /= factor

def log_message(message):
    # 'a' (append) mode eken open karanne parana data delete nokara aluth ewa yataata danna
    with open(LOG_FILE, "a") as f:
        f.write(message + "\n")
    print(message) # Terminal eketh pennanna

def monitor_system():
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    log_message(f"\n--- System Report: {timestamp} ---")
    
    # CPU usage
    cpu = psutil.cpu_percent(interval=1) # 1 second sample ekak gannawa accuracy ekata
    log_message(f"CPU Usage: {cpu}%")
    
    # RAM usage
    svmem = psutil.virtual_memory()
    log_message(f"RAM Usage: {get_size(svmem.used)} / {get_size(svmem.total)} ({svmem.percent}%)")
    
    # Disk usage
    partition_usage = psutil.disk_usage('/')
    log_message(f"Disk Usage (C:): {get_size(partition_usage.used)} / {get_size(partition_usage.total)} ({partition_usage.percent}%)")
    
    log_message("-" * 40)

if __name__ == "__main__":
    monitor_system()