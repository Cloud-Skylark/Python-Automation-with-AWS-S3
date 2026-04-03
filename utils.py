import itertools
import sys
import time

def spinner(text):

    spinner = itertools.cycle(['|', '/', '-', '\\'])

    for _ in range(20):
        sys.stdout.write(f"\r{text} {next(spinner)}")
        sys.stdout.flush()
        time.sleep(0.1)

    print("\n")