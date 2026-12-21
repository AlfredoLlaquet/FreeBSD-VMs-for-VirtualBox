#!/bin/sh
# The official NoCloud image runs this first-boot script as root.
set -eu
export PATH=/sbin:/bin:/usr/sbin:/usr/bin:/usr/local/sbin:/usr/local/bin
export ASSUME_ALWAYS_YES=yes BATCH=yes
desktop=$1
version=$2
machine_name=$3
release=$(freebsd-version -u)
case "$release" in
    "$version"-RELEASE|"$version"-RELEASE-p[0-9]*) ;;
    *) echo "Expected FreeBSD $version. The guest reports $release." >&2; exit 1 ;;
esac
repository=FreeBSD-ports
if [ "$version" = 14.5 ]; then
    # FreeBSD 14 calls its ports repository FreeBSD. Override the existing
    # repository so that a later upgrade cannot mix Quarterly and Latest.
    repository=FreeBSD
fi
channel=latest
case "$desktop" in
  xfce) set -- xfce thunar xfce4-terminal firefox ;;
  gnome) set -- gnome-lite nautilus gnome-control-center firefox ;;
  plasma) channel=quarterly; set -- plasma6-plasma plasma6-kwin-x11 dolphin konsole firefox consolekit2 ;;
  cwm) set -- cwm dmenu tint2 pcmanfm-qt mc picom conky feh dunst xlockmore scrot parcellite \
    tmux lxappearance vim geany firefox zathura zathura-pdf-poppler mpv fastfetch jetbrains-mono \
    qt6ct adwaita-qt6 gnome-themes-extra adwaita-icon-theme ;;
  *) echo "Unknown edition" >&2; exit 1 ;;
esac
df -h /
hostname "$machine_name"
sysrc hostname="$machine_name" sshd_enable=YES ifconfig_em0=SYNCDHCP
sysrc -x ifconfig_DEFAULT || :
if ! pw usershow desktop >/dev/null 2>&1; then
    pw useradd desktop -m -s /bin/sh -G wheel,video -c Desktop
fi
printf '%s\n' OpenSesame | pw usermod desktop -h 0
printf '%s\n' CheckOut_TheCrumbs.org | pw usermod root -h 0 -s /bin/sh
if pw usershow freebsd >/dev/null 2>&1; then pw userdel freebsd -r; fi
mkdir -p /usr/local/etc/pkg/repos
cat > "/usr/local/etc/pkg/repos/$repository.conf" <<REPO
$repository: {
  url: "pkg+https://pkg.FreeBSD.org/\${ABI}/$channel",
  mirror_type: "srv",
  signature_type: "fingerprints",
  fingerprints: "/usr/share/keys/pkg",
  enabled: yes
}
REPO
pkg bootstrap -yf
pkg update -f -r "$repository"
if [ "$desktop" = plasma ] && ! pkg rquery -r "$repository" '%n' plasma6-kwin-x11 | grep -qx plasma6-kwin-x11; then
    set -- plasma6lts-plasma plasma6lts-kwin-x11 dolphin konsole firefox consolekit2
fi
for attempt in 1 2 3; do
    if pkg install -y -r "$repository" "$@" xorg dbus xdm xterm mesa-dri virtualbox-ose-additions-72; then
        break
    fi
    if [ "$attempt" = 3 ]; then exit 1; fi
    sleep 20
done
pkg clean -ay
pkg query '%n-%v' | sort > /var/db/mvm-packages
freebsd-version -kru
df -h /
# This checkpoint deliberately powers off from the first-boot callback. Finish
# FreeBSD's first-boot housekeeping before rc's normal final hook can be cut short.
sysrc nuageinit_enable=NO firstboot_pkg_upgrade_enable=NO firstboot_freebsd_update_enable=NO
rm -f /firstboot /firstboot-reboot /var/cache/nuageinit/runcmds /var/cache/nuageinit/user_data
