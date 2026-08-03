def extract_heading(soup):
    """
    Extract the first <h1> heading from the webpage.
    """

    heading = soup.find("h1")

    return heading.text


def extract_paragraph(soup):
    """
    Extract the first <p> paragraph from the webpage.
    """

    paragraph = soup.find("p")

    return paragraph.text