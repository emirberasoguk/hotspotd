#!/bin/sh
# Build hotspotd.deb in the current directory. Usage: packaging/deb/build-deb.sh
set -eu
version=$(sed -n 's/^__version__ = "\(.*\)"/\1/p' hotspotd/__init__.py)
root=$(mktemp -d)
trap 'rm -rf "$root"' EXIT
chmod 755 "$root"
make install DESTDIR="$root" PREFIX=/usr
install -Dm644 LICENSE "$root/usr/share/doc/hotspotd/copyright"
install -d "$root/DEBIAN"
cat > "$root/DEBIAN/control" <<CONTROL
Package: hotspotd
Version: $version
Architecture: all
Maintainer: Emir Bera Soğuk <190600292+emirberasoguk@users.noreply.github.com>
Section: net
Priority: optional
Homepage: https://github.com/emirberasoguk/hotspotd
Depends: python3 (>= 3.9), hostapd, iw, iproute2, dnsmasq-base
Recommends: nftables
Description: WiFi access point manager that tells you why it cannot start
 hotspotd starts a WiFi hotspot. When the hotspot cannot start, its doctor
 command names the cause and suggests a fix.
CONTROL
dpkg-deb --root-owner-group --build "$root" hotspotd.deb
