import requests

ALLOWED_URL =  {
    "python-docs": "https://docs.python.org/3/",
    "owasp" : "https://owasp.org/",
}

choice = input("Choose python-docs or OWASP: ").strip().lower()
url = ALLOWED_URL.get(choice)

if url is None:
    print("This one is not allowed")
else:
    try:
        response = requests.get(url, timeout=5, allow_redirects=False)

        if response.status_code == 200:
            print(response.text)
        else:
            print(f"The site returned status {response.status_code}.")
    except requests.RequestException:
        print("Could not fetch the selected page.")