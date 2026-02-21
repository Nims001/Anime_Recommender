import os
import logging
from datetime import datetime


LOGS_DIR = "logs"
#if logs directory does not exist, create it
if not os.path.exists(LOGS_DIR):
    os.makedirs(LOGS_DIR)


#os.makedirs(LOGS_DIR, exist_ok=True) will also work, it won't create the directory if 
#it already exists



#create log file name with current timestamp
#from datetime function we get current date and time
#we want it to be in the format YYYY-MM-DD_HH-MM-SS
#this format is turned to string (.log is also added at the end)
#then os.path.join is used to create the full path of the log file
#this creates the log file with the name: YYYY-MM-DD_HH-MM-SS.log in the logs directory
#and assign it to LOG_FILE variable
LOG_FILE=os.path.join(LOGS_DIR, f"{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.log")



#configure logging settings


logging.basicConfig(
    filename=LOG_FILE,
    
    #level=logging.INFO
    #This acts as a gatekeeper. 
    #The logging module has a hierarchy of "severity" levels.
    #By setting it to INFO, you are telling Python: "Ignore the tiny details (DEBUG), record others"
    
    level =logging.INFO,

    #this is the format in which the each log message will be recorded in the log file
    #the format includes timestamp, log level and the actual log message
    #example: [2026-01-27 20:01:26,123] - INFO - System started successfully
    format='[%(asctime)s] - %(levelname)s - %(message)s'
)

def get_logger(name):
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)
    return logger

