import sys
import requests

# Read the websites, skipping empty lines
with open("sites.txt") as file:
    sites = [line.strip() for line in file if line.strip()]

any_down = False
print(f"{'Site':<45}{'Status':<8}{'Code':<6}Time (ms)")

# Check the sites one by one
for site in sites:
    code = "none"
    time_ms = "none"
    status = "DOWN"

    try:
        response = requests.get(site, timeout=10, headers={"User-Agent": "website-checker/1.0"})
        code = response.status_code
        time_ms = round(response.elapsed.total_seconds() * 1000)
        if code < 400:
            status = "UP"
    except requests.exceptions.RequestException as error:
        print(f"  Reason: {type(error).__name__}")

    if status == "DOWN":
        any_down = True

    print(f"{site:<45}{status:<8}{code:<6}{time_ms}")

# 1 means something is down, 0 means all are up
sys.exit(1 if any_down else 0)