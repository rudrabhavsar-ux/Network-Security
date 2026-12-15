import os
import sys
from tarfile import TarError 
import numpy as np
import pandas as pd

'''
Common Constants
'''

TARGET_COLUMN="Result"
PIPELINE_NAME="NetworkSecurity"
ARTIFACT_DIR="Artifacts"
FILE_NAME="phisingData.csv"

TRAIN_FILE_NAME="train.csv"
TEST_FILE_NAME="test.csv"

'''
Data Ingestion Constants
'''
DATA_INGESTION_COLLECTION_NAME :str ="NetworkData"
DATA_INGESTION_DATABASE_NAME :str ="Rudra"
DATA_INGESTION_DIR_NAME :str = "data_ingestion"
DATA_INGESTION_FEATURE_STORE :str ="feature_store"
DATA_INGESTION_INGESTED_DIR :str = "ingested"
DATA_INGESTION_TRAIN_TEST_SPLIT_RATION: float = 0.2
