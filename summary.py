import csv
from collections import defaultdict
from pathlib import Path

docs = defaultdict(list)
with Path(__file__).with_name("matches.csv").open(encoding="utf8") as file:
    for row in csv.DictReader(file):
        doc, index = row["sent_id"].rsplit("-", 1)
        docs[doc].append((int(index), int(row["mi"])))
pairs = {key: "".join(str(m) for _, m in sorted(val)) for key, val in docs.items() if len(val)>1}
print(sum(map(len, docs.values())), sum(m for v in docs.values() for _, m in v), len(docs), len(pairs))
print(pairs)
