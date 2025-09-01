import os
from datetime import datetime, timedelta

def ensure_dir(path):
    if not os.path.exists(path):
        os.makedirs(path)

def get_date_range(months=6):
    end_date = datetime.today()
    start_date = end_date - timedelta(days=30*months)
    return start_date.strftime('%Y-%m-%d'), end_date.strftime('%Y-%m-%d')