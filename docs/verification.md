# Independent checks of the FreeBSD downloads

On December 11, 2026, reviewers checked the [setup instructions](../README.md#create-your-virtual-machine) and all seven ZIP downloads. The [download table](../README.md#choose-your-desktop) offers the same archives the reviewers checked.

## VirtualBox settings

The setup walkthrough used Oracle VirtualBox 7.2.22 r175245 on Debian 13 for x86-64. The test computer ran Debian kernel 6.12.117 in QEMU using software emulation. Xvfb provided an X11 display for the English VirtualBox Manager.

For each edition, the reviewer created a new machine in the graphical interface, chose an existing test disk, clicked **Finish**, and moved the disk from IDE to SATA port 0. After the reviewer clicked **OK**, VirtualBox reported the expected operating system profile, base memory, processor count, firmware, USB tablet, USB controller, graphics controller, video memory, 3D setting, and network adapter. The walkthrough used empty example disks and left each machine powered off. The [separate desktop tests](../README.md#how-the-image-is-prepared-and-verified) started copies of the installed systems.

## Download checks

The reviewers downloaded every ZIP part from GitHub without signing in, checked each part against its published checksum, and calculated the SHA-256 checksum of every extracted virtual disk. Each ZIP contained its disk and five accompanying files. The instructions and disk information inside each ZIP matched the copies on its release page.

**All seven disks matched their originals.** The first checksum in each row links to the original release. The second links to the release with the ZIP archive. Both checksums identify the extracted virtual disk (`.vdi`). To check the compressed files themselves, follow [Did the whole download arrive?](../README.md#did-the-whole-download-arrive).

| Edition | Original disk SHA-256 | Settings walkthrough | Disk SHA-256 after extraction from the ZIP |
| --- | --- | --- | --- |
| FreeBSD 15.1 with Xfce | [`8b768da4a64c6c3213d65c9803de813aff10e126b30ab4553c8413f3d164a3e5`](https://github.com/AlfredoLlaquet/FreeBSD15-VM-for-VirtualBox/releases/tag/freebsd-15.1-xfce-46054179766-1) | Passed | [`8b768da4a64c6c3213d65c9803de813aff10e126b30ab4553c8413f3d164a3e5`](https://github.com/AlfredoLlaquet/FreeBSD15-VM-for-VirtualBox/releases/tag/virtualbox-2026.12.14-xfce) |
| FreeBSD 15.1 with GNOME | [`2b5618fc2b4b0e0141a9f34114c9aa5bea4d7fb72727421fa3e17f8bf69f0677`](https://github.com/AlfredoLlaquet/FreeBSD15-VM-for-VirtualBox/releases/tag/freebsd-15.1-gnome-46054190246-1) | Passed | [`2b5618fc2b4b0e0141a9f34114c9aa5bea4d7fb72727421fa3e17f8bf69f0677`](https://github.com/AlfredoLlaquet/FreeBSD15-VM-for-VirtualBox/releases/tag/virtualbox-2026.12.14-gnome) |
| FreeBSD 15.1 with KDE Plasma | [`655d875de7e24fd70bacb71b715112f2dae03b3155d795cd15dfc506c5dc9b2f`](https://github.com/AlfredoLlaquet/FreeBSD15-VM-for-VirtualBox/releases/tag/freebsd-15.1-plasma-46053271573-1) | Passed | [`655d875de7e24fd70bacb71b715112f2dae03b3155d795cd15dfc506c5dc9b2f`](https://github.com/AlfredoLlaquet/FreeBSD15-VM-for-VirtualBox/releases/tag/virtualbox-2026.12.14-plasma) |
| FreeBSD 15.1 with cwm | [`aa6cd684fc1c7252bb84ab4a1a395c41bf626b4778c5506114a872b9fc79de1a`](https://github.com/AlfredoLlaquet/FreeBSD15-VM-for-VirtualBox/releases/tag/freebsd-15.1-cwm-46050044052-1) | Passed | [`aa6cd684fc1c7252bb84ab4a1a395c41bf626b4778c5506114a872b9fc79de1a`](https://github.com/AlfredoLlaquet/FreeBSD15-VM-for-VirtualBox/releases/tag/virtualbox-2026.12.14-cwm) |
| GhostBSD 26.3.R15.1p6 with MATE | [`3e199fa73fbc7b45fd046bfef379f6f93c1b65aac1f7e2da2c9768729e58c4f8`](https://github.com/AlfredoLlaquet/FreeBSD15-VM-for-VirtualBox/releases/tag/development-ghostbsd-46395902428-1) | Passed | [`3e199fa73fbc7b45fd046bfef379f6f93c1b65aac1f7e2da2c9768729e58c4f8`](https://github.com/AlfredoLlaquet/FreeBSD15-VM-for-VirtualBox/releases/tag/virtualbox-2026.12.14-ghostbsd) |
| NomadBSD 141R-20240711 with Xfce | [`accce49142c0e3ac7a536863c4eb235cfdc7134f4b2bf2b21539fd197ec0e8aa`](https://github.com/AlfredoLlaquet/FreeBSD15-VM-for-VirtualBox/releases/tag/development-nomadbsd-46393633023-1) | Passed | [`accce49142c0e3ac7a536863c4eb235cfdc7134f4b2bf2b21539fd197ec0e8aa`](https://github.com/AlfredoLlaquet/FreeBSD15-VM-for-VirtualBox/releases/tag/virtualbox-2026.12.14-nomadbsd) |
| helloSystem 0.8.1 (build 0H324) | [`971fe258982fefa02f0dcbf47e1c8fddef1c686e980d697784bb469c6c4eaf9c`](https://github.com/AlfredoLlaquet/FreeBSD15-VM-for-VirtualBox/releases/tag/development-hellosystem-46482003026-1) | Passed | [`971fe258982fefa02f0dcbf47e1c8fddef1c686e980d697784bb469c6c4eaf9c`](https://github.com/AlfredoLlaquet/FreeBSD15-VM-for-VirtualBox/releases/tag/virtualbox-2026.12.14-hellosystem) |

Two reviewers shared the same public download for FreeBSD KDE Plasma. Each checked the compressed parts and the extracted disk independently. One reviewer used 7-Zip, and the other used a separate ZIP reader.

## Publication on December 14, 2026

The [release checks](https://github.com/AlfredoLlaquet/FreeBSD15-VM-for-VirtualBox/actions/runs/49207212071) compared all 69 files with the approved downloads, including the 14 files that make up the seven ZIP archives. Their sizes and SHA-256 checksums matched. GitHub marked each published release as immutable. We then downloaded every ZIP without signing in and checked the six files inside each archive. All seven extracted disks matched the original checksums above.

The ZIPs retain the printed instructions from December 11. The [public guide](../README.md) has the current links and screenshots. The [release record](../collection/verified-releases.json) lists the size in bytes and SHA-256 checksum of every file in each release.
