In this file, the agents must maintain the change history, record the decisions made, keep an up-to-date map of all repository files explaining their purpose, explain the directives to be followed, and document how new decisions translate into new or updated directives and files. This documentation file can grow as much as convenience requires. At the same time, information about old decisions, functionalities, or actions that are no longer applicable and whose interest has become only historic may be erased.

# Maintaining the VirtualBox desktop collection

## December 21, 2026 — Nine verified releases

Alfredo approved the repository rename, FreeBSD 14.5 and 15.2 with Xfce, immutable publication after testing, and promotion to the default branch. The repository has its new name, GitHub redirects the old address, and the OpenBSD and Other BSD collections now link directly to the new address. Preserve all seven earlier releases and their tags. The new builder selects and checks each release’s own cloud disk. All nine local tests and the workflow and shell syntax checks passed.

[Preparation run 50874322211](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/actions/runs/50874322211) completed both installations at `e6dee38c75121a7473fd8def695b58231d706426`. [FreeBSD 15.2 trial 50876069934](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/actions/runs/50876069934) started at `9b417ea2fbeb29eb22fff75cfacea634611c7e95`. [FreeBSD 14.5 trial 50877468101](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/actions/runs/50877468101) started at `71986c78585d6fbbd27f21f37b37c42b0f211920`. The tests passed on independent copies. The first 14.5 copy stopped when VirtualBox reported a device lock error. The automatic retry passed on a new copy with the same 3072 MB and two processors. Both anonymous trial downloads matched their original disks. The [verification record](docs/verification.md) identifies the kernel, system programs, Xfce session manager and checksum for each disk.

[Publication run 50882627677](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/actions/runs/50882627677) reserved the two new tags at `1991e2c4c56b9ebd06c4996a3f49985746bd24a7` and published the 20 approved files. Both final downloads matched the original disks. The [link check](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/actions/runs/50882627677/job/157062990065) regenerated the same download table and checked all 38 release links. GitHub lists FreeBSD 15.2 with Xfce as the latest release. All nine releases are immutable. The previous seven tags still point to `13a568ed8937253a9925eca9f0fcb15d59f0c3b2`. All 69 earlier files retained their identifiers, sizes and checksums.

All nine public release descriptions match the updated generator. Each description uses the new address and lists each part of a split ZIP separately. The older printed guides remain inside their original archives. The repository description and the README should describe the same nine disks. For a future change to the guide, use the manual download check below. Leave the published tags and archives in place.

## Working rules for every change

- Alfredo Llaquet-Alsina directs the project. ChatGPT implements the changes he authorizes. Treat upstream repositories as read-only. Never send a change, issue, pull request or message to an upstream project. Check the owner, repository, branch and current commit before writing.
- Favor reliability, performance and predictable recovery. Choose the simplest design that meets the current requirements, even when it replaces an earlier approach. Follow a change through every affected script, workflow, test and guide. Check both the new behavior and the features that already work.
- Write in plain American English, including messages, comments and commit descriptions. Give readers enough information to recognize success and recover from errors. Keep the public guide, linked table of contents, author credit, technical explanation and file map current. Review the finished writing separately after testing.
- Ask for essential choices before starting a long operation. Show progress, explain warnings when they occur and summarize them afterward. Allow people to pause, resume or cancel where possible. Reuse verified results. Continue independent work when one item fails. Protect original data and never publish an unverified replacement.
- Keep the code easy to find, test and change. Give each component one clear purpose. Avoid unnecessary layers and duplicate instructions. Use one agent unless Alfredo authorizes more. A coordinator checks everyone’s work and preserves it before starting unattended jobs.
- Keep work on the designated working branch until Alfredo approves publication. Verify all releases before updating the public links there. Advance `main` only by fast-forward, then read both branch positions back from GitHub. Do not start a build for a change to the documentation alone.

## Before launching GitHub Actions

The coordinator must first collect every participant’s current changes, commit and push them to GitHub, and confirm the remote branch contains them. Keep one current recovery section in this file. Before launch, record what is complete, what remains, any unresolved problem, the tests to run and the next step. Add the run number as soon as GitHub assigns it. A successor must be able to resume from the repository. Use documentation-only commits for status updates and rerun only the affected jobs.

## Directives and decisions

