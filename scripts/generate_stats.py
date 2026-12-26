import json, os, urllib.request

query = """
query {
  user(login: "louisdumon") {
    contributionsCollection {
      contributionCalendar { totalContributions }
    }
  }
}
"""
req = urllib.request.Request(
    "https://api.github.com/graphql",
    data=json.dumps({"query": query}).encode(),
    headers={"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}"},
)
data = json.load(urllib.request.urlopen(req))
total = data["data"]["user"]["contributionsCollection"]["contributionCalendar"]["totalContributions"]

svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="400" height="100">
  <text x="0" y="50" font-size="40" font-family="monospace" fill="#888">
    {total}
    <animate attributeName="opacity" from="0" to="1" dur="1s" fill="freeze"/>
  </text>
  <text x="0" y="80" font-size="14" font-family="monospace" fill="#888">contributions sur 12 mois

    <animate attributeName="opacity" from="0" to="1" dur="1s" fill="freeze"/>
  </text>
</svg>"""

with open("stats.svg", "w") as f:
    f.write(svg)