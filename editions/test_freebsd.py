"""Check FreeBSD disk selection without starting a virtual machine."""
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import Mock, patch

import checkpoint
from freebsd import EDITIONS, IMAGE_SHA256
from remote import Guest


class FreeBSDTests(unittest.TestCase):
    def test_six_distinct_disks(self):
        expected = {
            "freebsd-15.2-xfce": "FreeBSD-15.2-Xfce-amd64",
            "xfce": "FreeBSD-15.1-Xfce-amd64",
            "freebsd-14.5-xfce": "FreeBSD-14.5-Xfce-amd64",
            "gnome": "FreeBSD-15.1-GNOME-amd64",
            "plasma": "FreeBSD-15.1-Plasma-amd64",
            "cwm": "FreeBSD-15.1-cwm-amd64",
        }
        self.assertEqual({key: disk.disk_name for key, disk in EDITIONS.items()}, expected)
        self.assertEqual(len({disk.hostname for disk in EDITIONS.values()}), len(expected))
        self.assertEqual(checkpoint.IMAGE, EDITIONS["xfce"].image)
        self.assertEqual(checkpoint.SHA256, IMAGE_SHA256["15.1"])

    def test_cloud_disk_and_first_boot_script(self):
        for key, disk in EDITIONS.items():
            with self.subTest(key=key), tempfile.TemporaryDirectory() as directory:
                work = Path(directory)
                archive = f"FreeBSD-{disk.version}-RELEASE-amd64-BASIC-CLOUDINIT-ufs.qcow2.xz"
                (work / archive).touch()
                with patch("sys.argv", ["checkpoint.py", key, directory]), \
                        patch("checkpoint.subprocess.run") as run, patch("checkpoint.pexpect.spawn") as start:
                    guest = start.return_value.__enter__.return_value
                    guest.match.group.return_value = "0"
                    guest.exitstatus = 0
                    checkpoint.main()
                calls = run.call_args_list
                directory_url = f"https://download.freebsd.org/releases/VM-IMAGES/{disk.version}-RELEASE/amd64/Latest/"
                self.assertEqual(calls[0].args[0][-1], directory_url + archive)
                self.assertEqual(calls[1].args[0], ["sha256sum", "-c", "-"])
                self.assertEqual(calls[1].kwargs["input"], f"{IMAGE_SHA256[disk.version]}  {archive}\n")
                self.assertEqual(calls[2].args[0], ["xz", "-dc", archive])
                seed = work / "nocloud"
                self.assertIn(f"local-hostname: {disk.hostname}\n", (seed / "meta-data").read_text())
                script = seed / "user-data"
                self.assertIn(f"set -- {disk.desktop} {disk.version} {disk.hostname}\n", script.read_text())
                subprocess.run(["sh", "-n", script], check=True)

    def test_guest_must_match_the_selected_disk(self):
        guest = Mock(spec=Guest)
        for key, disk in EDITIONS.items():
            with self.subTest(key=key):
                release = disk.version + "-RELEASE"
                report = f"{disk.hostname}\n{release}\n{release}-p12\n"
                guest.run.return_value = subprocess.CompletedProcess("ssh", 0, report)
                self.assertIn(release, Guest.check_freebsd(guest, disk))
                for wrong in (
                    report.replace(disk.hostname, "another-machine"),
                    report.replace(release, "99.9-RELEASE", 1),
                    report.replace(release + "-p12", "99.9-RELEASE"),
                    report.replace("-p12", "-unexpected"),
                    report.splitlines()[0],
                ):
                    guest.run.return_value = subprocess.CompletedProcess("ssh", 0, wrong)
                    with self.assertRaises(RuntimeError):
                        Guest.check_freebsd(guest, disk)


if __name__ == "__main__":
    unittest.main()
