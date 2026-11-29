
import json
import requests
import logging

API_URL = "https://jsonplaceholder.typicode.com/posts/abc"

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s :-  (%(levelname)s): %(message)s"
)

fallback_data = [
    {
        "doc_id": 1,
        "title": "Fallback Doc1",
        "content": "Sample content for fallback.",
        "word_count": 4
    },
    {
        "doc_id": 2,
        "title": "Fallback Doc2",
        "content": "Sample fallback content.",
        "word_count": 3
    }
]


def get_data():

    logging.info("Starting API request")

    try:
        response = requests.get(API_URL, timeout=10)
        response.raise_for_status()

        data = response.json()[0:5]

        structured_data = []
        for post in data:
            structured_post = {
                "doc_id": post["id"],
                "title": post["title"].strip(),
                "content": post["body"].replace("\n", " ").strip(),
                "word_count": len(post["body"].split())
            }

            structured_data.append(structured_post)

        logging.info("Request successful.")
        return structured_data

    except requests.exceptions.Timeout as e:
        logging.error(f"Request timed out: {e}")

    except requests.exceptions.ConnectionError as e:
        logging.error(f"Connection failed: {e}")

    except requests.exceptions.HTTPError as e:
        logging.error(f"HTTP error: {e}")

    except requests.exceptions.RequestException as e:
        logging.error(f"Request failed: {e}")

    except (ValueError, KeyError, TypeError) as e:
        logging.error(f"Error processing API response: {e}")


    logging.warning("Using fallback documents.")

    return fallback_data


structured_data = get_data()
print(json.dumps(structured_data, indent=4))
