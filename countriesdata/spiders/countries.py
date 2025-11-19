from pathlib import Path
from pymongo import MongoClient
import scrapy
from dotenv import load_dotenv
import os

load_dotenv()

client = MongoClient(os.getenv("MONGO_URI"))
db = client[os.getenv("MONGO_DB")]

def insert_into_mongo(page, country, capital, population, area):
    collection = db[page]
    doc= {
        "country_name": country,
        "capital": capital,
        "population": population,
        "area": area
    }
    inserted = collection.insert_one(doc)
    
    return inserted.inserted_id

class CountrySpider(scrapy.Spider):
    name = "countries"

    async def start(self):
        urls = [
            "https://www.scrapethissite.com/pages/simple/"
        ]
        for url in urls:
            yield scrapy.Request(url=url, callback=self.parse)

    def parse(self, response):
        page = response.url.split("/")[-4]
        filename = f"website-{page}.html"
        Path(filename).write_bytes(response.body)
        self.log(f"Saved file {filename}")

        # Select each country block individually
        cards = response.css(".country")

        for card in cards:
            # COUNTRY NAME
            country = card.css(".country-name::text").getall()
            country = "".join([c.strip() for c in country if c.strip()])

            # CAPITAL
            capital = card.css(".country-capital::text").get()
            if capital:
                capital = capital.strip()

            # POPULATION
            population = card.css(".country-population::text").get()
            if population:
                population = population.strip()

            # AREA
            area = card.css(".country-area::text").get()
            if area:
                area = area.strip()

            insert_into_mongo(
                page,
                country,
                capital,
                population,
                area
            )