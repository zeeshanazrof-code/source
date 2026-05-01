import requests
url = input("Enter website URL (e.g. https://example.com): ")
response = requests.get(url)
filename = input("Enter filename to save as (without extension): ")
with open(filename + ".html", "w", encoding="utf-8") as f:
    f.write(response.text)
print(f"Saved successfully as {filename}.html")