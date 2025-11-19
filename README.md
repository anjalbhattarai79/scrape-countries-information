# Countries Data Scraper 🕸️

Minimal scraper for country data.

- Script location: `countriesdata/spiders/countries.py` 📁  
- Scraped website: https://www.scrapethissite.com/pages/simple/ 🌐

Quick run:
```bash
scrapy crawl countries
```

Example retrieved info in MONGO-db (sample records) 🧾:
```json
[
  {
    "_id": "691dde9408c0fb4e2f2ebfd1",
    "country_name": "Fiji",
    "capital": "Suva",
    "population": "875983",
    "area": "18270.0"
  },
  {
    "_id": "691dde9408c0fb4e2f2ebfd2",
    "country_name": "Falkland Islands",
    "capital": "Stanley",
    "population": "2638",
    "area": "12173.0"
  },
  {
    "_id": "691dde9408c0fb4e2f2ebfd3",
    "country_name": "Micronesia",
    "capital": "Palikir",
    "population": "107708",
    "area": "702.0"
  }
]
```

Purpose: extract all available country info for demos/tests — tiny, focused, and repeatable and store them in ``MongoDB``. ✅
