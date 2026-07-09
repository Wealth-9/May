#public dataset from AI-driven log-analytics.
#Apache dataset WEb server error log from a Linux System

import pandas as pd
from pathlib import Path

LOG_URL = "https://raw.githubusercontent.com/logpai/loghub/master/Apache/Apache_2k.log_structured.csv"
OUTPUT_PATH = Path("clean_weekend_apache_logs.csv")

def load_logs(source):
    df = pd.read_csv(source)
    return df

def clean_logs(df):
    df = df.copy()
    df.columns = df.columns.str.strip().str.lower()

    df = df.drop_duplicates()
    df["time"] = pd.to_datetime(df["time"], errors="coerce")

    df["level"] = df["level"].astype("string").str.lower().str.strip()

    df["content"] = df["content"].astype("string").str.replace(r"\s+", " ", regex=True)


    df = df.dropna(subset=["time", "level", "content"])

    df["weekday"] = df["time"].dt.day_name()

    #filters logs to only Saturday(5) and Sunday(6) Monday is 0-In Pandas
    weekend_logs = df[df["time"].dt.dayofweek.isin([5,6])].copy()


    weekend_logs["content_length"] = weekend_logs["content"].str.len()


    weekend_logs["is_high_severity"] = weekend_logs["level"].isin(["error", "crit", "alert", "emerg"])
    return weekend_logs

def save_clean_logs(df, output_path):
    df.to_csv(output_path,index=False)

def main():
    logs = load_logs(LOG_URL)

    clean_weekend_logs = clean_logs(logs)

    save_clean_logs(clean_weekend_logs, OUTPUT_PATH)

    print("Rows saved: ", len(clean_weekend_logs))
    print("Output File: ", OUTPUT_PATH)

if __name__ == "__main__":
    main()

#to test if datset loaded correctly.   
logs = load_logs(LOG_URL)
print(logs.head())
print(logs.columns)
print(logs.shape)

print(clean_weekend_logs.head())
print(clean_weekend_logs.columns)
print(clean_weekend_logs.shape)
print(clean_weekend_logs["weekday"].value_counts())
print(clean_weekend_logs["level"].value_counts())