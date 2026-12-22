import sys
import os
import pandas as pd
import pymongo

import certifi

from networksecurity.utils.ml_utils.model.estimator import NetworkModel
ca=certifi.where()

from dotenv import load_dotenv
load_dotenv()
mongo_db_url=os.getenv("MONGODB_URI")

from networksecurity.exception.exception import NetworkSecurityException
from networksecurity.logging.logger import logging
from networksecurity.pipeline.training_pipeline import TrainingPipeline

from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI,UploadFile,Request,File
from uvicorn import run as app_run
from fastapi.responses import Response

from networksecurity.utils.main_utils.utils import load_object
from networksecurity.constant.training_pipeline import DATA_INGESTION_COLLECTION_NAME, DATA_INGESTION_DATABASE_NAME

client=pymongo.MongoClient(mongo_db_url,tlsCAFile=ca)
database=client[DATA_INGESTION_DATABASE_NAME]
collection=database[DATA_INGESTION_COLLECTION_NAME]

app=FastAPI()
origins=["*"]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

from fastapi.templating import Jinja2Templates
templates=Jinja2Templates(directory="./templates")

@app.get("/")
async def index(request:Request):
    return templates.TemplateResponse(request,"index.html")

@app.get("/train")
async def train_route():
    try:
        train_pipeline=TrainingPipeline()
        train_pipeline.run_pipeline() 
        return Response("Training Completed Successfully")
    except Exception as e:
        raise NetworkSecurityException(e,sys)

@app.post("/predict")
async def predict_route(request:Request,file:UploadFile=File(...)):
    try:
        df=pd.read_csv(file.file)
        preprocessor=load_object("final_models/preprocessor.pkl")
        final_model=load_object("final_models/model.pkl")
        network_model=NetworkModel(preprocessor=preprocessor,model=final_model)
        y_pred=network_model.predict(df)
        df['predicted_column']=y_pred

        os.makedirs("prediction_output",exist_ok=True)
        df.to_csv("prediction_output/output.csv",index=False)

        # phishing is -1 (or 0 if retrained on 0/1 labels), legitimate is 1
        view=df.drop(columns="predicted_column")
        view.insert(0,"Verdict",["Phishing" if y<=0 else "Legitimate" for y in y_pred])
        phishing=int((y_pred<=0).sum())
        return templates.TemplateResponse(request,"table.html",{
            "table":view.to_html(index=False,border=0),
            "total":len(df),
            "phishing":phishing,
            "legitimate":len(df)-phishing,
        })
    except Exception as e:
        raise NetworkSecurityException(e,sys)

if __name__=="__main__":
    app_run(app,host="localhost",port=8000)