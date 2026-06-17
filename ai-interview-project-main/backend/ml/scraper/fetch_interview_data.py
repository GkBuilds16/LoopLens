from asyncio.log import logger

import requests
from bs4 import BeautifulSoup


def scrape_interview_text(url):

    headers = {

        "User-Agent": (
            "Mozilla/5.0 "
            "(Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 "
            "(KHTML, like Gecko) "
            "Chrome/124.0.0.0 Safari/537.36"
        )
    }

    response = requests.get(

        url,

        headers=headers,

        timeout=20
    )

    # -------------------------------------
    # CHECK STATUS
    # -------------------------------------

    logger.info(
        f"STATUS CODE: "
        f"{response.status_code}"
    )

    # -------------------------------------
    # PARSE HTML
    # -------------------------------------

    soup = BeautifulSoup(

        response.text,

        "html.parser"
    )

    # -------------------------------------
    # GET ALL TEXT
    # -------------------------------------

    full_text = soup.get_text(
        separator=" ",
        strip=True
    )

    # -------------------------------------
    # CLEAN
    # -------------------------------------

    full_text = full_text.replace(
        "\n",
        " "
    )

    full_text = " ".join(
        full_text.split()
    )

    return full_text