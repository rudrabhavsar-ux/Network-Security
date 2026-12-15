import collections
import os
import sys
from dotenv import load_dotenv
import certifi
import json
import pandas as pd
import numpy as np
import pymongo
from networksecurity.logging.logger import logging
from networksecurity.exception.exception import NetworkSecurityException

load_dotenv()
ca=certifi.where()

MONGO_DB_URL=os.getenv("MONGODB_URI")

class NetworkDataExtract():

    def __init__(self):
        try:
            pass
        except Exception as e:
            raise NetworkSecurityException(e,sys)

    def csv_to_json(self,file_path):
        try:
            logging.info(f"Reading CSV file from: {file_path}")
            data=pd.read_csv(file_path)
            data=data.reset_index(drop=True)
            records=list(json.loads(data.T.to_json()).values())
            return records
        except Exception as e:
            raise NetworkSecurityException(e,sys)

    def insert_to_mongo(self,records,database,collections):
        mongo_client = None
        try:
            mongo_client = pymongo.MongoClient(MONGO_DB_URL, tlsCAFile=certifi.where())
            db = mongo_client[database]
            col = db[collections]
            col.insert_many(records)
            logging.info(f"Inserted {len(records)} records into {database}.{collections}.")
            return(len(records))
        except Exception as e:
            raise NetworkSecurityException(e,sys)
        finally :
            if mongo_client is not None:
                mongo_client.close()

if __name__=="__main__":
    File_path=r"Network_Data\phisingData.csv"
    database="Rudra"
    collections="NetworkData"
    networkobj=NetworkDataExtract()
    records=networkobj.csv_to_json(File_path)
    no_of_records=networkobj.insert_to_mongo(records,database,collections) 
    print(no_of_records)