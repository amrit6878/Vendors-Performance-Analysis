import pandas as pd
import os
from sqlalchemy import create_engine
import logging
import time

# Create the log directory if it doesn't exist
if not os.path.exists('log'):
    os.makedirs('log')

logging.basicConfig(
    filename = "log/ingestion_db.log",
    level = logging.DEBUG,
    format = "%(asctime)s - %(levelname)s - %(message)s",
    filemode = 'a'
)

# Assistant
engine = create_engine('sqlite:///inventory.db')

for file in os.listdir('data'):
    print(file)

# creating a function to ingest the data into database, which will be called in the above for loop after reading it successfully
def ingest_db(df,table_name, engine):
    '''this function is called to ingest the dataframe in the database'''
    df.to_sql(table_name, con=engine, if_exists = 'replace', index = False)  # Fixed 'Flase' to False

def load_raw_data():
    '''this function will read the files and ingest only CSVs files as df into the database along with proper logging'''
    start = time.time()
    for file in os.listdir('data'):
        if file.endswith('.csv'):
            print(file)
            df = pd.read_csv('data/'+file)
            logging.info(f"Ingesting {file} in db")
            ingest_db(df, file[:-4], engine)
    end = time.time()
    logging.info(f'Ingestion Completed in {(end-start)/60} time')  # Fixed string formatting

if __name__ == '__main__':
    load_raw_data()