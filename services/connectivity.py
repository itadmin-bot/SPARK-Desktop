import requests

from config import (
    APP_URL,
    CONNECTION_TIMEOUT
)


def check_internet():

    try:

        response = requests.get(
            "https://www.google.com/generate_204",
            timeout=CONNECTION_TIMEOUT
        )

        return response.status_code in (
            200,
            204
        )

    except (
        requests.RequestException,
        requests.Timeout
    ):

        return False


def check_webapp():

    try:

        response = requests.get(
            APP_URL,
            timeout=CONNECTION_TIMEOUT,
            allow_redirects=True
        )

        return (
            response.status_code >= 200
            and
            response.status_code < 500
        )

    except (
        requests.RequestException,
        requests.Timeout
    ):

        return False