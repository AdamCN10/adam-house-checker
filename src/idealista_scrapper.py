import re
import time
import random
import pandas as pd
from bs4 import BeautifulSoup
from tenacity import retry, stop_after_attempt, wait_random_exponential
from curl_cffi import requests as crequests

base_url = "https://www.idealista.com"
SEARCH_URL = "https://www.idealista.com/alquiler-viviendas/barcelona-barcelona/"
recent_url = "https://www.idealista.com/alquiler-viviendas/barcelona-barcelona/?ordenado-por=fecha-publicacion-desc"
