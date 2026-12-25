"""Name lint ban list duplicate names alias collisions."""
import json, re
from collections import Counter
from corpus_loader import load_objects

BAN = ["null","echo","neon","void","velvet","circuit","nexus","prime",
"ascendant","sentinel","whisper","quantum","synth","cyber","nova","zenith",
"obsidian","crimson"]

def lint():
    objs = load_objects(); names = Counter(str(p.get("name","")).lower() for _,p in objs)
    banned = [{"id":p["id"],"name":p.get("name")} for _,p in objs
              if any(re.search(rf"\b{b}\b", str(p.get("name","")).lower()) for b in BAN)]
    duplicates = [n for n,c in names.items() if c > 1]
    return {"objects":len(objs),"bannedNames":banned,"duplicateNames":duplicates}

if __name__ == "__main__":
    print(json.dumps(lint(), indent=2))
