"""Check the nine public release pages, archive links and screenshots without signing in."""
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]


def check(url):
    # A HEAD request follows GitHub's redirect without fetching another copy of a multi-GB disk.
    result = subprocess.run([
        "curl", "--silent", "--show-error", "--head", "--location", "--fail",
        "--retry", "3", "--retry-all-errors", "--max-time", "50",
        "--proto", "=https", "--proto-redir", "=https", "--output", "/dev/null", url,
    ])
    print(f"{'Failed' if result.returncode else 'Checked'} {url}", flush=True)
    return result.returncode == 0


def public_links(guide, manifest):
    prefix = f"https://github.com/{manifest['repository']}/releases"
    links = set(re.findall(r"\]\((" + re.escape(prefix) + r"/[^)]+)\)", guide))
    required = set()
    allowed = set()
    for edition in manifest["editions"].values():
        tag = edition["tag"]
        required.add(f"{prefix}/tag/{tag}")
        for name in edition["assets"]:
            url = f"{prefix}/download/{tag}/{name}"
            allowed.add(url)
            if name == "desktop.png" or re.search(r"\.z(ip|[0-9]{2})$", name):
                required.add(url)
    missing = required - links
    extra = links - required - allowed
    if missing or extra:
        raise ValueError(f"Missing release links: {sorted(missing)}. Unrecognized links: {sorted(extra)}.")
    return sorted(links)


if __name__ == "__main__":
    manifest = json.loads((ROOT / "collection" / "verified-releases.json").read_text())
    urls = public_links((ROOT / "README.md").read_text(), manifest)
    with ThreadPoolExecutor(max_workers=3) as pool:
        results = list(pool.map(check, urls))
    if not all(results):
        raise SystemExit(f"GitHub could not serve {results.count(False)} of {len(urls)} links.")
    print(f"All {len(urls)} release links in the README worked without signing in.")
