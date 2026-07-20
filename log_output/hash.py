import hashlib
import secrets
from time import sleep

def main():
    while True:
        random_value = secrets.token_bytes(32)
        digest = hashlib.sha256(random_value)
        print(digest.hexdigest(), flush=True)
        sleep(5)

if __name__ == "__main__":
    main()
