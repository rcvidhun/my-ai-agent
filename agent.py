import urllib.request
import urllib.parse
import xml.etree.ElementTree as ET
from datetime import date

print("Searching for cybersecurity internships...")

queries = [
    "cybersecurity internship India apply",
    "ethical hacking internship India students",
    "information security internship India"
]

internships = []
seen_links = set()

for query in queries:
    url = "https://news.google.com/rss/search?" + urllib.parse.urlencode({
        "q": query,
        "hl": "en-IN",
        "gl": "IN",
        "ceid": "IN:en"
    })

    try:
        request = urllib.request.Request(
            url,
            headers={"User-Agent": "Mozilla/5.0"}
        )

        with urllib.request.urlopen(request, timeout=20) as response:
            root = ET.fromstring(response.read())

        for item in root.findall(".//item"):
            title = item.findtext("title", "")
            link = item.findtext("link", "")
            published = item.findtext("pubDate", "")

            if link and link not in seen_links:
                seen_links.add(link)

                internships.append({
                    "title": title,
                    "link": link,
                    "date": published
                })

    except Exception as error:
        print("Search error:", error)

report = [
    "# Cybersecurity Internship Search",
    f"Search date: {date.today()}",
    "",
    "These are candidate listings. Verify each opportunity "
    "on the original employer's website.",
    ""
]

for number, job in enumerate(internships[:3], 1):
    report.extend([
        f"## {number}. {job['title']}",
        f"Published: {job['date']}",
        f"Link: {job['link']}",
        "Application fee: Not verified — check the official website.",
        ""
    ])

if not internships:
    report.append("No listings were found. Try running the agent again.")

with open("internships_report.md", "w", encoding="utf-8") as file:
    file.write("\n".join(report))

print("\n".join(report))
print("\nInternship report saved successfully!")
