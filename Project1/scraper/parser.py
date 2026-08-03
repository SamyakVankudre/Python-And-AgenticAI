from bs4 import BeautifulSoup

def parse_html(html: str)-> BeautifulSoup:
    soup = BeautifulSoup(html, "html.parser")
    return soup