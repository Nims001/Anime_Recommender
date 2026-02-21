import os
from dotenv import load_dotenv #will help us load the environment variables from the .env file

load_dotenv() #this will load the environment variables from the .env file into the system's environment variables

#acccessing the loaded environment variables using os.getenv() function and assigning them to variables in this config file
GROQ_API_KEY = os.getenv("GROQ_API_KEY") #this will get the value of the GROQ_API_KEY environment variable and assign it to the GROQ_API_KEY variable in this config file
MODEL_NAME = "groq/compound-mini"
