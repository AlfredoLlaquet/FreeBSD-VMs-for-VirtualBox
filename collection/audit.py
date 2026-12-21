"""Read the public download just as a reader would and check the extracted disk."""
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from urllib.parse import quote


def download(url, path):
    print(f"Downloading {path.name} from the public release.", flush=True)
    subprocess.run(["curl", "--fail", "--silent", "--show-error", "--location", "--retry", "5",
                    "--retry-all-errors", "--proto", "=https", "--proto-redir", "=https",
                    "--output", str(path), url], check=True)


def main(repository, tag, proof):
    if proof.is_dir():
        record = json.loads((proof / "disk.json").read_text())
    else:
        info = proof.read_text()
        record = {"filename": re.search(r"^Disk filename: (.+)$", info, re.M)[1],
                  "sha256": re.search(r"^SHA-256 of the disk before its first start: ([0-9a-f]{64})$", info, re.M)[1]}
    disk = record["filename"]
    if not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_.-]*\.vdi", disk):
        raise ValueError(f"Unexpected virtual disk name in the test record: {disk}")
    stem = Path(disk).stem
    url = f"https://github.com/{repository}/releases/download/{quote(tag, safe='')}"
    with tempfile.TemporaryDirectory(dir=os.environ.get("RUNNER_TEMP")) as directory:
        folder = Path(directory)
        sums = folder / "SHA256SUMS-downloads.txt"
        download(f"{url}/{sums.name}", sums)
        if proof.is_file() and (proof.parent / sums.name).exists() and sums.read_bytes() != (proof.parent / sums.name).read_bytes():
            raise RuntimeError(f"The public list of ZIP checksums differs from the one prepared for {disk}.")
        sizes = {}
        for line in sums.read_text().splitlines():
            checksum, name = line.split("  ", 1)
            if (not re.fullmatch(re.escape(stem) + r"\.(zip|z[0-9]{2})", name)
                    or not re.fullmatch(r"[a-f0-9]{64}", checksum) or name in sizes):
                raise ValueError(f"Unexpected checksum entry: {line}")
            path = folder / name
            download(f"{url}/{quote(name)}", path)
            with path.open("rb") as part:
                if hashlib.file_digest(part, "sha256").hexdigest() != checksum:
                    raise RuntimeError(f"The public download has changed: {name}")
            sizes[name] = path.stat().st_size
        archive = folder / (stem + ".zip")
        if sorted(sizes) != [f"{stem}.z{i:02d}" for i in range(1, len(sizes))] + [archive.name]:
            raise RuntimeError(f"The checksum list must include {archive.name} and every numbered part in sequence.")
        listing = subprocess.check_output(["7z", "l", "-slt", archive], text=True)
        members = re.findall(r"^Path = (.+)$", listing.split("----------\n", 1)[1], flags=re.M)
        expected = [disk, "START-HERE.txt", "IMAGE-INFO.txt", "SHA256SUMS", "LICENSE", "THIRD-PARTY-NOTICES.txt"]
        if sorted(members) != sorted(expected):
            raise RuntimeError(f"Unexpected archive contents: {members}")
        subprocess.run(["7z", "t", "-bd", archive], check=True)
        for name in ("START-HERE.txt", "IMAGE-INFO.txt"):
            download(f"{url}/{name}", folder / name)
            if proof.is_file() and name == "IMAGE-INFO.txt" and (folder / name).read_bytes() != proof.read_bytes():
                raise RuntimeError(f"The public disk information differs from the test record for {disk}.")
            if subprocess.check_output(["7z", "x", "-so", archive, name]) != (folder / name).read_bytes():
                raise RuntimeError(f"The archive and release copies of {name} differ.")
        with subprocess.Popen(["7z", "x", "-so", archive, disk], stdout=subprocess.PIPE) as extraction:
            actual = hashlib.file_digest(extraction.stdout, "sha256").hexdigest()
            if extraction.wait():
                raise RuntimeError(f"Could not extract {disk}.")
        if actual != record["sha256"]:
            raise RuntimeError("The publicly downloaded VDI differs from the original disk.")
        sums = subprocess.check_output(["7z", "x", "-so", archive, "SHA256SUMS"], text=True)
        if sums != f"{actual}  {disk}\n":
            raise RuntimeError("The checksum inside the ZIP does not identify this disk.")
        print(f"Checked the complete public download of {disk}. Original SHA-256: {actual}")
        print(json.dumps(sizes, sort_keys=True))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], Path(sys.argv[3]))