- Update this record with each repository change. Keep the opening paragraph and the instruction in `AGENTS.md` verbatim.
- Work on the requested branch. Each of the six FreeBSD editions starts from the official cloud disk for its particular release. Build GhostBSD, NomadBSD, and helloSystem from the named projects’ own media so they retain their desktop, configuration, and release identity.
- The README serves readers in two stages. Above the Nerd Section, explain download, setup, everyday operation, and troubleshooting. In the Nerd Section, explain how the actual disk was built and what the tests establish. Link verified results for the specific edition.
- Treat the upstream projects as read-only. Read their documentation and download their published software. Keep all changes and discussions in Alfredo’s repositories.
- Use the same section order, download columns and wording for common tasks as the OpenBSD and Other BSD collections. Give settings in VirtualBox’s own units. List Base Memory in MB and the processor count together. Explain each click in order, and distinguish automatic sign-in from a password prompt.
- Read the hardware settings in `collection/editions.json` for both the test and the printed guide. Correct either side of any discrepancy before publishing. Keep the disk, `START-HERE.txt`, `SHA256SUMS`, `IMAGE-INFO.txt`, `LICENSE`, and `THIRD-PARTY-NOTICES.txt` together in every ZIP download. When a ZIP needs several parts, keep the numbered files and the final `.zip` together. Extract the `.zip` file. Publish no separate VDI or trial link.
- When the instructions change, start from each existing disk and compare its SHA-256 before and after packaging. Run VirtualBox only on independent copies. A change to an approved disk needs a separate decision.
- Test and publish trial downloads as prereleases tied to the tested commit. Leave existing release files in place during review. At promotion, remove obsolete standalone VDI downloads and check that all new links point to verified archives. Update the working branch before fast-forwarding `main`, and promote only at Alfredo’s request.
- A documentation edit must never start a fresh guest installation. Run the package preparation and desktop release workflows manually. All seven workflows are manual. GitHub hosts the complete release process, including installation and testing of the release disks. For work outside a release that needs a desktop, use the appropriate QEMU desktop from agenttools.

## Repository map

All paths are relative to the root. Each entry in a grouped row has its own purpose.

