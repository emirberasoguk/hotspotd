#!/bin/sh
# Build the RPM from the working tree. Usage: packaging/rpm/build-rpm.sh OUTPUT.rpm
set -eu
version=$(sed -n 's/^__version__ = "\(.*\)"/\1/p' hotspotd/__init__.py)
top=$(mktemp -d)
trap 'rm -rf "$top"' EXIT
mkdir "$top/SOURCES"
tar -czf "$top/SOURCES/hotspotd-$version.tar.gz" --exclude=.git --exclude=__pycache__ \
  --transform "s,^\.,hotspotd-$version," .
rpmbuild -bb --define "_topdir $top" packaging/rpm/hotspotd.spec
cp "$top"/RPMS/noarch/hotspotd-"$version"-*.noarch.rpm "$1"
