import json 
from pathlib import Path 

cookies_text = Path("x.com_cookies.txt").read_text().strip().splitlines()


cookies = []
for line in cookies_text:
    if not line  or line.startswith('#'):
        continue
    parts = line.split("\t")
    if len(parts)>= 7:
        domain, flag, path,secure, expiry,name,value = parts[-7:]
        cookies.append({
            "name": name,
            "value": value,
            "domain": domain,
            "path": path,
            "expires": int(expiry) if expiry.isdigit() else -1,
            "httpOnly": False,
            "secure": secure.upper() == "TRUE",
            "sameSite": "Lax"
        })



state = {"cookies": cookies, "origins": []}
Path("twitter_state.json").write_text(json.dumps(state, indent=2))
print("Created twitter_state.json for Playwright")