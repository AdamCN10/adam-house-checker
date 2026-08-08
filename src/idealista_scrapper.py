import re
import time
import random
import pandas as pd
from bs4 import BeautifulSoup
from tenacity import retry, stop_after_attempt, wait_random_exponential
from curl_cffi import requests as crequests

base_url = "https://www.idealista.com"

def idealista_scrapper(url, num_pages=1):
    
    
    session = crequests.Session()
    session.headers.update({
        "accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8",
        "accept-language": "es-ES,es;q=0.9,en;q=0.8",
        "cache-control": "max-age=0",
        "upgrade-insecure-requests": "1",
    })

    soup_list = []

    for i in range(1, num_pages + 1):
        response = session.get(
            f"{url}pagina-{i}.htm" if i > 1 else url,
            impersonate="chrome124",
            timeout=30,
        )

        if response.status_code in (403, 429):
            raise Exception(f"Bloqueo {response.status_code} en {url}")

        response.raise_for_status()
        page = response.text


        soup = BeautifulSoup(page, "lxml")

        soup_list.append(soup)
    
    return soup_list