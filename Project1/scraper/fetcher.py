import requests

def fetch_html(url: str) -> str:
    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.text 
    except requests.RequestException as e:
        print(f"Unable to connect: {e}")
        return ""
    