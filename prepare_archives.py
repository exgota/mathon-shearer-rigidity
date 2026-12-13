"""Prepare local arXiv and Zenodo archives from the verified snapshot."""

from pathlib import Path
from subprocess import run
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


def write_archive(destination, files, prefix=""):
    with ZipFile(destination, "w") as archive:
        for name in files:
            # Fixed member metadata makes the output independent of checkout times.
            member = ZipInfo(prefix + name)
            member.external_attr = 0o100644 << 16
            archive.writestr(member, Path(name).read_bytes(), compress_type=ZIP_DEFLATED)
    print(destination)


def main():
    run(["/bin/sh", "verify.sh", "--checksums"], check=True)
    metadata = Path("CITATION.cff").read_text(encoding="utf-8").splitlines()
    version = next(line.split('"')[1] for line in metadata if line.startswith("version:"))
    basename = f"mathon-shearer-rigidity-{version}"
    output = Path("dist")
    output.mkdir(exist_ok=True)
    manifest = Path("SHA256SUMS").read_text(encoding="utf-8").splitlines()
    package = [line.split("  ", 1)[1] for line in manifest] + ["SHA256SUMS"]
    write_archive(output / f"{basename}-arxiv.zip", ["paper.tex", "paper.bbl", "references.bib"])
    write_archive(output / f"{basename}-zenodo.zip", package, prefix=f"{basename}/")


if __name__ == "__main__":
    main()
