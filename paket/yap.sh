#!/usr/bin/env bash
# Paketi ve depo listesini üretir: yap.sh ÇIKTI_KLASÖRÜ [SÜRÜM]. Arch içinde root olarak çalışır.
set -euo pipefail
kok="$(cd "$(dirname "$0")/.." && pwd)"
cikti="$(realpath -m "$1")"; mkdir -p "$cikti"
export AI_ARCH_SURUM="${2:?sürüm lazım}"
id paketci &>/dev/null || useradd -m paketci
t="$(mktemp -d)"; cp -r "$kok/airootfs" "$kok/paket" "$kok/ek-paketler.txt" "$kok/LICENSE" "$t/"
chown -R paketci "$t"; chmod 755 "$t"
( cd "$t/paket" && runuser -u paketci -- env AI_ARCH_KOK="$t" AI_ARCH_SURUM="$AI_ARCH_SURUM" PKGEXT=.pkg.tar.zst makepkg -fd --nocheck )
cp "$t"/paket/*.pkg.tar.zst "$cikti/"
( cd "$cikti" && repo-add -q ai-arch.db.tar.gz "ai-arch-$AI_ARCH_SURUM-1-any.pkg.tar.zst" && for x in db files; do rm -f "ai-arch.$x"; cp "ai-arch.$x.tar.gz" "ai-arch.$x"; done )
rm -rf "$t"
