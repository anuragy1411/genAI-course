print("Starting test")

import time
start = time.time()

from openai import OpenAI

print("OpenAI imported in", round(time.time() - start, 2), "seconds")