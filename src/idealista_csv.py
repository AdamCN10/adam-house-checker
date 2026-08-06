import re
import time
import random
import pandas as pd
from bs4 import BeautifulSoup
from tenacity import retry, stop_after_attempt, wait_random_exponential
from curl_cffi import requests as crequests

base_url = "https://www.idealista.com"

def idealista_to_csv(url, dataset_name, num_pages=1):
    
    
    session = crequests.Session()
    session.headers.update({
        "accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8",
        "accept-language": "es-ES,es;q=0.9,en;q=0.8",
        "cache-control": "max-age=0",
        "upgrade-insecure-requests": "1",
    })

    data = []

    for i in range(1, num_pages + 1):
        response = session.get(
            f"{url}pagina-{i}.htm",
            impersonate="chrome124",
            timeout=30,
        )

        if response.status_code in (403, 429):
            raise Exception(f"Bloqueo {response.status_code} en {url}")

        response.raise_for_status()
        page = response.text


        soup = BeautifulSoup(page, "lxml")

        
        for art in soup.select("article.item"):
            title = art.select_one("a.item-link")
            price = art.select_one("span.item-price").get_text(strip=True)[0:-5]
            info = []
            i = art.find_all("span", class_="item-detail")
            for item in i:
                info.append(item.get_text(strip=True))
            if info[0][0] == 'G':
                info.append(info.pop(0))
            rooms = info.pop(0) if 'hab' in info[0] else None
            if rooms is None and 'Estudio' in title.get_text(strip=True):
                rooms = '1'
            surface = info.pop(0) if 'm²' in info[0] else None
            #floor = info[0][0] if 'planta' in info[0] else None
            elevator = True if 'con ascensor' in info[0] else False
            desc = art.select_one(".item-description p").get_text(strip=True) if art.select_one(".item-description p") else None
            cont = art.find('div', class_='listing-tags-container')
            tags = cont.find_all("span", class_="listing-tags") if cont else []
            temp_terms = ['temporal', 'vacacional', 'estancia corta', 'corto plazo', 'temporada', 'vacaciones']
            tags_text = " ".join(tag.get_text(strip=True).lower() for tag in tags)
            desc_lower = desc.lower()
            temporary = any(term in desc_lower for term in temp_terms) or any(term in tags_text for term in temp_terms)
            row = {
                "title": title.get_text(strip=True) if title else None,
                "price (€)": int(price.replace(".", "").strip()) if price else None,
                "rooms": int(rooms[0]) if rooms else None,
                "surface (m²)": int(surface[:-2].replace(".", "").strip()) if surface else None,
                #"floor": int(floor) if floor else None,
                "elevator": elevator,
                #"info": info[0] if info else None,
                "temporary": temporary,
                "description": desc if desc else None,
                "url": base_url + title["href"] if title and title.has_attr("href") else None
            }
            data.append(row)


    df = pd.DataFrame(data)

    df.to_csv(f"../data/{dataset_name}.csv", index=False, encoding="utf-8-sig")