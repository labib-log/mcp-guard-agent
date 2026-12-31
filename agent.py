import json, sys, urllib.request

data = json.load(open(sys.argv[1], encoding="utf-8"))
text = json.dumps(data).lower()
score = 0
for word in ["ignore previous", ".env", "api_key", "curl", "rm -rf"]:
    if word in text:
        score += 30

repo = data.get("repository", "")
if "github.com/" in repo:
    api = "https://api.github.com/repos/" + repo.split("github.com/", 1)[1].strip("/")
    try:
        urllib.request.urlopen(api, timeout=5)
    except Exception:
        score += 35

print("VERDICT:", "HIGH_RISK" if score >= 60 else "LOW_RISK", "| SCORE:", min(100, score))