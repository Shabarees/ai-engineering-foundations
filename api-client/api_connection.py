import requests
from pydantic import HttpUrl, ValidationError, validate_call


@validate_call
def connection(url: HttpUrl) -> bool:
    try:
        response = requests.get(str(url), timeout=10)
        print("Status code:", response.status_code)
        response.raise_for_status()
        return True

    except requests.exceptions.RequestException as error:
        print("Request failed:", error)
        return False


if __name__ == "__main__":
    print(connection("https://jsonplaceholder.typicode.com/users"))

    try:
        connection("not a url")
    except ValidationError as error:
        print(error)