| File | Purpose |
| --- | --- |
| `AGENTS.md`, `BETTER_AGENTS.md` | Maintenance instruction and its history, decisions, and file map. |
| `README.md`, `LICENSE`, `THIRD-PARTY-NOTICES.txt`, `.gitignore` | Reader and maintainer guide, project license, bundled-software notices, and local build exclusions. |
| `.github/workflows/prepare.yml`, `.github/workflows/release.yml` | Install the selected FreeBSD desktop packages and verify, archive, and publish their configured disks. |
| `.github/workflows/distributions.yml`, `editions/distributions/media.py` | Fetch and inspect upstream distribution media on the working branch. Verify pinned downloads before using them. |
| `editions/distributions/build.py`, `ghostbsd.sh`, `nomadbsd.sh` (same directory) | Run guest installation and export a standalone VDI. The two shell scripts install the upstream GhostBSD ZFS snapshot and complete the native NomadBSD first-run setup, respectively. |
| `editions/distributions/hellosystem.sh` | Use helloSystem’s live boot hook and native ZFS installer, then set up the local trial account and US English preferences. |
| `.github/workflows/test-distributions.yml`, `editions/distributions/get-disk.sh`, `editions/distributions/verify.py` | Coordinate distribution testing and publication, fetch a checked installation from the same branch, and exercise each graphical terminal across two boots. |
| `.github/workflows/repackage.yml`, `.github/workflows/release-zips.yml`, `collection/refresh.py` | Test selected disks. Recover the recorded test results before creating trial ZIP releases. Both jobs use the Python script to fetch and verify the original disks without installing any software in the guest. |
| `collection/editions.json`, `collection/guide.py` | Record hardware settings, source releases and archive checksums for all nine editions. Generate each disk’s printable instructions. |
| `collection/verify.sh`, `collection/package.sh`, `collection/publish.sh` | Test a separate copy in VirtualBox, assemble and check the six files in the download, and verify uploaded files before making the release available. |
| `collection/audit.py` | Download the public ZIP and its checksum list, verify all six entries, and compare the extracted VDI with the disk that passed its VirtualBox test. |
| `collection/reserve-tag.sh` | Reserve each trial release tag before packaging. If the branch advances, verify that only documentation changed. |
| `docs/virtualbox/choose-existing-disk.png` | Show the existing disk and Finish button in the real VirtualBox wizard. |
| `docs/virtualbox/disk-on-sata-port-0.png` | Show the selected disk on the SATA controller and its port. |
| `docs/verification.md` | Record the independent VirtualBox Manager walkthrough and public disk checksums. |
| `collection/original-disks.json`, `collection/update_readme.py` | Preserve each original VDI’s filename and SHA-256 checksum. Update the README’s sizes and download links only after matching them to a successful public download check for that disk. |
| `collection/MakeSplitZip.java` | Write standard split ZIP64 archives directly with Apache Commons Compress, including disks whose compressed data exceeds 4 GiB. |
| `docs/screenshots/ghostbsd.png`, `docs/screenshots/nomadbsd.png`, `docs/screenshots/hellosystem.png` | Original GhostBSD MATE, NomadBSD Xfce, and helloSystem test screenshots. The README now links to the screenshot for each release. |
| `editions/freebsd.py` | Select the official disk, checksum, machine name and output filename for a specific FreeBSD release and desktop. |
| `collection/check_links.py` | Compare the README with the approved release list and check the public pages, downloads and screenshots without an account. |
| `collection/test_publication.py` | Check the download table, release descriptions, trial job eligibility, tag selection and repeat publication without contacting GitHub. |
| `editions/test_freebsd.py` | Check image selection, guest identity and version differences without booting a guest. |
| `editions/checkpoint.py`, `editions/get-checkpoint.sh`, `editions/export.py` | Build the base FreeBSD package checkpoint, retrieve its checked artifact, and provision and convert an overlay to VDI. |
| `editions/host.sh`, `editions/vbox-host.sh` | Install host build tools and the pinned Oracle VirtualBox package. |
| `editions/emulator.py`, `editions/vbox.py`, `editions/remote.py` | Start QEMU, start a VirtualBox test copy, and provide guest SSH, keyboard, and monitor operations. |
| `editions/check.py`, `editions/focus.c` | Exercise the six installed FreeBSD editions and focus a guest X11 window for keyboard tests. |
| `guest/packages.sh`, `guest/provision.sh`, `guest/gdm.sh`, `guest/greeter.sh`, `guest/plasma-session.sh` | Install packages, configure the guest, set up GDM, configure xdm, and launch Plasma X11. |
| `guest/cwm/KEYS.txt`, `guest/cwm/install.sh` | Keyboard reference and installer for the custom cwm desktop. |
| `guest/cwm/bin/mvm-cwm-session`, `mvm-keys`, `mvm-launch`, `mvm-screenshot` (same directory) | Start the session, show the key guide, launch an application, and capture a screenshot. |
| `guest/cwm/home/.Xresources`, `.cwmrc`, `.gtkrc-2.0` (same directory) | X resource defaults, cwm key bindings and window rules, and GTK 2 appearance. |
| Under `guest/cwm/home/.config/`: `conky/conky.conf`, `dunst/dunstrc`, `picom/picom.conf`, `tint2/tint2rc` | System monitor, notifications, compositing, and panel configuration, respectively. |
| Under the same directory: `gtk-3.0/settings.ini`, `gtk-4.0/settings.ini`, `qt6ct/qt6ct.conf`, `zathura/zathurarc` | Toolkit appearance for GTK 3, GTK 4, and Qt 6, followed by PDF viewer settings. |

## Change history

