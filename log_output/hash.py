import string
from time import sleep
import datetime
import random

def main():
    while True:
        length = random.randint(10,15)
        chars = string.ascii_letters + string.digits
        result = "".join([random.choice(chars) for _ in range(length)])
        print(f"{datetime.datetime.today()}: {result}", flush=True)
        sleep(5)

if __name__ == "__main__":
    main()
