from scraper.fetcher import fetch_html
from scraper.parser import parse_html
from scraper.extractor import extract_heading, extract_paragraph

url = "https://example.com"

html = fetch_html(url)

soup = parse_html(html)

heading = extract_heading(soup)
paragraph = extract_paragraph(soup)

print("Heading:")
print(heading)

print()

print("Paragraph:")
print(paragraph)