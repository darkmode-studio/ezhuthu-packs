import json
from pathlib import Path

catalog = json.loads(Path("index.json").read_text())
assert catalog["schema"] == 1 and catalog["packs"]
seen = set()
for item in catalog["packs"]:
    path = Path(item["file"]).resolve()
    assert path.is_relative_to(Path("packs").resolve()), path
    pack = json.loads(path.read_text())
    assert pack["id"] == item["id"] and pack["version"] == item["version"], path
    assert pack["id"] not in seen, path
    seen.add(pack["id"])
json.loads(Path("fonts.json").read_text())
