"""Check the PhytoFlow R3 files and Table 2 using only the Python standard library."""
import csv
import gzip
import hashlib
import io
import math
from pathlib import Path
import subprocess
import sys
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parent
FILES = ("Additional_file_2.zip", "Additional_file_3.zip", "Additional_file_4.csv")
PAIRS = (
    ("B. napus", "S/H", "4cf09a", "4bd7d6"),
    ("B. napus", "D/E", "4cf09a", "0ab05e"),
    ("B. rapa", "S/H", "7c7a66", "c7b73b"),
    ("B. rapa", "D/E", "7c7a66", "ed41a2"),
    ("A. thaliana", "D/E", "e75a3e", "3441a0"),
)


def check_files():
    manifest = (ROOT / "SHA256SUMS.txt").read_text(encoding="utf8").splitlines()
    if len(manifest) != len(FILES):
        raise ValueError("Expected exactly three checksums")
    for name, line in zip(FILES, manifest):
        digest = hashlib.sha256((ROOT / name).read_bytes()).hexdigest()
        if line != f"{digest}  {name}":
            raise ValueError(f"Checksum or name mismatch for {name}")
        print(f"SHA256 {digest}  {name}", flush=True)


def selected(folder, key):
    # Read the effect tables directly. Do not consult review.py or expected.json.
    hits = set()
    seen = set()
    with gzip.open(folder / "effects" / f"{key}.tsv.gz", "rt", encoding="utf8") as fh:
        for row in csv.DictReader(fh, delimiter="\t"):
            gene = row["gene_id"]
            if not gene or gene in seen:
                raise ValueError(f"Missing or duplicate ID in {key}")
            seen.add(gene)
            if row["de_status"] != "ok":
                continue
            effect = float(row["log2FoldChange"])
            padj = float(row["padj"])
            if math.isfinite(effect) and math.isfinite(padj) and padj < 0.05 and abs(effect) >= 1:
                hits.add(gene)
    return seen, hits


def compare(folder):
    rows = {}
    with (ROOT / FILES[2]).open(encoding="utf-8-sig", newline="") as fh:
        for cell in csv.DictReader(fh):
            if cell["table"] == "2":
                fields = rows.setdefault(int(cell["row"]), {})
                if cell["field"] in fields:
                    raise ValueError("Duplicate Table 2 cell")
                fields[cell["field"]] = cell["value"]
    if len(rows) != len(PAIRS):
        raise ValueError("Wrong number of Table 2 rows")
    for i, (crop, methods, a, b) in enumerate(PAIRS, 1):
        ref = rows[i]
        ids_a, left = selected(folder, a)
        ids_b, right = selected(folder, b)
        if ids_a != ids_b:
            raise ValueError(f"Different ID sets in pair {i}")
        overlap, union = len(left & right), len(left | right)
        actual = (crop, methods, str(overlap), str(union), f"{overlap/union:.4f}")
        if actual != tuple(ref[field] for field in ("Species", "Pair", "Shared", "Union", "J")):
            raise ValueError(f"Table 2 row {i} differs from the effect tables")
        print(f"CSV row {i}: {crop} {methods}  shared={overlap}  union={union}  J={overlap/union:.4f}", flush=True)


def main():
    check_files()
    with tempfile.TemporaryDirectory(prefix="phytoflow-") as tmp:
        work = Path(tmp)
        for name, prefix in zip(FILES[:2], ("PhytoFlow", "ReviewData")):
            with zipfile.ZipFile(ROOT / name) as archive:
                for member in archive.namelist():
                    if not member.startswith(prefix + "/") or "\\" in member or ".." in member.split("/"):
                        raise ValueError("Unexpected archive path")
                archive.extractall(work)
        compare(work / "ReviewData")
        for folder, script in [("PhytoFlow", "verify_review.py"), ("ReviewData", "review.py")]:
            subprocess.run([sys.executable, "-I", "-S", script], cwd=work / folder, check=True)
    print("All three files and five CSV comparisons passed.")


if __name__ == "__main__":
    main()
