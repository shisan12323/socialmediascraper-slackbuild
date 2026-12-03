#!/bin/bash
set -euo pipefail
cd /work
cat /etc/slackware-version
grep -q 'Slackware 15.0' /etc/slackware-version
# Only this disposable container's native packages are modified.
for archive in /work/cloud-data/host-packages/*.t?z; do
  /sbin/upgradepkg --install-new --reinstall "$archive"
done
while IFS= read -r name; do test -f "/var/log/packages/$name"; done < cloud-data/expected-native-packages.txt
ls /var/log/packages | sort > cloud-data/actual-native-packages.txt
echo SLACKWARE_INSTALLED_BASE_PATCHES_APPLIED
cd /work/cloud/nodejs24-bin
OUTPUT=/tmp bash nodejs24-bin.SlackBuild
/sbin/installpkg /tmp/nodejs24-bin-24.22.1-x86_64-1_SBo.tgz
node --version
npm --version
node -e 'if(process.versions.node!=="24.22.1")process.exit(1)'
cd /work
mkdir -p /tmp/sbo-tools
tar xzf cloud-data/sbo-maintainer-tools.tar.gz -C /tmp/sbo-tools
sbolint=$(find /tmp/sbo-tools -type f -name sbolint -print -quit)
sbopkglint=$(find /tmp/sbo-tools -type f -name sbopkglint -print -quit)
test -n "$sbolint"; test -n "$sbopkglint"
export PATH="$(dirname "$sbolint"):$PATH"
cd /work/socialmediascraper-mcp
perl "$sbolint" .
OUTPUT=/tmp bash socialmediascraper-mcp.SlackBuild
perl "$sbopkglint" /tmp/socialmediascraper-mcp-0.1.1-x86_64-1_SBo.tgz
/sbin/installpkg /tmp/socialmediascraper-mcp-0.1.1-x86_64-1_SBo.tgz
node /work/verify-installed.cjs /usr/lib64/socialmediascraper-mcp /work/cloud-data/original-hashes.json
# Real stdio protocol execution under the container's ordinary nobody user.
su -s /bin/sh nobody -c /usr/bin/socialmediascraper-mcp-check
echo SLACKWARE_ACTUAL_INSTALL_MCP18_HASH13_DEPS8_LOCK_LICENSE_OK
/sbin/removepkg socialmediascraper-mcp-0.1.1-x86_64-1_SBo
test ! -e /usr/bin/socialmediascraper-mcp
test ! -e /usr/bin/socialmediascraper-mcp-check
test ! -e /usr/lib64/socialmediascraper-mcp/src/cli.js
echo SLACKWARE_ACTUAL_NATIVE_UNINSTALL_OK
