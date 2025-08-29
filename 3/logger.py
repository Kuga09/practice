import csv
import os
from datetime import datetime

def log_function(func):
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        
        username = os.getlogin()
        func_name = func.__name__
        timestamp = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
        
        file_exists = os.path.exists('logs.csv')
        
        with open('logs.csv', 'a', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            
            if not file_exists:
                writer.writerow(['username', 'function', 'timestamp'])
            
            writer.writerow([username, func_name, timestamp])
        
        return result
    return wrapper