#reference https://spark.apache.org/docs/latest/api/python/getting_started/quickstart_ps.html

import pandas as pd
import numpy as np
import pyspark.pandas as ps
from pyspark.sql import SparkSession

import requests
response = requests.get('https://openlibrary.org/people/mekBot/books/want-to-read.json')

# Check if the request was successful
if response.status_code == 200:
    # Parse the JSON data from the response
    want_to_read_data = response.json()
    df = pd.DataFrame(want_to_read_data)
    print(df.head())
else:
    print(f"API request failed with status code: {response.status_code}")
    want_to_read_data = None
    #save file in databricks
