import requests
from bs4 import BeautifulSoup

def scrape_website(url, element_type):
    headers = {'User-Agent': 'Mozilla/5.0'}
    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
    except Exception as e:
        return {"error": str(e)}

    soup = BeautifulSoup(response.text, 'html.parser')

    if element_type == 'img':
        data = [tag.get('src') for tag in soup.find_all('img') if tag.get('src')]
    elif element_type == 'a':
        data = [tag.get('href') for tag in soup.find_all('a') if tag.get('href')]
    elif element_type == 'meta':
        data = [f"{tag.get('name')}: {tag.get('content')}" for tag in soup.find_all('meta') if tag.get('name') and tag.get('content')]
    else:
        data = [tag.get_text(strip=True) for tag in soup.find_all(element_type)]

    return {"data": data}
