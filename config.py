from dotenv import load_dotenv
import os

# loads variables from the .env file
load_dotenv()

# reads variables from .env
DATABASE_PATH = os.getenv("DATABASE_PATH")
CSV_PATH = os.getenv("CSV_PATH")

MAX_TEMPERATURE = float(os.getenv("MAX_TEMPERATURE"))
MIN_PRESSURE = float(os.getenv("MIN_PRESSURE"))

