"""Update download links only after GitHub confirms the approved public files."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "collection"


def api(repository, path):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "BSD-desktop-download-index"}
    if token := os.environ.get("GH_TOKEN"):
        headers["Authorization"] = "Bearer " + token
    req = Request(f"https://api.github.com/repos/{repository}/{path}", headers=headers)
    with urlopen(req, timeout=90) as response:
        return json.load(response)


def download_rows(lines, profiles):
    """Match the first column by name. Two Xfce disks can have identical hardware."""
    labels = {profile["label"]: key for key, profile in profiles.items()}
    if len(labels) != len(profiles):
        raise ValueError("Each edition must have its own download table label.")
    rows = {}
    for number, line in enumerate(lines):
        if not line.startswith("| "):
            continue
        fields = [cell.strip() for cell in line.strip("|").split("|")]
        if fields[0] == "Edition" or re.fullmatch(r":?-{3,}:?", fields[0]):
            continue
        if fields[0] not in labels:
            raise ValueError(f'The download table contains an unknown edition, {fields[0]}.')
        edition = labels[fields[0]]
        if edition in rows:
            raise ValueError(f'The download table lists {fields[0]} twice.')
        profile = profiles[edition]
        if len(fields) != 6 or fields[2:4] != [str(profile["memory"]), str(profile["processors"])]:
            raise ValueError(f'Check the memory and processor count for {fields[0]}.')
        rows[edition] = (number, fields)
    missing = profiles.keys() - rows.keys()
    if missing:
        raise ValueError("The download table is missing " +
                         ", ".join(sorted(profiles[k]["label"] for k in missing)) + ".")
    return rows


def verified_parts(repository, approved, disk):
    """Read the recorded immutable release directly. A newer trial cannot replace it."""
    tag = approved["tag"]
    release = api(repository, f"releases/tags/{tag}")
    if (release["tag_name"] != tag or release["draft"] or release["prerelease"]
            or not release.get("immutable")):
        raise ValueError(f"GitHub has not confirmed the immutable public release {tag}.")
    assets = {asset["name"]: asset for asset in release["assets"]}
    actual = {name: [a["size"], a["digest"]] for name, a in assets.items()}
    expected = {name: [size, "sha256:" + digest] for name, (size, digest) in approved["assets"].items()}
    if (actual != expected or len(assets) != len(release["assets"])
            or any(a["state"] != "uploaded" for a in assets.values())):
        raise ValueError(f"The files in {tag} differ from the approved downloads.")
    if any(name.lower().endswith(".vdi") for name in assets):
        raise ValueError(f"{tag} offers a standalone VDI.")
    for name in ("SHA256SUMS-downloads.txt", "START-HERE.txt", "IMAGE-INFO.txt",
                 "desktop.png", "verification.txt", "PACKAGES.txt"):
        if name not in assets:
            raise ValueError(f"{tag} is missing {name}.")
    with urlopen(assets["IMAGE-INFO.txt"]["browser_download_url"], timeout=90) as response:
        data = response.read()
    info = data.decode().splitlines()
    if (hashlib.sha256(data).hexdigest() != approved["assets"]["IMAGE-INFO.txt"][1]
            or f"Disk filename: {disk['name']}.vdi" not in info
            or f"SHA-256 of the disk before its first start: {disk['sha256']}" not in info):
        raise ValueError(f"The published disk information in {tag} does not match the test record.")
    stem = disk["name"]
    parts = sorted(n for n in assets if re.fullmatch(r".+\.(zip|z[0-9]{2})", n))
    if parts != [f"{stem}.z{k:02d}" for k in range(1, len(parts))] + [stem + ".zip"]:
        raise ValueError(f"The ZIP parts do not form a complete set for {stem} in {tag}.")
    return [assets[name] for name in parts]


def update(repository):
    profiles = json.loads((CONFIG / "editions.json").read_text())
    identities = json.loads((CONFIG / "original-disks.json").read_text())
    published = json.loads((CONFIG / "verified-releases.json").read_text())
    if repository != published["repository"]:
        raise ValueError("The approved downloads belong to another repository.")
    if not profiles.keys() == identities.keys() == published["editions"].keys():
        raise ValueError("Each edition needs an original disk checksum and an approved release.")
    prefix = f"https://github.com/{repository}/releases"
    source = (ROOT / "README.md").read_text()
    top, separator, body = source.partition("\n## Download and extract your virtual disk")
    if not separator:
        raise ValueError("The README must have its download and extraction section.")
    lines = top.splitlines()
    for edition, (number, fields) in download_rows(lines, profiles).items():
        approved = published["editions"][edition]
        disk = identities[edition]
        tag = approved["tag"]
        parts = verified_parts(repository, approved, disk)
        size = sum(part["size"] for part in parts) / 1e9
        links = []
        for part in parts:
            name = part["name"]
            label = "ZIP" if name.endswith(".zip") else Path(name).suffix
            links.append(f"[{label}]({prefix}/download/{tag}/{name})")
        fields[4:] = [f"{size:.2f} GB", " · ".join(links)]
        lines[number] = "| " + " | ".join(fields) + " |"
        for old in {profiles[edition].get("original"), approved["source"]} - {None}:
            body = body.replace(f"{prefix}/download/{old}/", f"{prefix}/download/{tag}/")
            body = body.replace(f"{prefix}/tag/{old})", f"{prefix}/tag/{tag})")
        body = body.replace(f"](docs/screenshots/{edition}.png)", f"]({prefix}/download/{tag}/desktop.png)")
        body = body.replace(f"](#release-{edition})", f"]({prefix}/tag/{tag})")
        print(f"{fields[0]}: {len(parts)} ZIP file(s), {size:.2f} GB, {disk['sha256']}")
    lines = [line for line in lines if not line.startswith("> This is the development branch.")]
    result = "\n".join(lines).rstrip() + "\n" + separator + body
    if source != result:
        (ROOT / "README.md").write_text(result)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repository", choices=["AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox"])
    update(parser.parse_args().repository)
