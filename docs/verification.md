# Verification of the FreeBSD desktops for VirtualBox

The [download table](../README.md#choose-your-virtual-disk) lists the available disks and their hardware settings. For each disk, the SHA-256 checksum below identifies the extracted `.vdi` file before VirtualBox opens it. The [release record](../collection/verified-releases.json) gives the size in bytes and checksum of each compressed part, screenshot, and accompanying file.

## FreeBSD 15.2 and 14.5 with Xfce

On December 21, 2026, the [installation jobs](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/actions/runs/50874322211) checked the official FreeBSD images and installed Xfce on each disk. For each edition, the exporter compared the contents of the new VirtualBox disk with the configured guest disk. VirtualBox 7.2.22 then started a separate copy with 3072 MB of memory and two virtual processors.

The verifier checked the computer name, running kernel, and installed system programs on both boots. On the first boot it authenticated both accounts, signed in at the graphical prompt, checked the Xfce session, typed commands in a terminal, and fetched a file over HTTPS. On the second boot it checked that the sign-in screen returned. After shutdown it waited for VirtualBox to report **Powered Off**.

During the first FreeBSD 14.5 test, VirtualBox reported a device lock error while the verifier was reading the package list. The verifier started over with a fresh copy of the same disk. The complete test passed with the same settings.

We downloaded each trial ZIP without signing in to GitHub. Both archives contained the six expected files. The [publication jobs](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/actions/runs/50882627677) compared all 20 files with their approved copies and repeated the download and extraction checks on the two final releases. Each extracted disk had the same checksum as the unbooted original.

The edition names link to the public releases. The checksums link to the jobs that tested and packaged the disks.

| Edition | Computer name | Kernel and system programs | Xfce session manager | Disk SHA-256 |
| --- | --- | --- | --- | --- |
| [FreeBSD 15.2 with Xfce](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/releases/tag/virtualbox-2026.12.21-freebsd-15.2-xfce) | `fbsd-15-2-xfce` | `15.2-RELEASE` | `4.20.5` | [`15d0d2ece62feffd834d14a9ee316c3a01396ec5fcf620b1cc06238c945cad5c`](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/actions/runs/50876069934/job/157035192468) |
| [FreeBSD 14.5 with Xfce](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/releases/tag/virtualbox-2026.12.21-freebsd-14.5-xfce) | `fbsd-14-5-xfce` | `14.5-RELEASE-p5` | `4.20.4` | [`6b36c933de355e63f79d784b5013451552cc2e965c126615f9577f775a60807b`](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/actions/runs/50877468101/job/157040042194) |

The [download table check](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/actions/runs/50882627677/job/157062990065) confirmed that the sizes and download links for the nine editions matched GitHub’s release records. All 38 release links in the README worked without signing in.

## The original seven editions

On December 11, 2026, reviewers checked the [setup instructions](../README.md#create-your-virtual-machine) and the seven ZIP downloads available at the time. The following walkthrough covers the four FreeBSD 15.1 desktops, GhostBSD, NomadBSD, and helloSystem.

### VirtualBox settings

The setup walkthrough used Oracle VirtualBox 7.2.22 r175245 on Debian 13 for x86-64. The test computer ran Debian kernel 6.12.117 in QEMU using software emulation. Xvfb provided an X11 display for the English VirtualBox Manager.

For each edition, the reviewer created a new machine in the graphical interface, chose an existing test disk, clicked **Finish**, and moved the disk from IDE to SATA port 0. After the reviewer clicked **OK**, VirtualBox reported the expected operating system profile, base memory, processor count, firmware, USB tablet, USB controller, graphics controller, video memory, 3D setting, and network adapter. The walkthrough used empty example disks and left each machine powered off. The [separate desktop tests](../README.md#how-the-image-is-prepared-and-verified) started copies of the installed systems.

### Download checks

The reviewers downloaded every ZIP part from GitHub without signing in, checked each part against its published checksum, and calculated the SHA-256 checksum of every extracted virtual disk. Each ZIP contained its disk and five accompanying files. The instructions and disk information inside each ZIP matched the copies on its release page.

**All seven disks matched their originals.** The first checksum in each row links to the original release. The second links to the release with the ZIP archive. Both checksums identify the extracted virtual disk (`.vdi`). To check the compressed files themselves, follow [Did the whole download arrive?](../README.md#did-the-whole-download-arrive).

| Edition | Original disk SHA-256 | Settings walkthrough | Disk SHA-256 after extraction from the ZIP |
| --- | --- | --- | --- |
| FreeBSD 15.1 with Xfce | [`8b768da4a64c6c3213d65c9803de813aff10e126b30ab4553c8413f3d164a3e5`](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/releases/tag/freebsd-15.1-xfce-46054179766-1) | Passed | [`8b768da4a64c6c3213d65c9803de813aff10e126b30ab4553c8413f3d164a3e5`](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/releases/tag/virtualbox-2026.12.14-xfce) |
| FreeBSD 15.1 with GNOME | [`2b5618fc2b4b0e0141a9f34114c9aa5bea4d7fb72727421fa3e17f8bf69f0677`](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/releases/tag/freebsd-15.1-gnome-46054190246-1) | Passed | [`2b5618fc2b4b0e0141a9f34114c9aa5bea4d7fb72727421fa3e17f8bf69f0677`](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/releases/tag/virtualbox-2026.12.14-gnome) |
| FreeBSD 15.1 with KDE Plasma | [`655d875de7e24fd70bacb71b715112f2dae03b3155d795cd15dfc506c5dc9b2f`](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/releases/tag/freebsd-15.1-plasma-46053271573-1) | Passed | [`655d875de7e24fd70bacb71b715112f2dae03b3155d795cd15dfc506c5dc9b2f`](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/releases/tag/virtualbox-2026.12.14-plasma) |
| FreeBSD 15.1 with cwm | [`aa6cd684fc1c7252bb84ab4a1a395c41bf626b4778c5506114a872b9fc79de1a`](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/releases/tag/freebsd-15.1-cwm-46050044052-1) | Passed | [`aa6cd684fc1c7252bb84ab4a1a395c41bf626b4778c5506114a872b9fc79de1a`](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/releases/tag/virtualbox-2026.12.14-cwm) |
| GhostBSD 26.3.R15.1p6 with MATE | [`3e199fa73fbc7b45fd046bfef379f6f93c1b65aac1f7e2da2c9768729e58c4f8`](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/releases/tag/development-ghostbsd-46395902428-1) | Passed | [`3e199fa73fbc7b45fd046bfef379f6f93c1b65aac1f7e2da2c9768729e58c4f8`](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/releases/tag/virtualbox-2026.12.14-ghostbsd) |
| NomadBSD 141R-20240711 with Xfce | [`accce49142c0e3ac7a536863c4eb235cfdc7134f4b2bf2b21539fd197ec0e8aa`](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/releases/tag/development-nomadbsd-46393633023-1) | Passed | [`accce49142c0e3ac7a536863c4eb235cfdc7134f4b2bf2b21539fd197ec0e8aa`](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/releases/tag/virtualbox-2026.12.14-nomadbsd) |
| helloSystem 0.8.1 (build 0H324) | [`971fe258982fefa02f0dcbf47e1c8fddef1c686e980d697784bb469c6c4eaf9c`](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/releases/tag/development-hellosystem-46482003026-1) | Passed | [`971fe258982fefa02f0dcbf47e1c8fddef1c686e980d697784bb469c6c4eaf9c`](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/releases/tag/virtualbox-2026.12.14-hellosystem) |

Two reviewers shared the same public download for FreeBSD KDE Plasma. Each checked the compressed parts and the extracted disk independently. One reviewer used 7-Zip, and the other used a separate ZIP reader.

### Publication on December 14, 2026

The [release checks](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/actions/runs/49207212071) compared all 69 files with the approved downloads, including the 14 files that make up the seven ZIP archives. Their sizes and SHA-256 checksums matched. GitHub marked each published release as immutable. We then downloaded every ZIP without signing in and checked the six files inside each archive. All seven extracted disks matched the original checksums above.

The seven ZIPs retain the printed instructions from December 11. The [public guide](../README.md) has the current links and screenshots.
