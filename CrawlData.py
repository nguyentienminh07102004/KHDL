import requests
from bs4 import BeautifulSoup
import pandas as pd


def scrape_topcv_jobs(url: str, max_pages=5):
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }
    all_jobs = []
    for page in range(1, max_pages + 1):
        params = {'page': page} if page > 1 else {}
        response = requests.get(url, params=params, headers=headers)
        soup = BeautifulSoup(response.text, 'html.parser')
        job_elements = soup.find_all('div', {'data-cy': 'job-item'})
        for elem in job_elements:
            title_elem = elem.find('h3', {'data-cy': 'job-title'})
            company_elem = elem.find('span', {'data-cy': 'company-name'})
            location_elem = elem.find('span', {'data-cy': 'job-location'})
            salary_elem = elem.find('span', {'data-cy': 'job-salary'})
            link_elem = elem.find('a', href=True)
            title = title_elem.text.strip() if title_elem else 'N/A'
            company = company_elem.text.strip() if company_elem else 'N/A'
            location = location_elem.text.strip() if location_elem else 'N/A'
            salary = salary_elem.text.strip() if salary_elem else 'Thương lượng'
            link = 'https://www.topcv.vn' + link_elem['href'] if link_elem else 'N/A'
            all_jobs.append({
                'job_title': title, 'company': company, 'location': location,
                'salary': salary, 'link': link
            })
    return pd.DataFrame(all_jobs)