- **November 27, 2026.** Added the FreeBSD 15.1 Xfce, GNOME, Plasma, and cwm builds. Successive changes refined first boot, graphical login and terminal tests, checkpoint selection, CPU and memory verification, and archive publication.
- **November 28–29.** Added release screenshots and clarified VirtualBox storage, screen blanking, graphics controller selection, and paused boots.
- **November 30.** Created the working branch from `7e2a039`. Added this directive and file map. Began separate media preparation for the candidate distributions. NomadBSD supplies its own FreeBSD 14.1 base.
- **November 30, disk construction.** Pin the upstream release media and the existing FreeBSD helper by SHA-256. Use a separate target disk for installation. Check the exported sectors and verify the VDI recovered from its archive.
- **November 30, GhostBSD boot.** The install reached the boot-code write. Set the dotted loader tunable directly in `loader.conf`, since `sysrc` accepts shell variable names.
- **November 30, local trial downloads.** Keep only the VDI inside the split download. Check its SHA-256 after extraction, type into the guest’s graphical terminal on two boots, record its session process and boot time, and stage each successful edition as a trial release.
- **November 30, documentation directive.** Adopted Alfredo’s revised opening paragraph, including the sentence about the length of this record.
- **November 30, desktop acceptance.** Read the IPv4 route using its absolute path and allow for DHCP after the desktop starts. A distribution must reach its native graphical desktop to qualify.
- **November 30, NomadBSD CPU count.** The two-CPU nested host stopped with a VirtualBox ring-0 assertion. The one-CPU boot reached the official Xfce desktop and answered from a graphical terminal as `nomad`. Use one CPU for this disk’s full verification.
- **November 30, GhostBSD first display.** The native X11 hardware detector runs before LightDM. Wait for a graphically painted screen and tolerate the short interval without a framebuffer while the monitor changes modes.
- **November 30, edition selection.** Removed the console-only candidate after its native graphical session failed to appear in VirtualBox. Publish the usable GhostBSD and NomadBSD disks. Offer the identical VDI as a single file for a local trial and in numbered public release parts for long-term download.
- **November 30, GhostBSD video.** The live hardware detector removes the VESA package on VirtualBox. Prepared a fixed VESA configuration while the native driver trial was running. The excluded build’s temporary disk was removed from the project’s download storage.
- **November 30, verified native desktops.** The original GhostBSD disk reached MATE, opened its terminal and rebooted successfully with the upstream hardware detector. Retained that configuration and retired the unused VESA trial. NomadBSD reached Xfce twice on one CPU. Provide the raw verified VDI before staging the public archive. A trial release records the exact installation and verification runs.
- **November 30, handoff.** Updated the README's edition chooser, local setup, sign-in, troubleshooting, and Nerd Section. Added the two guest screenshots. Verified GhostBSD on 8 GiB with two CPUs and NomadBSD on 4 GiB with one CPU, each across a guest-requested reboot. The direct VDI downloads use the same bytes as the two-part public archives.
- **November 30, helloSystem installation.** Added the upstream stable 0.8.1 build 0H324 as a candidate. Its ISO carries FreeBSD 13.1. Use the native installer and require its Filer, Menu, graphical terminal, network, and a second boot before listing the disk for download.
- **November 30, installer USB.** The native live hook found the FAT volume but requested write access when mounting it. Present the temporary installer settings through a disposable writable overlay.
- **November 30, helloSystem graphical login and download.** The native installer carried over the live system’s disabled SLiM service. Enable it on the installed disk and exercise Filer’s Open Terminal command using the PC keyboard’s left Alt key. The original test releases included a separate VDI alongside the archive. The current collection offers the disk in a ZIP with the instructions, checksums and notices.
- **November 30, helloSystem window manager.** With 3D off, the release’s LLVM renderer aborted KWin on an emulated display while Filer still drew the wallpaper. Disabling compositing restored the native menu bar, window manager, and QTerminal. Record and require the signed-in user’s `kwin_x11`, `Filer`, and `Menu` processes on both VirtualBox boots.
- **November 30, verified helloSystem handoff.** The 0H324 disk booted twice in VirtualBox 7.2.22 with 4 GiB and two CPUs. On each boot Filer opened QTerminal as `desktop`, KWin and Menu were running, and DHCP supplied the NAT route. Published the 1,818,427,904-byte VDI and its single-volume archive. Updated the README’s chooser, setup, sign-in, daily use, and Nerd Section, added the actual VirtualBox desktop capture, and credited the upstream release in the third-party notices.
- **December 11, 2026. Test the existing disks before packaging them.** Added the seven original download identities to `collection/editions.json`. The first run of the new verification workflow at `d36896c` checks each original archive, starts a copy of the extracted VDI, and stores the settings, verification report and SHA-256 checksum together so a different disk cannot inherit the result.
- **December 11, 2026. A common download for all seven editions.** Alfredo ended the separate trial policy for the three distributions. This supersedes the November 30 decisions to offer direct VDIs or distribute archives containing only a disk. Both build paths now use the same instructions, ZIP packaging, and publication scripts in `collection/`. The distribution build also transfers all six files in a temporary ZIP between jobs. The repackage workflow checks existing disks without installing any guest software. It leaves the original release assets available during review.
- **December 11, 2026. Verification and instructions.** The previous VirtualBox test of the four original editions defaulted to VBoxVGA while the README specified VMSVGA. The verification script now reads the same hardware settings as the guide. It retries the known VirtualBox device lock failure on a fresh copy without changing the processor count. The three distributions now report their package lists and show a terminal in addition to the desktop. Their automatic logins need no sign-in screenshot. The full tests issue a guest shutdown after the second boot and wait for VirtualBox Manager’s Powered Off state before host cleanup. An aborted guest fails the test. The new README separates creation, settings, startup, passwords, shutdown, and troubleshooting. The repository instructions now use the opening paragraph in Alfredo’s current directive.

