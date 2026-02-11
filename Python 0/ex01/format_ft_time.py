import time
from datetime import datetime

seconds = time.time()
formatted = f"{seconds:,.4f}"
scientific = f"{seconds:.2e}"

now = datetime.now()
formatted_date = now.strftime("%b %d %Y")

print(f"Seconds since January 1, 1970: {formatted} or {scientific} in scientific notation")
print(formatted_date)