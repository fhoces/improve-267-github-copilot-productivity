"""Download the experiment file from the first author's page and check that it is the same file."""
import urllib.request

from common import DATA, SHA256, URL, sha256

if not DATA.exists():
    DATA.parent.mkdir(parents=True, exist_ok=True)
    req = urllib.request.Request(URL, headers={"User-Agent": "python-urllib (replication script)"})
    with urllib.request.urlopen(req, timeout=60) as r:
        DATA.write_bytes(r.read())
found = sha256(DATA)
if found != SHA256:
    raise SystemExit(f"STOP: the posted file changed.\nexpected {SHA256}\nfound    {found}")
print("posted file present, sha256 as recorded")
