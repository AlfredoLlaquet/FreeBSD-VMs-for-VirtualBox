# FreeBSD desktops for VirtualBox

Created and directed by **Alfredo Llaquet-Alsina**. Implemented by **ChatGPT**.

Compare three versions of FreeBSD with the same desktop, Xfce, or try four different desktops on FreeBSD 15.1. You can also explore GhostBSD, NomadBSD, and helloSystem with the desktop each project supplies.

Each download contains a virtual hard disk with the operating system and desktop already installed.

**Also in this collection** · [Other BSD desktops](https://github.com/AlfredoLlaquet/OtherBSD-VM-for-VirtualBox) · [OpenBSD 8 desktops](https://github.com/AlfredoLlaquet/OpenBSD8-VM-for-VirtualBox)

## Contents

- [Choose your virtual disk](#choose-your-virtual-disk)
- [Download and extract your virtual disk](#download-and-extract-your-virtual-disk)
- [Create your virtual machine](#create-your-virtual-machine)
- [Configure your virtual machine](#configure-your-virtual-machine)
- [Start your virtual machine](#start-your-virtual-machine)
- [Sign in and change your passwords](#sign-in-and-change-your-passwords)
- [Using your edition](#using-your-edition)
  - [FreeBSD with Xfce](#freebsd-with-xfce)
  - [GNOME](#gnome)
  - [KDE Plasma](#kde-plasma)
  - [cwm](#cwm)
  - [GhostBSD](#ghostbsd)
  - [NomadBSD](#nomadbsd)
  - [helloSystem](#hellosystem)
- [Shut down your virtual machine](#shut-down-your-virtual-machine)
- [Troubleshooting](#troubleshooting)
- [About the Author](#about-the-author)
- [Nerd Section](#nerd-section)
  - [How the image is prepared and verified](#how-the-image-is-prepared-and-verified)
    - [Turning a cloud disk into a desktop disk](#turning-a-cloud-disk-into-a-desktop-disk)
    - [From the package checkpoint to a portable VDI](#from-the-package-checkpoint-to-a-portable-vdi)
    - [A login test with a keyboard, a screen, and a witness](#a-login-test-with-a-keyboard-a-screen-and-a-witness)
  - [How the three distributions supply their desktops](#how-the-three-distributions-supply-their-desktops)
    - [GhostBSD and the ZFS snapshot](#ghostbsd-and-the-zfs-snapshot)
    - [NomadBSD and the space after the last partition](#nomadbsd-and-the-space-after-the-last-partition)
    - [helloSystem and the live installer](#hellosystem-and-the-live-installer)
  - [Why the download, the extracted file and the virtual disk have different sizes](#why-the-download-the-extracted-file-and-the-virtual-disk-have-different-sizes)
  - [Why GNOME and Plasma take different routes to the screen](#why-gnome-and-plasma-take-different-routes-to-the-screen)
  - [Following a keystroke through the cwm edition](#following-a-keystroke-through-the-cwm-edition)
  - [What the guest can see of its host](#what-the-guest-can-see-of-its-host)
  - [Reading the release evidence and checking a download](#reading-the-release-evidence-and-checking-a-download)
    - [Did the whole download arrive?](#did-the-whole-download-arrive)
    - [How a new guide reaches an existing disk](#how-a-new-guide-reaches-an-existing-disk)
    - [How we publish and check each release](#how-we-publish-and-check-each-release)
  - [License](#license)

## Choose your virtual disk

You’ll need [VirtualBox](https://www.virtualbox.org/wiki/Downloads) on a 64-bit Intel or AMD computer. These disks cannot run in VirtualBox on an Apple silicon Mac or an Arm-based Windows PC. The instructions below use the English menus in VirtualBox 7.2.22. The RAM and processor settings are for one running machine.

[NomadBSD](#nomadbsd) and [helloSystem](#hellosystem) use older FreeBSD versions that the FreeBSD Project no longer supports.

| Edition | Desktop | RAM (MB) | Processors | Download size | Download |
| --- | --- | ---: | ---: | ---: | --- |
| FreeBSD 15.2 Xfce | Xfce with the Applications menu and Thunar file manager | 3072 | 2 | 3.48 GB | [.z01](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/releases/download/virtualbox-2026.12.21-freebsd-15.2-xfce/FreeBSD-15.2-Xfce-amd64.z01) · [ZIP](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/releases/download/virtualbox-2026.12.21-freebsd-15.2-xfce/FreeBSD-15.2-Xfce-amd64.zip) |
| FreeBSD 15.1 Xfce | Xfce with the Applications menu and Thunar file manager | 3072 | 2 | 3.59 GB | [.z01](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/releases/download/virtualbox-2026.12.14-xfce/FreeBSD-15.1-Xfce-amd64.z01) · [ZIP](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/releases/download/virtualbox-2026.12.14-xfce/FreeBSD-15.1-Xfce-amd64.zip) |
| FreeBSD 14.5 Xfce | Xfce with the Applications menu and Thunar file manager | 3072 | 2 | 4.20 GB | [.z01](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/releases/download/virtualbox-2026.12.21-freebsd-14.5-xfce/FreeBSD-14.5-Xfce-amd64.z01) · [ZIP](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/releases/download/virtualbox-2026.12.21-freebsd-14.5-xfce/FreeBSD-14.5-Xfce-amd64.zip) |
| FreeBSD 15.1 GNOME | GNOME with the Activities overview and Files | 6144 | 2 | 3.91 GB | [.z01](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/releases/download/virtualbox-2026.12.14-gnome/FreeBSD-15.1-GNOME-amd64.z01) · [ZIP](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/releases/download/virtualbox-2026.12.14-gnome/FreeBSD-15.1-GNOME-amd64.zip) |
| FreeBSD 15.1 KDE Plasma | Plasma with the Dolphin file manager and Konsole terminal | 6144 | 1 | 6.38 GB | [.z01](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/releases/download/virtualbox-2026.12.14-plasma/FreeBSD-15.1-Plasma-amd64.z01) · [.z02](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/releases/download/virtualbox-2026.12.14-plasma/FreeBSD-15.1-Plasma-amd64.z02) · [ZIP](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/releases/download/virtualbox-2026.12.14-plasma/FreeBSD-15.1-Plasma-amd64.zip) |
| FreeBSD 15.1 cwm | A keyboard-driven desktop with a panel and an on-screen system monitor | 3072 | 2 | 3.70 GB | [.z01](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/releases/download/virtualbox-2026.12.14-cwm/FreeBSD-15.1-cwm-amd64.z01) · [ZIP](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/releases/download/virtualbox-2026.12.14-cwm/FreeBSD-15.1-cwm-amd64.zip) |
| GhostBSD 26.3 | MATE with Caja and GhostBSD’s update tools | 8192 | 2 | 2.81 GB | [.z01](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/releases/download/virtualbox-2026.12.14-ghostbsd/GhostBSD-26.3.R15.1p6-MATE-amd64.z01) · [ZIP](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/releases/download/virtualbox-2026.12.14-ghostbsd/GhostBSD-26.3.R15.1p6-MATE-amd64.zip) |
| NomadBSD 141R-20240711 | Xfce with a separate partition for your files | 4096 | 1 | 3.27 GB | [.z01](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/releases/download/virtualbox-2026.12.14-nomadbsd/NomadBSD-141R-20240711-Xfce-amd64.z01) · [ZIP](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/releases/download/virtualbox-2026.12.14-nomadbsd/NomadBSD-141R-20240711-Xfce-amd64.zip) |
| helloSystem 0.8.1 | Filer with a menu bar along the top of the screen | 4096 | 2 | 1.25 GB | [ZIP](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/releases/download/virtualbox-2026.12.14-hellosystem/helloSystem-0.8.1-0H324-amd64.zip) |

## Download and extract your virtual disk

1. Choose one edition in the table. Allow room on your computer for both the download and the extracted disk. You can find the extracted disk size under [Using your edition](#using-your-edition).
2. Download **every file in that row** and save them in the same folder. A small archive consists of one `.zip` file. A larger archive also has numbered parts ending in `.z01`, `.z02`, and so on.
3. **Give each edition its own permanent folder.** The disks have distinct names, but extracting two editions into the same folder can overwrite the instructions and checksums from the first.
4. Open the file ending in **`.zip`**. For an archive with numbered parts, use an archive manager that supports split ZIP files, such as [7-Zip](https://www.7-zip.org/). Choose **Extract** and select the permanent folder you chose for that edition.
5. Find the file ending in **`.vdi`** among the six extracted files. That is your virtual hard disk. For example, the FreeBSD 15.1 disk with Xfce is named `FreeBSD-15.1-Xfce-amd64.vdi`. Leave the disk in that folder once you attach it to VirtualBox.

On a **FreeBSD host**, you can extract any edition from a terminal. If you don’t have 7-Zip, install it as root with `pkg install 7-zip`. Save all the parts of one edition in its permanent folder and open a terminal there. For FreeBSD 15.1 with Xfce, run `7zz x FreeBSD-15.1-Xfce-amd64.zip`. For a different edition, use the name of its file ending in `.zip`.

The accompanying `START-HERE.txt` gives the settings for your edition. Some older copies of that guide link to instructions that were still being tested. Use this page for the current instructions and screenshots.

You can [check the download and the extracted disk](#did-the-whole-download-arrive) **before adding the disk to VirtualBox**. Once you add the disk, VirtualBox can change its contents.

## Create your virtual machine

1. Open **VirtualBox Manager**. Click **Home**, then **Preferences**. Select **Expert** and click **OK**. Expert mode lets you choose an existing disk when you create the machine.
2. On the **Home** toolbar, click **New**. The window that opens has sections you can expand.
3. Under **Virtual machine name and operating system**, enter a **VM Name** that includes the system version and desktop, such as **FreeBSD 15.1 with Xfce**. Leave **ISO Image** empty. The disk you extracted already contains the operating system.
4. Choose **BSD** for **OS**, **FreeBSD** for **OS Distribution** and **FreeBSD (64-bit)** for **OS Version**.
5. Expand **Specify virtual hardware**. In **Base Memory**, enter the RAM value from your edition’s row above. In **Number of CPUs**, enter the processor count from the same row.
6. Leave **Use EFI** unchecked.
7. Expand **Specify virtual hard disk**. Select **Use an Existing Virtual Hard Disk File**.
8. Click the **folder button** beside the disk list. In the **Hard Disk Selector** window, click **Add**.
9. Browse to the permanent folder you chose during extraction. Select the **`.vdi`** file and click **Open**.
10. Back in the **Hard Disk Selector**, select that disk and click **Choose**.
11. **Click Finish.** Your new machine appears in VirtualBox Manager. Leave the machine powered off while you set up its hardware.

The example shows the FreeBSD 15.1 disk with Xfce selected. **Finish** is in the lower right corner.

![VirtualBox with FreeBSD-15.1-Xfce-amd64.vdi selected and Finish visible](docs/virtualbox/choose-existing-disk.png)

## Configure your virtual machine

1. Select the machine you just created. Click **Settings** and open **Storage**.
2. Look at the **Devices** list. If the disk is under **Controller: IDE** and there is no SATA controller, click **Add controller**, the leftmost icon below the list. Choose **AHCI (SATA)**.
3. Click the **`.vdi`** under **Controller: IDE** and drag it onto **Controller: AHCI**. Leave the empty optical drive on IDE. If the disk is already on the SATA controller, leave it there.
4. Click the disk in its new location. On the right, **Hard Disk** should show **SATA Port 0**.
5. Open **USB**. Check **Enable USB Controller** and select **USB 1.1 (OHCI) Controller**.
6. Open **System → Motherboard**. Choose **USB Tablet** for **Pointing Device** and check **I/O APIC**. Leave **UEFI** unchecked.
7. Open **Display → Screen**. Select **VMSVGA** for **Graphics Controller**. Set **Video Memory** to **128 MB**. Leave **3D Acceleration** unchecked.
8. Open **Network → Adapter 1**. Check **Enable Network Adapter**. Choose **NAT** in the **Attached to** list and **Intel PRO/1000 MT Desktop (82540EM)** for **Adapter Type**. Check **Virtual Cable Connected**.
9. **Click OK** to save the settings and return to VirtualBox Manager.

Here is the storage setup for FreeBSD 15.1 with Xfce. The disk is under **Controller: AHCI**, and the field on the right shows **SATA Port 0**.

![FreeBSD-15.1-Xfce-amd64.vdi attached to SATA Port 0](docs/virtualbox/disk-on-sata-port-0.png)

## Start your virtual machine

Select your machine in VirtualBox Manager and **click Start**. A new window shows the system starting up. Wait for the desktop or sign-in screen. Click inside the window before typing.

## Sign in and change your passwords

| Edition | What happens when you start the machine |
| --- | --- |
| All six FreeBSD editions | At the sign-in screen, enter `desktop` and press **Enter**. Type `OpenSesame` and press **Enter** again. |
| GhostBSD | GhostBSD signs you in as `desktop`. When the mountain wallpaper appears, you’ll see **Applications**, **Places** and **System** in the upper left. |
| NomadBSD | NomadBSD signs you in as `nomad`. The desktop has a black background, a panel along the top and a row of application icons at the bottom. |
| helloSystem | helloSystem signs you in as `desktop`. You’ll see a menu bar across the top and **Trash** in the lower right. No window needs to be open. |

If GhostBSD, NomadBSD or helloSystem asks you to sign in, enter the username in the table and your password. The initial password is `OpenSesame`.

**Both initial passwords are public.** Change them before you let anyone connect to the machine over a network. First, open a terminal inside the virtual machine.

| Edition | How to open a terminal |
| --- | --- |
| FreeBSD with Xfce or GNOME | Press **Alt+F2**, type `xterm` and press **Enter**. |
| FreeBSD 15.1 with KDE Plasma | Press **Alt+Space**, type `Konsole` and press **Enter**. |
| FreeBSD 15.1 with cwm | Press **Super+Enter**. Super is the Windows key on a PC keyboard or the Command key on a Mac keyboard. |
| GhostBSD or NomadBSD | Press **Ctrl+Alt+T**. |
| helloSystem | Click the desktop to activate Filer, then press **left Alt+T** on a PC keyboard. |

In the terminal, press **Enter** after each command or password. When you type a password, the terminal shows no characters. The initial keyboard layout is US English.

1. Type `passwd` to change your own password. If asked for the current password, enter `OpenSesame`. Enter your new password twice.
2. Type `su -` to switch to the administrator account, `root`. Enter the initial administrator password, `CheckOut_TheCrumbs.org`.
3. Type `passwd` again. Enter the new administrator password twice.
4. Type `exit` to return to your everyday account.

## Using your edition

Click inside the virtual machine before using a keyboard shortcut. **Super** is the Windows key on a PC keyboard or the Command key on a Mac keyboard.

### FreeBSD with Xfce

Open **Applications** on the panel to find a program. To start a terminal, press **Alt+F2**, type `xterm` and press **Enter**. Use **Thunar** to browse your files.

To see which FreeBSD release is installed, type `freebsd-version -u` in the terminal and press **Enter**. The table shows the Xfce session manager version and the space each disk takes up on your computer just after extraction.

| FreeBSD 15.2 | FreeBSD 15.1 | FreeBSD 14.5 |
| :---: | :---: | :---: |
| ![Xfce on FreeBSD 15.2](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/releases/download/virtualbox-2026.12.21-freebsd-15.2-xfce/desktop.png) | ![Xfce on FreeBSD 15.1](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/releases/download/virtualbox-2026.12.14-xfce/desktop.png) | ![Xfce on FreeBSD 14.5](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/releases/download/virtualbox-2026.12.21-freebsd-14.5-xfce/desktop.png) |
| Xfce Session `4.20.5` | Xfce Session `4.20.4` | Xfce Session `4.20.4` |
| **9.98 GB** | **10.1 GB** | **10.9 GB** |
| [Release files and verification report](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/releases/tag/virtualbox-2026.12.21-freebsd-15.2-xfce) | [Release files and verification report](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/releases/tag/virtualbox-2026.12.14-xfce) | [Release files and verification report](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/releases/tag/virtualbox-2026.12.21-freebsd-14.5-xfce) |

### GNOME

Press **Super** to open the Activities overview. Start typing the name of a program and click its icon. Search for `xterm` to open a terminal or **Files** to browse your home folder.

**If the lock screen keeps asking for your password**, you can prevent the screen from going blank when the machine sits idle. After signing in, open **Settings → Power** and set **Screen Blank** to **Never**.

This edition uses GNOME Shell `47.10`. The extracted disk takes up **10.9 GB** on your computer. [Release files and verification report](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/releases/tag/virtualbox-2026.12.14-gnome)

![FreeBSD with GNOME running in VirtualBox](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/releases/download/virtualbox-2026.12.14-gnome/desktop.png)

### KDE Plasma

Open the application launcher on the panel or press **Alt+Space** and type the name of a program. **Dolphin** is the file manager, **Konsole** is the terminal, and **System Settings** lets you change the appearance of the desktop.

This edition uses Plasma Workspace `6.7.5_1`. The extracted disk takes up **15.0 GB** on your computer. [Release files and verification report](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/releases/tag/virtualbox-2026.12.14-plasma)

![FreeBSD with KDE Plasma running in VirtualBox](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/releases/download/virtualbox-2026.12.14-plasma/desktop.png)

### cwm

Press **Super+P**, type the name of a program and press **Enter**. The bottom panel shows open windows, notifications and the clock. Conky displays processor, memory and disk usage. A thin gold border tells you which window will receive your keystrokes.

| Shortcut | What it does |
| --- | --- |
| **Super+F1** | Show the keyboard guide. |
| **Super+Enter** | Open an xterm terminal. |
| **Super+T** | Start a tmux session or return to the one you left running. |
| **Super+E** | Open the PCManFM-Qt file manager. |
| **Super+M** | Open the Midnight Commander file manager in a terminal. |
| **Super+B** | Open Firefox. |
| **Super+L** | Lock the screen. To unlock it, press **Space**, type your password and press **Enter**. |
| **Print Screen** | Save a screenshot in `~/Pictures/Screenshots`. |
| **Alt+Tab** | Switch to the next window. Hold **Shift** to go back. |
| **Super+F** | Enter or leave full screen. |
| **Super+W** | Close the active window. |
| **Super+1** through **Super+4** | Switch to the corresponding workspace. |
| **Super+Shift+1** through **Super+Shift+4** | Move the active window to the corresponding workspace. |
| **Super+Shift+Q** | Sign out and return to the login screen. |

This edition uses cwm `7.9`. The extracted disk takes up **10.0 GB** on your computer. [Release files and verification report](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/releases/tag/virtualbox-2026.12.14-cwm)

![FreeBSD with cwm running in VirtualBox](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/releases/download/virtualbox-2026.12.14-cwm/desktop.png)

### GhostBSD

Open **Applications** on the MATE panel to find a program. **Places → Home Folder** opens Caja, the file manager. Press **Ctrl+Alt+T** to open a terminal. Use **Software Station** to find applications and **Update Station** to check for system updates.

[GhostBSD](https://www.ghostbsd.org/) `26.3.R15.1p6` uses FreeBSD `15.1-RELEASE-p6`. The extracted disk takes up **3.63 GB** on your computer. [Release files and verification report](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/releases/tag/virtualbox-2026.12.14-ghostbsd)

![GhostBSD with MATE running in VirtualBox](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/releases/download/virtualbox-2026.12.14-ghostbsd/desktop.png)

### NomadBSD

Press **Super+E** to open the file manager or **Ctrl+Alt+T** to open a terminal. Save your documents in your home folder. The first time you restart the machine, they will still be there. The [NomadBSD setup program](https://nomadbsd.org/handbook/handbook.html) has already set aside space for them.

NomadBSD `141R-20240711` uses FreeBSD `14.1-RELEASE-p2`. The FreeBSD Project [ended support for 14.1](https://www.freebsd.org/security/unsupported/) on March 31, 2025. The extracted disk takes up **5.25 GB** on your computer. [Release files and verification report](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/releases/tag/virtualbox-2026.12.14-nomadbsd)

![NomadBSD with Xfce running in VirtualBox](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/releases/download/virtualbox-2026.12.14-nomadbsd/desktop.png)

### helloSystem

The menu bar at the top of the screen changes with the active application. Open your home folder in **Filer**. On a PC keyboard, press **left Alt+T** in Filer to open QTerminal. You can also double-click **QTerminal** in `/Applications/Utilities`. The [helloSystem user guide](https://hellosystem.github.io/docs/user/getting-started.html) explains the desktop’s keyboard shortcuts.

Build `0H324` of helloSystem `0.8.1` uses FreeBSD `13.1-RELEASE`. The FreeBSD Project [ended support for 13.1](https://www.freebsd.org/security/unsupported/) on July 31, 2023. The extracted disk takes up **1.82 GB** on your computer. [Release files and verification report](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/releases/tag/virtualbox-2026.12.14-hellosystem)

![helloSystem with Filer and the global menu bar running in VirtualBox](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/releases/download/virtualbox-2026.12.14-hellosystem/desktop.png)

## Shut down your virtual machine

Save your work. If the desktop offers **Shut Down** or **Power Off**, choose that option. You can also shut down any edition from a terminal.

1. Type `su -` and press **Enter**.
2. Enter the `root` password and press **Enter**.
3. Type `shutdown -p now` and press **Enter**.

Wait until VirtualBox Manager shows **Powered Off** before you copy the disk or change the machine’s settings. To use the desktop again, select the machine and click **Start**. Your files and settings are on the virtual disk.

## Troubleshooting

| Symptom | What to check |
| --- | --- |
| The archive manager asks for another part. | Check that every numbered part and the final `.zip` file are in the same folder and still have their original names. Open the `.zip` file in an archive manager that supports split ZIP files. |
| VirtualBox reports that it cannot find a bootable disk, or an installer starts. | With the machine off, open **Settings → Storage**. Attach the extracted `.vdi` to the SATA controller on port 0 and empty the optical drive. In **System → Motherboard**, leave **UEFI** unchecked. |
| The machine seems to have stopped during startup. | In the virtual machine window, open **Machine**. If **Pause** is checked, click it to resume. Repeat if the machine pauses again. |
| GhostBSD displays **Starting xconfig**. | Give GhostBSD time to identify the virtual graphics hardware on its first boot. The MATE panel appears once the check finishes. |
| The screen stays black or the desktop never appears. | With the machine off, check your edition’s memory and processor count. In **Settings → Display → Screen**, check the graphics controller, set video memory to **128 MB** and turn off **3D Acceleration**. |
| You cannot move the pointer outside the machine. | Press the **Host** key shown at the bottom of the window. When the machine is off, select **USB Tablet** as the pointing device in **Settings → System → Motherboard**. |
| The password is rejected. | Check the account name and capitalization. The initial keyboard layout is US English. The initial `root` password contains both an underscore and a period. |
| You cannot reach the network. | Check that **Adapter 1** is enabled in **Settings → Network**. Select **NAT** and **Intel PRO/1000 MT Desktop (82540EM)**, then check **Virtual Cable Connected**. |
| VirtualBox says the disk has the same identifier (UUID) as another disk. | VirtualBox already knows about a copy of that disk. To make an independent copy, select the original machine in VirtualBox Manager and choose **Clone**. |

## About the Author

Alfredo Llaquet-Alsina is a BSD enthusiast and a writer. His literary work is freely available at [www.TheCrumbs.org](https://www.thecrumbs.org/).

## Nerd Section

The [verification record](docs/verification.md) identifies the disks by their checksums. It also documents how we tested the setup instructions in VirtualBox Manager and checked the downloads separately.

### How the image is prepared and verified

Each of the six FreeBSD editions starts with an official disk image for the selected release. The build increases the disk’s capacity, installs the desktop, and sets up the graphical sign-in screen. The tests that follow explain two otherwise curious choices for Plasma. We used an older set of packages and recommend a single virtual processor.

#### Turning a cloud disk into a desktop disk

The [edition settings](editions/freebsd.py) pair each FreeBSD release with its own disk image and SHA-256 checksum. All three FreeBSD disks with Xfce use the same [package script](guest/packages.sh). Each starts with a different release of FreeBSD. For example, the 15.1 editions start with `FreeBSD-15.1-RELEASE-amd64-BASIC-CLOUDINIT-ufs.qcow2.xz`. The name identifies the processor architecture, first-boot configuration, Unix File System (UFS), QEMU’s copy-on-write disk format (QCOW2), and XZ compression.

The [preparation script](editions/checkpoint.py) downloads the chosen image over HTTPS and checks the **compressed file** against the recorded checksum before decompressing it. A different file with the same name would fail the check. FreeBSD publishes the images and checksums in separate directories for [15.2](https://download.freebsd.org/releases/VM-IMAGES/15.2-RELEASE/amd64/Latest/), [15.1](https://download.freebsd.org/releases/VM-IMAGES/15.1-RELEASE/amd64/Latest/), and [14.5](https://download.freebsd.org/releases/VM-IMAGES/14.5-RELEASE/amd64/Latest/).

QEMU’s disk utility then increases the disk’s virtual capacity to 48 GiB. This changes how many sectors the virtual controller can address. The filesystem has a separate idea of its own boundaries. During the first boot, FreeBSD’s `growfs` service makes the extra space usable inside the guest. Increasing the capacity from outside and growing the filesystem from inside are two distinct operations. You can see their results at either end of the process in the release’s `IMAGE-INFO.txt` and `verification.txt`.

To pass instructions into the guest, the build attaches a tiny, temporary virtual CD labeled `cidata`. On it, `meta-data` supplies an instance identifier and hostname, and `user-data` contains the shell script for the chosen edition. FreeBSD’s first-boot utility, `nuageinit`, reads this **NoCloud** seed during startup. QEMU runs on the Ubuntu build host. The package commands on the seed execute inside FreeBSD, where the guest’s own tools choose and install their dependencies. All the “cloud” involved fits on a virtual CD attached to one machine. [FreeBSD’s account of nuageinit](https://www.freebsd.org/status/report-2025-07-2025-09/nuageinit/)

The timing of that first shutdown matters. Here the package script powers the guest off from inside its own first-boot script. If the normal end-of-boot cleanup has yet to run, a leftover `/firstboot` marker and cached instructions can tell the next boot to do the job again. The builder disables the one-time services and clears the marker and cached commands. The export step also supplies a harmless final seed to handle checkpoints made before that cleanup was added. The release goes out as an ordinary bootable disk. Its next owner can start it with an empty optical drive. [First-boot cleanup and export](editions/export.py)

#### From the package checkpoint to a portable VDI

After installing the packages, the builder saves the powered-off disk as a **checkpoint**. Each checkpoint belongs to one combination of operating system version and desktop. The [retrieval script](editions/get-checkpoint.sh) can therefore distinguish FreeBSD 14.5 with Xfce from FreeBSD 15.2 with Xfce, even if the same run prepared both disks.

To configure a desktop, the exporter opens a new QCOW2 overlay backed by that checkpoint. The overlay records the blocks written during configuration and gets the rest from its backing disk. It can therefore change the greeter, enable services, and install user settings without repeating the package installation. For this stage a temporary HTTP server on the build host supplies the configuration files to the guest. The settings themselves are installed on the disk.

Provisioning selects the video console for the next boot and sets up the graphical session. It removes the build machine’s SSH host keys, DHCP leases, and generated machine identifiers. A published image is meant to be copied. Each installed copy should generate its own SSH server identity even though it started from the same download. The exporter requests a clean shutdown over the existing connection and waits for QEMU to exit before reading the disk for conversion. [Guest provisioning](guest/provision.sh)

`qemu-img convert` reads the configured overlay together with its backing disk and produces one standalone VirtualBox Disk Image (VDI) for VirtualBox. Then `qemu-img compare` checks whether both representations return the same data at the same virtual disk addresses. This matters because the first sectors contain the partition table and boot code just as surely as later sectors contain the desktop. The files have different headers and allocation tables by design. Once the comparison passes, a SHA-256 hash records the exact bytes of the VDI that the project intends to publish. [QEMU disk image tools](https://www.qemu.org/docs/master/tools/qemu-img.html) · [Checking the downloaded VDI](#reading-the-release-evidence-and-checking-a-download)

#### A login test with a keyboard, a screen, and a witness

The exported disk now meets **VirtualBox 7.2.22**. The verifier gives it an independent, byte-for-byte copy of the VDI. Registering a disk can change its header, and a normal boot writes logs and generates fresh keys. Keeping a separate release copy lets the project check the original hash again after all that activity. VirtualBox provides a virtual keyboard and monitor. A temporary SSH connection through a host-loopback port gives the verifier a way to inspect the same guest from another direction. [VirtualBox machine definition](editions/vbox.py) · [Desktop verifier](editions/check.py)

A working Xfce desktop alone cannot tell us whether we built the right disk. The [guest check](editions/remote.py) runs `hostname -s` and `freebsd-version -ru` inside the machine before graphical sign-in and again after the restart. It checks the computer name, the running kernel, and the installed system programs against the edition we requested. The kernel and system programs may have different patch numbers, but both must belong to the requested FreeBSD release.

The [FreeBSD 15.2 test](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/actions/runs/50876069934) found `15.2-RELEASE` on both boots. The [FreeBSD 14.5 test](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/actions/runs/50877468101) found `14.5-RELEASE-p5`. The `p5` means that the system had reached patch level 5. On each disk, the running kernel and the installed system programs reported the same version. The [verification record](docs/verification.md) lists the computer names and disk checksums.

On GNOME the greeter has a running `gnome-shell` of its own. Counting that process as a successful login would be like counting the usher as the audience. The verifier waits for the greeter to paint the screen, types the account name, recognizes the password prompt, and enters the password through the virtual keyboard. After login it requires a shell process **owned by the desktop user**. On Plasma it looks for both `kwin_x11` and `plasmashell`, then inspects X11 windows for the panel. For Xfce, the verifier checks that the signed-in user owns the session manager, window manager, panel, and desktop process.

The verifier then opens an xterm in the live graphical session. On GNOME and Plasma, a temporary autostart entry in the test copy gives it access to the same display and session environment as a program launched at login. It types `tty` and `id -un` into the terminal and reads the saved output through SSH. The first Plasma test returned `/dev/pts/2` and `desktop`. That pseudo-terminal is the connection between xterm and the shell that received the keystrokes. Its number can change. A screenshot alone could never tell you which account received the input.

The full test also authenticates through `su`, checks the address on `em0` and its default route, and fetches FreeBSD’s checksum list over HTTPS. Finally it requests a reboot, waits for a different `kern.boottime`, and checks for the greeter a second time. After the restart, the verifier asks FreeBSD to shut down and waits for VirtualBox to report **Powered Off**. The cwm edition gets two extra exercises. Its keyboard shortcuts must open and close the file manager, and the desktop password must successfully unlock the screen. The release screenshots and `verification.txt` record different parts of this journey. [Example Plasma test report](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/releases/download/virtualbox-2026.12.14-plasma/verification.txt)

### How the three distributions supply their desktops

GhostBSD supplies its own package repositories and update tools along with the MATE desktop. NomadBSD organizes its desktop and its space for personal files around a portable disk. helloSystem packages Filer, its menu bar, and its window manager with its own installer. To preserve those choices, each build starts with the named project’s amd64 release. The downloader checks the complete upstream file against a pinned SHA-256 before the first guest command runs. [Media and digests](editions/distributions/media.py)

#### GhostBSD and the ZFS snapshot

The GhostBSD ISO carries its installed files in `/data/system.img`. This is a **ZFS send stream**. It describes a filesystem snapshot. The builder boots a disposable FreeBSD helper, attaches the ISO read-only, and creates a GPT on a separate blank 48 GiB disk. It receives the stream into `ghostroot/ROOT/default` and sets the pool’s `bootfs` to that dataset. GhostBSD’s own `pmbr` and `gptzfsboot` go onto the target so VirtualBox’s legacy BIOS can start it with the optical drive empty. [Guest installation script](editions/distributions/ghostbsd.sh) · [GhostBSD live-media builder](https://github.com/ghostbsd/ghostbsd-build)

The snapshot contains a live-media account and installer settings. The builder removes those, creates the everyday account from the guest’s skeleton, and configures LightDM to open MATE. On the installed disk, `zpool get bootfs ghostroot` identifies the boot environment, `df -h /` shows the mounted root, and `cat /etc/version` reports the GhostBSD release. GhostBSD’s first boot runs its native `xconfig` hardware detector before LightDM. During verification, the guest showed `ghostroot/ROOT/default` mounted on `/`, with 46G in total, 2.7G used, and 43G available. Both the original boot and the reboot opened a MATE terminal as `desktop`. [Two-boot test](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/actions/runs/46395902428/job/141769714240)

#### NomadBSD and the space after the last partition

NomadBSD supplies a raw disk image compressed with LZMA. The build checks both published digests, one for the download and one for the decompressed image. It copies those sectors into a writable build disk, compares them, then increases the disk’s virtual capacity to 48 GiB. Changing that capacity **before setup** matters. NomadBSD’s first-run program creates its writable data partition from the space it finds after the original partitions. [NomadBSD’s VirtualBox instructions](https://nomadbsd.org/handbook/handbook.html) · [Image conversion](editions/distributions/build.py)

The helper places a one-time script on the writable `nomadroot` filesystem. NomadBSD itself boots and runs the backend used by its setup wizard. The installer mounted `/dev/label/nomaddata` on `/data`. The backend fills the home directory with Xfce’s defaults and configures the keyboard and login. The script removes itself before powering off. In the running guest, `df -h / /data` shows why free space on the 3.9 GiB system partition can look scarce while the larger data partition still has room for your files. [NomadBSD build settings](editions/distributions/nomadbsd.sh) · [Upstream setup backend at this release](https://github.com/nomadbsd/NomadBSD/tree/20240711/src/nomadbsd-setup-gui/backend)

#### helloSystem and the live installer

The stable 0.8.1 ISO contains both a bootable live system and the files for an installed one. The project publishes an MD5 for build `0H324`. After matching it to the download, we recorded its SHA-256 so the builder can check the same file on every run. The builder enables helloSystem’s own startup hook in a temporary copy of the ISO. A small virtual USB stick supplies settings for `furybsd-install`, the program behind **Install helloSystem**. This runs inside the release’s own FreeBSD 13.1 guest. [Upstream release](https://github.com/helloSystem/ISO/releases/tag/r0.8.1) · [Upstream installer](https://github.com/helloSystem/ISO/blob/r0.8.1/overlays/uzip/furybsd-live-settings/files/usr/local/bin/furybsd-install) · [Build settings](editions/distributions/hellosystem.sh)

The installer creates a GUID partition table, installs the BIOS and EFI boot files, and copies the files from the read-only live filesystem into a ZFS boot environment on the blank 48 GiB disk. It creates the `desktop` account from helloSystem’s own defaults. The build enables SLiM for automatic login, selects US English and UTC, and leaves incoming SSH disabled. VirtualBox then starts a copy of the exported VDI with legacy BIOS and the optical drive empty. On both boots, `df -h /` in the graphical terminal reported `zroot/ROOT/default` mounted on `/`, with 1.6G used and 44G available. Both times, `desktop` owned `Filer`, `Menu`, and `kwin_x11`, and the guest had a route through the NAT gateway. [Disk installation](editions/distributions/build.py) · [Two-boot test](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/actions/runs/46482003026/job/142075460857)

A visible wallpaper was an incomplete test of this desktop. Filer could draw it even when the release’s LLVM graphics code stopped KWin before the menu bar appeared. The VDI turns off KWin’s X11 compositing for this account. KWin still manages the windows. In Filer, **left Alt+T** invokes **Tool → Open Terminal**, which opens the bundled QTerminal. The VirtualBox test types into that window on both boots. [Filer’s command](https://github.com/helloSystem/Filer/blob/d770f467b441956d2a79f0a1e8debc52f71b9a91/src/main-win.ui#L700-L706) · [Guest checks](editions/distributions/verify.py)

### Why the download, the extracted file and the virtual disk have different sizes

Consider the Plasma edition. The download size in the table is the sum of all the ZIP parts. Once extracted, the VDI takes up **14,966,522,368 bytes** on the host. VirtualBox presents a **48 GiB** disk, and `df -h /` in the guest reports a **45G** UFS root filesystem. Compression accounts for the download size. The VDI allocates space on the host as the guest writes to new blocks. The controller advertises the full capacity in GiB (1,073,741,824 bytes each), and the guest reports what one filesystem can use after partitioning and filesystem bookkeeping. [Plasma disk inventory](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/releases/download/virtualbox-2026.12.14-plasma/IMAGE-INFO.txt)

To see how FreeBSD divides the virtual disk, open a terminal in the FreeBSD Plasma machine and run these three commands.

```sh
gpart show -l
df -h /
mount
```

Inside FreeBSD, `gpart show -l` shows the boundaries and labels recorded in the GUID partition table (GPT). `df` reports the size, use, and available space on the mounted root filesystem. `mount` connects these views by showing that the root device is `/dev/gpt/rootfs`. You will also see an EFI system partition mounted at `/boot/efi`. That partition came with the upstream disk. The VM settings select which firmware actually starts this machine, and the four FreeBSD 15.1 editions completed their tests with legacy BIOS. [FreeBSD Handbook on storage](https://docs.freebsd.org/en/books/handbook/disks/)

### Why GNOME and Plasma take different routes to the screen

FreeBSD’s base release and its desktop packages have separate version histories. `freebsd-version -kru` reports the installed kernel, running kernel, and installed userland. This is handy just after a kernel update, when a reboot can still be pending. `pkg -vv` shows the configured package repositories. `pkg query '%n-%v'` lists installed package names and versions in the form used for `PACKAGES.txt`. The package script uses the repository named `FreeBSD` on 14.5 and `FreeBSD-ports` on 15.1 and 15.2. Both configurations use the official signing-key fingerprints in `/usr/share/keys/pkg`. Xfce, GNOME, and cwm use the **latest** branch. Plasma uses **quarterly**, whose versions move on a different schedule. Root can use `pkg update` and `pkg upgrade` to refresh and apply package updates for the configured repositories. [FreeBSD Handbook on packages and branches](https://docs.freebsd.org/en/books/handbook/ports/)

The choice for Plasma came down to the display. Xorg is configured to use the VESA driver on VirtualBox’s BIOS framebuffer, with 1024×768 preferred and 800×600 as a fallback. This provided a visible display across the handoff from greeter to desktop. In the catalogs used for this release, the newer Plasma 6.8.3 used Wayland. Trying to run its compositor inside Xorg still called for DRI3 1.2, a direct-rendering interface that this virtual display did not supply. The quarterly repository provided a matched Plasma 6.7.5 and KWin X11. The resulting `plasma6-plasma-workspace-6.7.5_1` ran the complete desktop on this hardware profile. That final `_1` is the FreeBSD port revision. [KWin’s graphics capability check](https://github.com/KDE/kwin/blob/v6.8.3/src/backends/x11/x11_windowed_backend.cpp#L217) · [Package selection](guest/packages.sh) · [Plasma session script](guest/plasma-session.sh)

| Edition | The path from authentication to applications |
| --- | --- |
| Xfce | X.Org’s xdm reads `~/.xsession`. `dbus-run-session` supplies a message bus for programs in that login, then `startxfce4` brings up Xfce. See [FreeBSD with Xfce](#freebsd-with-xfce) for the session manager version on each disk. |
| GNOME | GDM presents the greeter and starts a GNOME Xorg session after authentication. FreeBSD starts the system D-Bus service and mounts procfs at `/proc`. The packaged `gnome-shell-47.10` runs the user’s desktop. |
| KDE Plasma | xdm starts `~/.xsession`. It makes a private runtime directory when needed, requests software rendering, and runs `startplasma-x11` with ConsoleKit and a session bus. KWin manages windows with compositing disabled. |
| cwm | xdm starts a short shell script and the FreeBSD port of OpenBSD’s cwm. The screen-locking command `xlock` comes from the `xlockmore` package. |

Why give Plasma a single processor? On one of the Intel machines running VirtualBox inside another virtual machine, a second processor caused VirtualBox to stop in its device lock code with `VERR_VMM_RING0_ASSERTION`. The original Plasma test passed with one processor and 6144 MB. NomadBSD also needed one processor on the test host. The verifier now reads the settings in [the edition list](collection/editions.json). If it encounters that particular VirtualBox error, it keeps the log and tries a new copy with the same settings. [VirtualBox test script](collection/verify.sh)

The original GNOME and Plasma disks also reached the desktop at 4096 MB. The shorter test ends there. The full test, which also opens a terminal, checks the network and restarts the guest, used 6144 MB. This is why the download table recommends 6144 MB for both.

### Following a keystroke through the cwm edition

Pressing **Super+M** illustrates how little machinery this desktop needs. In `~/.cwmrc` the `4-m` binding runs `xterm -e mc`. cwm recognizes the key combination, xterm creates a graphical terminal, and Midnight Commander runs inside it. **Super+E** starts PCManFM-Qt directly as a graphical application. **Super+T** starts or reattaches a named tmux session inside xterm, so the shell in tmux can outlive its terminal window. [cwm bindings](guest/cwm/home/.cwmrc) · [Installed keyboard guide](guest/cwm/KEYS.txt)

The login script creates a session D-Bus if necessary, merges X resources, and asks GTK applications to use dark colors. feh sets the wallpaper. tint2 draws the panel and task list, and Conky paints system statistics in its own X11 window. Picom uses XRender to combine window contents on this display. dunst handles notifications and Parcellite remembers the guest’s X11 clipboard entries. The last line, `exec cwm`, replaces the shell with the window manager. Exiting cwm ends that login and lets xdm present another greeter. [Complete session script](guest/cwm/bin/mvm-cwm-session)

To change the look of one component, follow the program that draws it. xterm gets its green foreground and JetBrains Mono font from `~/.Xresources`. The one-pixel focused border belongs to cwm. GTK settings and the Qt 6 style selected through `qt6ct` give applications a common appearance. `~/.config/tint2/tint2rc` controls the panel, and `~/.config/conky/conky.conf` controls the monitor. In the cwm test, `fc-match` confirms the actual font and the verifier locates the Poppler plugin Zathura uses to open PDFs. [Shipped configuration files](guest/cwm/home/.config) · [X resources](guest/cwm/home/.Xresources)

Print Screen calls a script that gives `scrot` a timestamped PNG filename. LXAppearance edits GTK appearance settings. Vim and Geany offer terminal and graphical editors, Firefox handles the web, and mpv plays media. Fastfetch prints a one-time system summary while Conky samples the running system. [Screenshot script](guest/cwm/bin/mvm-screenshot) · [Application selection](guest/packages.sh)

### What the guest can see of its host

All six FreeBSD editions see the emulated Intel network adapter as `em0`. Its `SYNCDHCP` setting requests a lease during interface startup. The Plasma and Xfce tests showed `10.0.2.15` for the guest and `10.0.2.2` for the default gateway. VirtualBox translates outgoing connections through the host. The standard setup has no incoming port forward. To inspect a live copy, `ifconfig em0` tells you whether it has an address, while `route -n get default` identifies where it will send traffic destined for other networks. SSH accepts the regular account, and a member of `wheel` can use `su -` for administration. Direct root SSH login is disabled.

The USB tablet reports an absolute pointer position, which is why the mouse can track the host pointer even with the guest integration services disabled. The `virtualbox-ose-additions-72` package is installed. This profile leaves `vboxguest` and `vboxservice` disabled, and an XDG autostart override suppresses the login client on the full desktops. The cwm session starts its own list of clients. With these settings, the display modes come from the guest’s Xorg configuration, and files can travel over the network. [Guest hardware configuration](guest/provision.sh) · [VirtualBox 7.2 User Guide](https://docs.oracle.com/en/virtualization/virtualbox/7.2/user/)

### Reading the release evidence and checking a download

Each download contains six files. The `.vdi` holds the installed system. `START-HERE.txt` gives the settings for that disk, the initial passwords and instructions for using the desktop. `IMAGE-INFO.txt` identifies the disk and `SHA256SUMS` records its checksum. `LICENSE` and `THIRD-PARTY-NOTICES.txt` explain which terms apply to the project and the software inside the guest.

The release page also lets you read the guide and the disk information before downloading the archive. The other files answer a few questions that a screenshot alone cannot settle.

| Release file | What you can learn from it |
| --- | --- |
| `SHA256SUMS-downloads.txt` | The SHA-256 checksum of every file that makes up the ZIP archive. |
| `PACKAGES.txt` | Which packages and versions were installed in the guest when the verifier examined the disk. |
| `verification.txt` | Which account opened a terminal, how the guest reached the network and what happened when it restarted. |
| `4096-MB.txt`, when present | Whether GNOME or Plasma reached the desktop in a separate test with 4096 MB of memory. |
| `before-login.png` | The sign-in screen of an edition that asks for a password. GhostBSD, NomadBSD and helloSystem sign in automatically. |
| `desktop.png` and `terminal.png` | The desktop and the terminal as they appeared on the virtual monitor. |

#### Did the whole download arrive?

Under [Using your edition](#using-your-edition), find your desktop and follow the **Release files and verification report** link for your operating system version. Under **Assets**, download `SHA256SUMS-downloads.txt` to the folder containing the ZIP file and any numbered parts. The first column lists each file’s SHA-256 checksum, a 64-digit hexadecimal number calculated from the contents of the file. The second column gives its name.

On Linux, open a terminal in that folder and run `sha256sum -c SHA256SUMS-downloads.txt`. You should see `OK` beside each filename. On the other systems below, open a terminal or PowerShell in the same folder and check each part in turn. Replace `filename` with the name of the part you are checking and compare the result with the number beside that name. Uppercase and lowercase letters count as a match.

| System | Command |
| --- | --- |
| FreeBSD or OpenBSD | `sha256 filename` |
| macOS | `shasum -a 256 filename` |
| Windows PowerShell | `Get-FileHash filename -Algorithm SHA256` |

If a checksum differs, download that part again and repeat the check. Once all parts match, extract the archive if you haven’t already done so. If you had to replace a part, extract the corrected archive into a new folder.

**Check the disk before adding it to VirtualBox.** Registering the disk can change its header. Starting the guest will change its contents. Open a terminal in the folder where you extracted the disk. On Linux, run `sha256sum -c SHA256SUMS`. On the other systems, use the command in the table with the name of the `.vdi` file and compare the result with the checksum in `SHA256SUMS`. If the numbers differ, leave that copy of the disk untouched and extract a fresh copy from the verified ZIP into another folder.

#### How a new guide reaches an existing disk

We can update `START-HERE.txt` without changing the installed system. The [repackaging workflow](.github/workflows/repackage.yml) uses the source release and the checksums in [the edition list](collection/editions.json) to retrieve the original archive. It checks every part, extracts the VDI and records the disk’s SHA-256. A fresh copy goes to VirtualBox. The [ZIP release workflow](.github/workflows/release-zips.yml) looks up that edition’s successful VirtualBox run and downloads its results. It fetches the original disk again, compares its name, checksum and settings with the test record, then sends it to the [packaging script](collection/package.sh) with the new [edition guide](collection/guide.py). Extracting the disk from the new archive must produce the same checksum. This also explains why the ZIP checksums can change while the disk checksum stays the same.

#### How we publish and check each release

For a fresh FreeBSD installation, the maintainer starts the [package preparation workflow](.github/workflows/prepare.yml) and selects one edition or both new Xfce disks together. The [release workflow](.github/workflows/release.yml) accepts the number of a preparation run or finds the newest available checkpoint for the same edition on the same branch. The [distribution workflow](.github/workflows/distributions.yml) instead installs the selected project’s own system and passes a temporary ZIP to the [test job](.github/workflows/test-distributions.yml).

On GhostBSD, NomadBSD and helloSystem the [verifier](editions/distributions/verify.py) opens the desktop’s own terminal and asks the guest for its account name, terminal device, session process, FreeBSD version, default gateway and boot time. The machine returns this information through a virtual serial port. The verifier reads the installed package list, asks the guest to restart, then opens a terminal again. A different boot time proves that the machine actually restarted. Finally the verifier types the shutdown command into the guest and waits for the virtual machine to power off. This test checks the route to the VirtualBox gateway. The six FreeBSD editions also fetch a file over HTTPS.

All nine editions use the same [script to publish a trial download](collection/publish.sh). It compares the size and SHA-256 of every uploaded file with the local copy before publishing the release. A [final check](collection/audit.py) then downloads the ZIP directly from the public release page without signing in. It checks all six archive entries, compares the printed guide and disk information with the copies on the release page, and computes the SHA-256 of the extracted VDI. The resulting checksum must still match the disk that was packaged. For a repackaged disk, the check compares it with the original recorded by the VirtualBox run.

The maintainer records the approved releases, filenames, sizes, and checksums in the [release list](collection/verified-releases.json), then starts the [publication workflow](.github/workflows/publish-verified.yml). It publishes just the FreeBSD 14.5 and 15.2 Xfce editions. The seven earlier releases keep their original tags and downloads. The [publication script](collection/promote.py) copies the verified files into each new release and checks the published downloads. GitHub locks the files and tags when we publish each release. The [README updater](collection/update_readme.py) matches the full edition name to the corresponding row of the download table. Moving a row cannot give FreeBSD 15.2 the download links for FreeBSD 14.5.

The [December 14, 2026 publication checks](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/actions/runs/49207212071) covered the seven original editions. We compared the sizes and SHA-256 checksums of all 69 files, then downloaded every public ZIP and checked the extracted disks against [the original disk checksums](collection/original-disks.json).

On December 21, 2026, we [published and checked the FreeBSD 15.2 and 14.5 Xfce downloads](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/actions/runs/50882627677). Both disks matched their originals after we downloaded the public ZIPs and extracted them. The [final check](https://github.com/AlfredoLlaquet/FreeBSD-VMs-for-VirtualBox/actions/runs/50882627677/job/157062990065) reproduced the table for all nine editions and confirmed that all 38 links to release pages and files worked without signing in.

### License

The project’s original scripts, workflows, configuration and documentation use the [Unlicense](LICENSE). The operating systems and bundled applications retain their individual licenses. See the [third-party notices](THIRD-PARTY-NOTICES.txt).
