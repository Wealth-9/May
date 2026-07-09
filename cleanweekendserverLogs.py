#public dataset from AI-driven log-analytics.
#Apache dataset WEb server error log from a Linux System

import pandas as pd
from pathlib import Path

LOG_URL = "https://raw.githubusercontent.com/logpai/loghub/master/Apache/Apache_2k.log_structured.csv"
OUTPUT_PATH = Path("clean_weekend_apache_logs.csv")

def load_logs(source): #load_logs function that passes source(as a parameter)
    df = pd.read_csv(source) #reading csv file from sourcefrom url
    return df

def clean_logs(df):
    df = df.copy() #copying the dataset,so we don't tamper with original data.
    df.columns = df.columns.str.strip().str.lower()

    df = df.drop_duplicates() #to remove duplicate rows
    df["time"] = pd.to_datetime(df["time"], errors="coerce")

    df["level"] = df["level"].astype("string").str.lower().str.strip()

    df["content"] = df["content"].astype("string").str.replace(r"\s+", " ", regex=True).str.strip()# strip removes spaces,replace replaces many spaces with one


    df = df.dropna(subset=["time", "level", "content"])#drop rows where important fields are missing 

    df["weekday"] = df["time"].dt.day_name()

    #filters logs to only Saturday(5) and Sunday(6) Monday is 0-In Pandas
    weekend_logs = df[df["time"].dt.dayofweek.isin([5,6])].copy()


#tocount how long log message are,so as to filter our errors,or unusual behaviour
    weekend_logs["content_length"] = weekend_logs["content"].str.len() 
# to create a false/true column forserious log basedon columns passed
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
    print(clean_weekend_logs.head())
    print(clean_weekend_logs.columns)
    print(clean_weekend_logs.shape)
    print(clean_weekend_logs["weekday"].value_counts())
    print(clean_weekend_logs["level"].value_counts())

if __name__ == "__main__":
    main()

#to test if datset loaded correctly.   
logs = load_logs(LOG_URL)
print(logs.head())
print(logs.columns)
print(logs.shape)

