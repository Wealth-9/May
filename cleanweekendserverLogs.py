#public dataset from AI-driven log-analytics.
#Apache dataset WEb server error log from a Linux System

import pandas as pd
from pathlib import Path

LOG_URL = "https://raw.githubusercontent.com/logpai/loghub/master/Apache/Apache_2k.log_structured.csv"
OUTPUT_PATH = Path("clean_weekend_apache_logs.csv")

def load_logs(source):
    df = pd.read_csv(source)
    return df

