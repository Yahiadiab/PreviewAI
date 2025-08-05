import logging
import os

# Load environment variables from .env file if it exists
from dotenv import load_dotenv
load_dotenv()

def setup_logger(name=__name__):
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(message)s"
    )
    return logging.getLogger(name)