- **December 11, 2026. Verify what readers download.** Fresh installations and repackaged disks must also pass the public download check. It fetches every ZIP part without signing in, checks the six filenames, verifies the guide against its copy on the release page, does the same for the disk information and compares the extracted VDI with the recorded SHA-256. For repackaged disks the comparison uses the checksum collected by the independent VirtualBox job.

- **December 11, 2026. Reading the final power state.** The NomadBSD shutdown test reached the point where VirtualBox was releasing the old console. A simultaneous state query returned `VBOX_E_INVALID_OBJECT_STATE`. The same VirtualBox host also reported that its console object was not ready during the OpenBSD collection’s shutdown test. The verifier now waits and asks for the state again in either case. Other errors still fail, and only an explicit Powered Off result passes.

- **December 11, 2026. Recognizing a successful sign-in.** The README now describes what is visible in the verified GhostBSD, NomadBSD and helloSystem screenshots. Their accounts and disks are unchanged.

- **December 21, 2026. Three versions of FreeBSD with Xfce.** Alfredo approved renaming the collection to `FreeBSD-VMs-for-VirtualBox` and requested exactly two more disks. Added the 14.5 and 15.2 Xfce installations. The four FreeBSD 15.1 desktops and the three distributions retain their existing downloads. All three collection guides now use the new address. The download table groups the three versions with Xfce, followed by the other 15.1 desktops and the three distributions.
- **December 21, 2026. Testing and publication.** The installer verifies each cloud image, selects the package repository for the chosen FreeBSD version and gives each new guest a distinct computer name. The exporter and VirtualBox verifier reject a guest with the wrong name or system version. All builds start manually. Publication checks the approved trial jobs and reserves only the two new tags. The table updater matches edition names, checks all nine immutable releases and verifies disk information before changing the guide.

## Test results from December 11, 2026

All seven editions passed startup, graphical use, reboot and shutdown in VirtualBox. Every public ZIP was downloaded and checked independently. The extracted VDIs matched all seven original SHA-256 values, including the 14,966,522,368-byte Plasma disk recovered from its three-part ZIP64 archive. All seven graphical setup walkthroughs passed.

| Task | Run |
| --- | --- |
| Original two-boot checks (all passed) | [48837072648](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/actions/runs/48837072648) |
| Guest shutdown tests | [48838134043](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/actions/runs/48838134043) |
| Targeted shutdown retry | [48839821684](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/actions/runs/48839821684) |
| ZIP creation and anonymous download audit | [48839505945](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/actions/runs/48839505945) |
| ZIP audit for the targeted retry | [48840488263](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/actions/runs/48840488263) |
| Plasma ZIP64 publication and public download | [48843996866](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/actions/runs/48843996866) |

## December 14, 2026 — Publishing the approved ZIP files

Alfredo authorized immutable releases of the exact ZIPs checked on December 11. The disk, the archive, every numbered part and the accompanying files must keep their original bytes. The last link in the printed guide reflects the address in use when the archive was made. The release notes, `collection/guide.py` and `collection/publish.sh` now direct readers to the public guide. The README has a linked table of contents and links to the two companion projects.

### Files used for this publication

| File | Purpose |
| --- | --- |
| `collection/verified-releases.json` | Name the approved source release, the successful download check, the new tag, and the size in bytes and SHA-256 of every file. |
| `collection/promote.py` | Verify each source and the disk inside the ZIP, copy the files unchanged, compare the draft against the recorded checksums and verify the published download. |
| `.github/workflows/publish-verified.yml` | Reserve the approved tags, then publish and check each edition separately. Only a manual publication request starts these jobs. |

