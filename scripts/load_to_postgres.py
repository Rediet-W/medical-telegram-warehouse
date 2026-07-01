import os
import json
import pandas as pd
from sqlalchemy import create_engine

# Update with your local database credentials
DATABASE_URL = "postgresql+psycopg2://postgres:1234@localhost:5432/medical_db"
engine = create_engine(DATABASE_URL)

def load_to_postgres():
    raw_path = 'data/raw/telegram_messages'
    for root, _, files in os.walk(raw_path):
        for file in files:
            if file.endswith('.json'):
                with open(os.path.join(root, file), 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    df = pd.DataFrame(data)
                    # Load to 'raw.telegram_messages'
                    df.to_sql('telegram_messages', engine, schema='raw', 
                              if_exists='replace', index=False)
    print("Data loaded to raw.telegram_messages!")

if __name__ == "__main__":
    load_to_postgres()