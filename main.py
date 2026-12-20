from scipy.stats import triang
from networksecurity.components import data_transformation
from networksecurity.components.model_trainer import ModelTrainer
from networksecurity.entity.config_entity import ModelTrainerConfig, TrainingPipelineConfig
from networksecurity.entity.config_entity import DataIngestionConfig
from networksecurity.entity.config_entity import DataValidationConfig
from networksecurity.entity.config_entity import DataTransformationConfig
from networksecurity.exception.exception import NetworkSecurityException
from networksecurity.logging.logger import logging
from networksecurity.components.data_ingestion import DataIngestion
from networksecurity.components.data_validation import DataValidation
from networksecurity.components.data_transformation import DataTransformation
import sys

if __name__=="__main__":
    try:
        training_pipeline_config=TrainingPipelineConfig()
        
        data_ingestion_config=DataIngestionConfig(training_pipeline_config)
        data_ingestion=DataIngestion(data_ingestion_config)
        logging.info("Initiate Data Ingestion")
        data_ingestion_artifact=data_ingestion.initialise_data()
        logging.info("Data Initialisation Completed")
        print(data_ingestion_artifact)
        
        data_validation_config=DataValidationConfig(training_pipeline_config)
        data_validation=DataValidation(data_ingestion_artifact,data_validation_config)
        logging.info("Initiate Data Validation")
        data_validation_artifact=data_validation.initialize_data()
        logging.info("Data Validation Completed")
        print(data_validation_artifact)
        
        data_transformation_config=DataTransformationConfig(training_pipeline_config)
        data_transformation=DataTransformation(data_validation_artifact,data_transformation_config)
        logging.info("Initiate Data Transformation")
        data_transformation_artifact=data_transformation.initiate_data_transformation()
        logging.info("Data Transformation Completed")
        print(data_transformation_artifact)

        model_trainer_config=ModelTrainerConfig(training_pipeline_config)
        model_trainer=ModelTrainer(data_transformation_artifact,model_trainer_config)
        logging.info("Model Training Started")
        model_trainer_artifact=model_trainer.initiate_model_trainer()
        logging.info("Model Trained Successfully")
        print(model_trainer_artifact)

    except Exception as e:
        raise NetworkSecurityException(e,sys)