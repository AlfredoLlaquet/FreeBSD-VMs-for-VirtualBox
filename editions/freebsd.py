"""Identify each FreeBSD desktop and the official disk used to install it."""
import argparse
from dataclasses import dataclass
import json
from pathlib import Path

# These are the compressed cloud disk checksums in the amd64 virtual machine
# section of https://www.freebsd.org/releases/<version>R/announce/.
IMAGE_SHA256 = {
    "14.5": "a2a8cd84cd59077225a0e75ead852e8a08fe26f9ab251a96d5a4fd4fe1db4454",
    "15.1": "e4ca4db889f8559c9b9dfcacc70405c038476f4b6d41649b152d3809a2ed9e1f",
    "15.2": "e07479cac65f61f44623b3251aeae53223887e0fc2347d84ed190f01e9d1425b",
}
LABELS = {"xfce": "Xfce", "gnome": "GNOME", "plasma": "Plasma", "cwm": "cwm"}


@dataclass(frozen=True)
class Edition:
    version: str
    desktop: str

    @property
    def hostname(self):
        # Preserve the names on the four original disks.
        if self.version == "15.1":
            return f"fbsd-{self.desktop}"
        return f"fbsd-{self.version.replace('.', '-')}-{self.desktop}"

    @property
    def disk_name(self):
        return f"FreeBSD-{self.version}-{LABELS[self.desktop]}-amd64"

    @property
    def source(self):
        return f"https://download.freebsd.org/releases/VM-IMAGES/{self.version}-RELEASE/amd64/Latest/"

    @property
    def image(self):
        return f"FreeBSD-{self.version}-RELEASE-amd64-BASIC-CLOUDINIT-ufs.qcow2.xz"


def load_editions():
    path = Path(__file__).resolve().parents[1] / "collection" / "editions.json"
    editions = {}
    for key, profile in json.loads(path.read_text()).items():
        if "version" not in profile:
            continue  # GhostBSD, NomadBSD and helloSystem supply their own installation media.
        version, desktop = profile["version"], profile["desktop"]
        expected = desktop if version == "15.1" else f"freebsd-{version}-xfce"
        if (key != expected or version not in IMAGE_SHA256 or desktop not in LABELS
                or (version != "15.1" and desktop != "xfce")):
            raise ValueError(f"Check the FreeBSD version and desktop for {key} in {path}.")
        editions[key] = Edition(version, desktop)
    return editions


EDITIONS = load_editions()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Print the disk name without its filename extension.")
    parser.add_argument("edition", choices=EDITIONS)
    print(EDITIONS[parser.parse_args().edition].disk_name)
