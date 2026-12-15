import os
import requests
from dotenv import load_dotenv

load_dotenv()

def fetch_jobs(query="AI engineer", country='in', pages=1):
    jobs = []
    for page in range(1, pages + 1):
        url = f"https://api.adzuna.com/v1/api/jobs/{country}/search/{page}"
        params = {
            'app_id': os.getenv('ADZUNA_APP_ID'),
            'app_key': os.getenv('ADZUNA_APP_KEY'),
            'what': query,
            'results_per_page': 20,
        }
        response = requests.get(url, params=params)
        data = response.json()
        jobs += data.get('results', [])
    return jobs

if __name__ == "__main__":
    for job in fetch_jobs():
        print(job['title'], "|" , job['company']['display_name'])
        