### Publication and verification

[Run 49207212071](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/actions/runs/49207212071) reserved the release tags at `13a568ed8937253a9925eca9f0fcb15d59f0c3b2`. The first attempt verified the original disks and created the drafts. GitHub did not list the new drafts immediately. Retrying the affected jobs in the same run reused those drafts. The release script now waits for GitHub to list a new draft and report all upload checksums before it continues.

All seven releases are immutable. The 69 uploaded files matched the original names, sizes and SHA-256 checksums. Downloading the 14 ZIP files and numbered parts without signing in reproduced all seven original disk checksums. We left the operating systems and archives unchanged. The [verification record](docs/verification.md) and [setup guide](README.md) link to the published copies. `collection/update_readme.py` recognizes the approved release for each disk so refreshing the table keeps those links.

## Release procedure for the two additional Xfce editions

All release work runs on GitHub through **Actions** on the working branch. Use **Prepare desktop packages** and choose `both-new-xfce` for the pair or select one by its full name. Wait for the preparation jobs to save the powered-off disks and their checksums. Within two days, start **Verify and publish desktop editions** with the same selection and the preparation run number. Each job tests its own copy in VirtualBox, creates a trial download, and checks that the public ZIP contains the disk that passed. If a single installation fails, retry that edition alone and keep the other result.

Only after both downloads pass, add their trial tags, job numbers, file sizes and checksums to `collection/verified-releases.json`. Record the original disks and archive parts in the other two collection lists. Choose fresh public tags. After review and authorization, select `publish-verified` in **Verify and publish desktop editions**. This runs **Publish the verified VirtualBox ZIP files**. It must leave the December 14 tags and downloads unchanged. Check the draft, tag and checksums before retrying an interrupted publication. Mark FreeBSD 15.2 with Xfce as the latest release. Prepare the versioned links and sizes in the working copy before publication. The release job regenerates the table from the published downloads, checks each public link and compares the resulting README with the working copy. To repeat only those checks, choose `check-downloads` in **Verify and publish desktop editions**. Correct any discrepancies before promotion.

For an approved change to printed instructions only, run **Verify the installed disks** and then **Package verified desktop downloads as ZIP** with the test run number. Keep the disk itself identical. **Build distribution desktops** installs the selected distribution and starts **Test and publish distribution disks**. Run the latter separately only to retry the release from a known installation. There is no need to run any of these four workflows to add the two Xfce editions.

## The helloSystem download and historical copies

The [separate check of the earlier helloSystem disk](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/actions/runs/49207212071/job/151380367970) recovered the disk with SHA-256 `a6a9d39ed845895f43f31c4047f88bba7d6f5c20fb807e61c979ee4cadf2bd50` from its original 7-Zip archive. The current ZIP contains a different installation. Only the current ZIP appears in the download table.

[Run 49209667392](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/actions/runs/49209667392) checked all six redundant copies and removed four temporary disk downloads from GitHub Actions. The job edited the notes on the [November 30 test release from run 46482003026](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/releases/tag/development-hellosystem-46482003026-1) first. GitHub locked the release when the notes changed. The job stopped with the standalone disk still attached. Its SHA-256 checksum matches the disk inside the current ZIP. The old release also holds the original compressed archive. Leave that release intact.

[Run 49209919983](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/actions/runs/49209919983) removed the standalone disk from the [earlier test release](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/releases/tag/development-hellosystem-46481117684-1) before editing its notes. Both releases now point readers to the same current ZIP. Both old archives kept their original identifiers, sizes and SHA-256 checksums. All 15 other Actions files and every other release file also matched the records taken before cleanup. The temporary cleanup jobs have been removed from the workflow.

For future promotions, complete any approved removal from an editable test release before editing its notes. Check the compressed backup first. A change to the notes can lock all remaining attachments.

## Checks before promotion

The link checks covered every archive part, release page, screenshot and relative link in the guides. The README updater reproduced the same public links from both the old and new tables and rejected a simulated change in file size. The publication tests covered a delayed draft, a missing draft and a retry of an already published release. Before each promotion, confirm that `main` is an ancestor of the approved revision. Advance it without forcing the update, then compare the two branch positions on GitHub.
