import requests
from bs4 import BeautifulSoup
import time


def analyze_website(url):
    try:
        # Add https:// if the user doesn't include it
        if not url.startswith(("http://", "https://")):
            url = "https://" + url

        start_time = time.time()

        response = requests.get(url, timeout=10)

        response.raise_for_status()

        # Check if it's an HTML page
        content_type = response.headers.get("Content-Type", "")
        if "text/html" not in content_type:
            return {"error": "The URL does not point to an HTML webpage."}

        response_time = round(time.time() - start_time, 2)

        soup = BeautifulSoup(response.text, "html.parser")

        title = soup.title.string.strip() if soup.title else "No Title"

        meta = soup.find("meta", attrs={"name": "description"})
        meta_description = (
            meta["content"] if meta and meta.get("content")
            else "No Meta Description"
        )

        h1_count = len(soup.find_all("h1"))

        images = soup.find_all("img")
        missing_alt = sum(1 for img in images if not img.get("alt"))

        word_count = len(soup.get_text().split())

        return {
            "status": response.status_code,
            "response_time": response_time,
            "title": title,
            "meta_description": meta_description,
            "h1_count": h1_count,
            "missing_alt": missing_alt,
            "word_count": word_count
        }

    except requests.exceptions.Timeout:
        return {"error": "The request timed out."}

    except requests.exceptions.ConnectionError:
        return {"error": "Could not connect to the website."}

    except requests.exceptions.HTTPError:
        return {"error": "The website returned an HTTP error."}

    except Exception as e:
        return {"error": str(e)}
