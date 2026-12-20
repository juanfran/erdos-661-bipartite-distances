"""Locate P references in the exact version used, without executing any TeX.

Run 'python references.py' to fetch the v1 source in memory, or give the
path of the downloaded zip file. The report is for navigation only.
"""
import hashlib
import io
from pathlib import Path
import re
import sys
import urllib.request
import zipfile

URL = "https://hexagonmath.org/src/2612.03581v1"
SHA = "557815d9fb29e1e166915f07b8137b0540b2f727be89ce48a9b30e493b331f75"


def read_source():
    if len(sys.argv) > 1:
        data = Path(sys.argv[1]).read_bytes()
    else:
        request = urllib.request.Request(URL, headers={"User-Agent": "BipartiteDistances/1.0 (reference check for 2612.03581)"})
        with urllib.request.urlopen(request, timeout=60) as f:
            data = f.read()
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        source = archive.read("89-proof.tex")
    if hashlib.sha256(source).hexdigest() != SHA:
        raise ValueError("The cited TeX source has changed. Check the version.")
    return source.decode().splitlines()


def index(lines):
    section = sub = eq = 0
    table = {}
    for number, line in enumerate(lines, 1):
        if line.startswith(r"\section{"):
            section += 1
            sub = eq = 0
        if line.startswith(r"\subsection{"):
            sub += 1
            table["psec", f"{section}.{sub}"] = number, line.partition(r"\label{")[2].rstrip("}")
        if r"\begin{equation}" in line:
            eq += 1
            table["peq", f"{section}.{eq}"] = number, line.partition(r"\label{")[2].rstrip("}")
    if section != 32 or sum(k[0] == "peq" for k in table) != 203:
        raise ValueError("Unexpected numbering scheme")
    return table


def main():
    lines = read_source()
    table = index(lines)
    tex = Path(__file__).with_name("bipartite.tex").read_text(encoding="utf-8-sig")
    refs = set(re.findall(r"\\(psec|peq)\{([0-9.]+)\}", tex))
    print("Price v1 (89-proof.tex) SHA256", SHA)
    for kind, ref in sorted(refs, key=lambda x: table[x][0]):
        line, label = table[kind, ref]
        print(f"{kind:5s} {ref:6s} L{line:<5} {label}")
    print(len(refs), "distinct numbered P references located")
    print("Occurrences of D(P) after the introduction, by section")
    section = 0
    for i, line in enumerate(lines, 1):
        if line.startswith(r"\section{"):
            section += 1
        if section > 1 and "D(P)" in line:
            print(f"section {section:2d} L{i}")


if __name__ == "__main__":
    main()
