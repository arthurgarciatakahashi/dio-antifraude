import os
from dotenv import load_dotenv
load_dotenv()

class Config:
    ENDPOINT = os.getenv("ENDPOINT")
    AZURE_STORAGE_CONNECTION_STRING = os.getenv("AZURE_STORAGE_CONNECTION_STRING")
    KEY = os.getenv("SUBSCRIPTION_KEY")
    CONTAINER_NAME = os.getenv("CONTAINER_NAME")