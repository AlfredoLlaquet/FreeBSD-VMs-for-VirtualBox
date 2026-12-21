"""Simulate publication and link updates without writing to GitHub or the real README."""
from contextlib import redirect_stdout
import hashlib
from io import BytesIO, StringIO
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import promote
import update_readme

HERE = Path(__file__).resolve().parent
REPOSITORY = "AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox"


class PublicationTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.profiles = json.loads((HERE / "editions.json").read_text())
        self.disks = json.loads((HERE / "original-disks.json").read_text())
        self.records = json.loads((HERE / "verified-releases.json").read_text())["editions"]
        self.jobs = []
        self.downloads = {}
        self.releases = {}
        # The two new test records are deliberately separate from real build results.
        for job, edition in enumerate(promote.NEW_EDITIONS, start=1):
            stem = "FreeBSD-" + self.profiles[edition]["version"] + "-Xfce-amd64"
            self.disks[edition] = {"name": stem, "sha256": hashlib.sha256(stem.encode()).hexdigest()}
            names = ["START-HERE.txt", "IMAGE-INFO.txt", "SHA256SUMS-downloads.txt", "PACKAGES.txt",
                     "verification.txt", "desktop.png", "before-login.png", "terminal.png",
                     stem + ".z01", stem + ".zip"]
            self.records[edition] = {
                "job": job, "source": f"development-zip-{edition}-123-2",
                "tag": "virtualbox-2026.12.21-" + edition,
                "assets": {n: [1, hashlib.sha256(n.encode()).hexdigest()] for n in names},
            }
            self.jobs.append({"id": job, "name": f"Trial / Make the {edition} download", "conclusion": "success",
                              "steps": [{"name": promote.AUDIT_STEP, "conclusion": "success"}]})
        for edition, record in self.records.items():
            disk = self.disks[edition]
            info = (f"Disk filename: {disk['name']}.vdi\n"
                    f"SHA-256 of the disk before its first start: {disk['sha256']}\n").encode()
            self.downloads[edition] = info
            record["assets"]["IMAGE-INFO.txt"] = [len(info), hashlib.sha256(info).hexdigest()]
            assets = [{"name": n, "size": size, "digest": "sha256:" + digest,
                       "browser_download_url": edition, "state": "uploaded"}
                      for n, (size, digest) in record["assets"].items()]
            self.releases[record["tag"]] = dict(tag_name=record["tag"], immutable=True, draft=False,
                                                 prerelease=False, assets=assets)
        (self.root / "editions.json").write_text(json.dumps(self.profiles))
        (self.root / "original-disks.json").write_text(json.dumps(self.disks))
        (self.root / "verified-releases.json").write_text(json.dumps({
            "repository": REPOSITORY, "editions": self.records}))
        self.readme = self.root / "README.md"
        self.readme.write_text((HERE.parent / "README.md").read_text())
        self.enterContext(redirect_stdout(StringIO()))
        self.enterContext(patch.multiple(promote, create=True, RECORDS=self.records, REVISION="current",
                                         ROOT=self.root, REPOSITORY=REPOSITORY, HOME="https://github.com/" + REPOSITORY))
        self.enterContext(patch.multiple(update_readme, ROOT=self.root, CONFIG=self.root))
        self.enterContext(patch.object(update_readme, "api", side_effect=lambda repo, path: self.releases[path.split("/")[-1]]))
        self.enterContext(patch.object(update_readme, "urlopen", side_effect=lambda url, timeout: BytesIO(self.downloads[url])))

    def test_select_downloads_by_label_even_after_moving_rows(self):
        lines = self.readme.read_text().splitlines()
        rows = update_readme.download_rows(lines[:lines.index("## Download and extract your virtual disk")],
                                            self.profiles)
        self.assertEqual(len(rows), 9)
        first, second = rows["freebsd-14.5-xfce"][0], rows["freebsd-15.2-xfce"][0]
        lines[first], lines[second] = lines[second], lines[first]
        self.readme.write_text("\n".join(lines))
        update_readme.update(REPOSITORY)
        result = self.readme.read_text()
        for edition, profile in self.profiles.items():
            row = next(line for line in result.splitlines() if line.startswith("| " + profile["label"] + " |"))
            self.assertIn(self.records[edition]["tag"] + "/" + self.disks[edition]["name"] + ".zip", row)
            self.assertNotIn("#release-" + edition, result)
        update_readme.update(REPOSITORY)
        self.assertEqual(self.readme.read_text(), result)

    def test_reject_duplicate_missing_or_mistyped_label(self):
        profiles = {"xfce": self.profiles["xfce"]}
        row = "| FreeBSD 15.1 Xfce | Xfce | 3072 | 2 | ... | ... |"
        unknown = row.replace("15.1", "15.2")
        for lines in ([row, row], [], [unknown], [row, unknown], [row.replace("3072", "1024")]):
            with self.subTest(lines=lines), self.assertRaises(ValueError):
                update_readme.download_rows(lines, profiles)

    def test_reject_unverified_downloads_without_partial_readme_edits(self):
        source = self.readme.read_text()
        release = self.releases[self.records["freebsd-14.5-xfce"]["tag"]]
        for target, change in [(release, {"prerelease": True}), (release, {"draft": True}),
                               (release, {"immutable": False}), (release["assets"][0], {"size": 0}),
                               (self.downloads, {"freebsd-14.5-xfce": self.downloads["xfce"]})]:
            with self.subTest(change=change), patch.dict(target, change), self.assertRaises(ValueError):
                update_readme.update(REPOSITORY)
            self.assertEqual(self.readme.read_text(), source)

    def test_reserve_only_two_tags_and_leave_existing_tags_in_place(self):
        previous = {"refs/tags/" + r["tag"]: "original" for e, r in self.records.items()
                    if e not in promote.NEW_EDITIONS}
        self.assertEqual(len(previous), 7)
        tags = previous.copy()
        writes = []

        def api(path, *args):
            if path == "actions/runs/123/attempts/2/jobs?per_page=100":
                return {"jobs": self.jobs}
            if path == "git/matching-refs/tags/":
                return [{"ref": name, "object": {"sha": revision}} for name, revision in tags.items()]
            self.assertEqual(path, "git/refs")
            name = args[3].removeprefix("ref=")
            self.assertNotIn(name, tags)
            writes.append(name)
            tags[name] = "current"
            return {"object": {"sha": "current"}}

        with patch.object(promote, "api", side_effect=api):
            with patch.dict(self.jobs[1]["steps"][0], conclusion="failure"), self.assertRaises(RuntimeError):
                promote.reserve_tags()
            self.assertEqual(writes, [])
            promote.reserve_tags()
            promote.reserve_tags()
            with self.assertRaises(RuntimeError):
                promote.publish("xfce")
        self.assertEqual(writes, ["refs/tags/" + self.records[e]["tag"] for e in promote.NEW_EDITIONS])
        self.assertEqual({name: tags[name] for name in previous}, previous)

    def test_release_notes_list_every_archive_part_in_order(self):
        self.enterContext(patch.dict(os.environ, GITHUB_RUN_ID="123"))
        record = self.records["freebsd-15.2-xfce"]
        for parts, wording in [
                (["disk.zip"], "extract the contents"),
                (["disk.z01", "disk.zip"], "Download both files"),
                (["disk.z01", "disk.z02", "disk.zip"], "Download all three files")]:
            notes = promote.notes_for(record, parts)
            self.assertIn(wording, notes)
            links = [f"[`{name}`]({promote.HOME}/releases/download/{record['tag']}/{name})" for name in parts]
            if len(parts) == 1:
                self.assertIn("Download " + links[0], notes)
            else:
                self.assertEqual([line for line in notes.splitlines() if line.startswith("- ")],
                                 ["- " + link for link in links])
                self.assertIn("Open **disk.zip**", notes)

    def test_only_15_2_becomes_latest_and_retries_do_not_republish(self):
        self.enterContext(patch.dict(os.environ, GITHUB_RUN_ID="123", RUNNER_TEMP=str(self.root)))
        for edition in promote.NEW_EDITIONS:
            record = self.records[edition]
            tag = record["tag"]
            release = self.releases[tag]
            parts = [self.disks[edition]["name"] + suffix for suffix in (".z01", ".zip")]
            release.update(id=1, html_url="test", target_commitish="current",
                           name=self.profiles[edition]["name"] + " for VirtualBox", body=promote.notes_for(record, parts))
            replies = {"actions/runs/123/attempts/2/jobs?per_page=100": {"jobs": self.jobs},
                       "git/ref/tags/" + tag: {"object": {"sha": "current"}},
                       "releases/1": release, "releases/latest": release}
            with patch.object(promote, "api", side_effect=replies.__getitem__), \
                    patch.object(promote, "find_release", side_effect=[dict(release, draft=True), release]), \
                    patch.object(promote, "copy_source", return_value=parts), \
                    patch.object(promote.audit, "main") as audit, patch.object(promote, "github") as command:
                promote.publish(edition)
                release["body"] = release["body"].replace("\n", "\r\n")
                promote.publish(edition)
                latest = "true" if edition == "freebsd-15.2-xfce" else "false"
                command.assert_called_once_with("release", "edit", tag, "--repo", REPOSITORY,
                                                "--draft=false", "--latest=" + latest)
                self.assertEqual(audit.call_count, 2)


if __name__ == "__main__":
    unittest.main()
