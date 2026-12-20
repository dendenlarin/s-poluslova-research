"""python3 count.py PATH_TO_UD > matches.csv"""
import csv
import sys
from pathlib import Path

writer = csv.writer(sys.stdout, lineterminator="\n")
writer.writerow(["split", "sent_id", "imperatives", "mi"])
for path in sorted(Path(sys.argv[1]).glob("orv_birchbark-ud-*.conllu")):
    for block in path.read_text(encoding="utf8").split("\n\n"):
        lines = block.splitlines()
        words = [line.split("\t") for line in lines if line.split("\t")[0].isdigit()]
        hits = sum(w[2] == "прислати" and "Mood=Imp" in w[5].split("|") for w in words)
        if hits:
            sid = next(line[12:] for line in lines if line.startswith("# sent_id = "))
            writer.writerow([path.stem.split("-")[-1], sid, hits, int(any(w[1] == "ми" for w in words))])
