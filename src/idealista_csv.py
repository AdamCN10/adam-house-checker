import re
import time
import random
import pandas as pd
from bs4 import BeautifulSoup
from tenacity import retry, stop_after_attempt, wait_random_exponential
from curl_cffi import requests as crequests

base_url = "https://www.idealista.com"

def idealista_to_csv(soup_list, dataset_name):
    
    data = []

    for soup in soup_list:

        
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
            elevator = bool(info) and 'con ascensor' in info[0]
            desc = art.select_one(".item-description p").get_text(strip=True) if art.select_one(".item-description p") else None
            cont = art.find('div', class_='listing-tags-container')
            tags = cont.find_all("span", class_="listing-tags") if cont else []
            temp_terms = ['temporal', 'vacacional', 'estancia corta', 'corto plazo', 'temporada', 'vacaciones']
            tags_text = " ".join(tag.get_text(strip=True).lower() for tag in tags)
            desc_lower = desc.lower() if desc and isinstance(desc, str) else ""
            temporary = any(term in desc_lower for term in temp_terms) or any(term in tags_text for term in temp_terms)
            location_info = title.get_text(strip=True).split(', ')
            if len(location_info) >= 2:
                barrio = location_info[-2]
                ciudad = location_info[-1]
            else:
                barrio =None
                ciudad = None
            row = {
                "title": title.get_text(strip=True) if title else None,
                "price (€)": int(price.replace(".", "").strip()) if price else None,
                "rooms": int(rooms[0]) if rooms else None,
                "surface (m²)": int(surface[:-2].replace(".", "").strip()) if surface else None,
                "elevator": elevator,
                #"info": info[0] if info else None,
                "temporary": temporary,
                "barrio": barrio,
                "ciudad": ciudad,
                "description": desc if desc else None,
                "url": base_url + title["href"] if title and title.has_attr("href") else None
            }
            data.append(row)


    df = pd.DataFrame(data)

    #df.to_csv(f"../data/{dataset_name}.csv", index=False, encoding="utf-8-sig")
    return df