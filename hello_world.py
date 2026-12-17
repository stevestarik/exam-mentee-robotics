import os
import time

VERSION = os.getenv("APP_VERSION", "0.0.0")


def get_message() -> str:
    return f"Hello World! Running version: {VERSION}"


if __name__ == "__main__":
    print(get_message(), flush=True)
    while True:
        time.sleep(60)
