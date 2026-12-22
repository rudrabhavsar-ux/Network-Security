from multiprocessing import process
import sys
import os
import numpy as np
import pandas as pd
from networksecurity.exception.exception import NetworkSecurityException
from networksecurity.logging.logger import logging
from networksecurity.entity.config_entity import DataTransformationConfig
from sklearn.impute import KNNImputer
from sklearn.pipeline import Pipeline
from networksecurity.constant.training_pipeline import TARGET_COLUMN,DATA_TRANSFORMATION_IMPUTER_PARAMS
from networksecurity.entity.artifact_entity import (
    DataValidationArtifact,
    DataTransformationArtifact
)
from networksecurity.utils.main_utils.utils import (
    save_numpy_array,
    save_object
)

class DataTransformation:
    def __init__(self,data_validation_artifact:DataValidationArtifact,data_transformation_config:DataTransformationConfig):
        try:
            self.data_validation_artifact:DataValidationArtifact=data_validation_artifact
            self.data_transformation_config:DataTransformationConfig=data_transformation_config
        except Exception as e:
            raise NetworkSecurityException(e,sys)
    
    @staticmethod
    def read_data(file_path)->pd.DataFrame:
        try:
            return pd.read_csv(file_path)
        except Exception as e:
            raise NetworkSecurityException(e,sys)

    def get_data_transformer(cls)->Pipeline:
        try:
            imputer:KNNImputer=KNNImputer(**DATA_TRANSFORMATION_IMPUTER_PARAMS)
            logging.info(f"Initializing KNN Imputer with parameters : {DATA_TRANSFORMATION_IMPUTER_PARAMS}")
            processor:Pipeline=Pipeline([("imputer",imputer)])
            return processor
        except Exception as e:
            raise NetworkSecurityException(e,sys)

    def initiate_data_transformation(self)->DataTransformationArtifact:
        try:
            logging.info("Data Transformation Initiated")
            train_df=self.read_data(self.data_validation_artifact.valid_train_file_path)
            test_df=self.read_data(self.data_validation_artifact.valid_test_file_path)

            input_train_df=train_df.drop(columns=[TARGET_COLUMN])
            target_train_df=train_df[TARGET_COLUMN]
            target_train_feature=target_train_df.replace(-1,0)

            input_test_df=test_df.drop(columns=[TARGET_COLUMN])
            target_test_df=test_df[TARGET_COLUMN]
            target_test_feature=target_test_df.replace(-1,0)
            
            processor=self.get_data_transformer()
            preprocessor_obj=processor.fit(input_train_df)
            
            transformed_train_data=preprocessor_obj.transform(input_train_df)
            transformed_test_data=preprocessor_obj.transform(input_test_df)

            train_arr=np.c_[transformed_train_data,np.array(target_train_df)]
            test_arr=np.c_[transformed_test_data,np.array(target_test_df)]

            save_numpy_array(self.data_transformation_config.transformed_train_file_path,train_arr)
            save_numpy_array(self.data_transformation_config.transformed_test_file_path,test_arr)
            save_object(self.data_transformation_config.transformed_object_file_path,preprocessor_obj)

            save_object("final_models/preprocessor.pkl",preprocessor_obj)

            data_transformation_artifact=DataTransformationArtifact(
                transformed_object_file_path=self.data_transformation_config.transformed_object_file_path,
                transformed_train_file_path=self.data_transformation_config.transformed_train_file_path,
                transformed_test_file_path=self.data_transformation_config.transformed_test_file_path
            )

            return data_transformation_artifact

        except Exception as e:
            raise NetworkSecurityException(e,sys)