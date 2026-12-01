
from dotenv import load_dotenv
import os
load_dotenv("Day 6/.env")
app_name = os.getenv("APP_NAME")
app_version = os.getenv("APP_VERSION")
debug = os.getenv("DEBUG")
print("Application:", app_name)
print("Version:", app_version)
print("Debug:", debug)
