

import os
import sys

from src.exception import CustomException
from src.logger import logging
import pandas as pd
from sklearn.model_selection import train_test_split
from dataclasses import dataclass


@dataclass
class DataIngestionConfig:
    train_data_path: str = os.path.join("artifact",'train.csv')
    test_data_path : str = os.path.join("artifact",'test.csv')
    raw_data_path : str = os.path.join('artifact','raw_data.csv')
    
class DataConfig:
    
    def __init__(self):
        self.Ingestion_config = DataIngestionConfig()
        
    def initiate_dataIngestion(self):
        logging.info("Enter the data ingestion method or component")
        try:
            df = pd.read_csv("notebooks/Music Recommendation System using Spotify New Dataset.csv")
            logging.info("read the dataset as DataFrame")
            
            os.makedirs(os.path.dirname(self.Ingestion_config.train_data_path),exist_ok=True)
            
            df.to_csv(self.Ingestion_config.raw_data_path,header=True,index=False)
            
            logging.info("train_test_split initiated")
            
            train_set,test_set = train_test_split(df,test_size=0.2,random_state=42)
            
            train_set.to_csv(self.Ingestion_config.train_data_path,index=False,header=True)
            test_set.to_csv(self.Ingestion_config.test_data_path,index=False,header=True)
            
            logging.info("Ingestion of the data is completed")
            
            return(
                self.Ingestion_config.train_data_path,
                self.Ingestion_config.test_data_path
            )            
               
            
        except Exception as e:
            raise CustomException(sys,e)
        

if __name__ == "__main__":
    obj = DataConfig()
    train_data,test_data = obj.initiate_dataIngestion()
        
    
    