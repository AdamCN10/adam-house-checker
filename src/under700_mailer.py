import pandas as pd
from email_sender import send_email
from idealista_csv import idealista_to_csv
from idealista_scrapper import idealista_scrapper

low_price_url = 'https://www.idealista.com/alquiler-viviendas/barcelona-barcelona/?ordenado-por=precios-asc'

raw_data = idealista_scrapper(low_price_url)
df = idealista_to_csv(raw_data, 'low_price')

under700 = []
for i in range(len(df)):
    if df['price (€)'][i] < 700 and not df['temporary'][i]:
        under700.append(f'{df['title'][i]} por {df['price (€)'][i]}€: {df['url'][i]}')

send_email(under700)