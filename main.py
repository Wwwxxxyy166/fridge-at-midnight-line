import os

# Not hunger — a wellness check, performed by fridge light.
# The pickles have seen things and are keeping everyone's secrets.
ENTRY = """I'm not hungry; I just open the fridge at midnight so its light can confirm my life choices are still in there, behind the pickles."""
LIMIT = 280

assert 1 <= len(ENTRY) <= LIMIT
assert "\n" not in ENTRY

out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
with open(out, "w", encoding="utf-8") as f:
    f.write(ENTRY)
