#!/usr/bin/env bash
# ISO'yu derler. Arch Linux içinde root olarak çalışır (GitHub Actions bunu yapar).
set -euo pipefail
repo="$(cd "$(dirname "$0")" && pwd)"
releng="${RELENG:-/usr/share/archiso/configs/releng}"
profil="${PROFIL:-/tmp/profil}"
cikti="${CIKTI:-$repo/out}"

rm -rf "$profil"
cp -r "$releng" "$profil"
sys="$profil/airootfs/etc/systemd/system"

# Kurulum ISO'suna ait, bizim kullanmadığımız servisleri kaldır
rm -rf "$sys/cloud-init.target.wants" "$sys/network-online.target.wants" "$sys/systemd-networkd-wait-online.service.d"
rm -f "$sys/dbus-org.freedesktop.ModemManager1.service" "$sys/dbus-org.freedesktop.network1.service" \
      "$sys/choose-mirror.service" "$sys/livecd-talk.service" \
      "$sys/sockets.target.wants/pcscd.socket" "$sys/sockets.target.wants/systemd-networkd.socket"
for s in ModemManager choose-mirror hv_fcopy_daemon hv_kvp_daemon hv_vss_daemon iwd livecd-talk sshd \
         systemd-networkd vboxservice vmtoolsd vmware-vmblock-fuse; do
  rm -f "$sys/multi-user.target.wants/$s.service"
done
rm -rf "$profil/airootfs/etc/ssh" "$profil/airootfs/etc/systemd/network" "$profil/airootfs/etc/motd"

# Bizim dosyalar
cp -r "$repo/airootfs/." "$profil/airootfs/"
grep -vE '^[[:space:]]*(#|$)' "$repo/paketler.txt" | sort -u > "$profil/packages.x86_64"
# Pakette olan dosyalar ISO'ya paketten gelsin: kurulan sistem "pacman -Syu" ile güncellensin
paketdepo="${PAKETDEPO:-/tmp/ai-arch-depo}"
[[ -n "${SADECE_PROFIL:-}" ]] || bash "$repo/paket/yap.sh" "$paketdepo" "${AI_ARCH_SURUM:?AI_ARCH_SURUM lazım}"
while read -r f; do [[ -z "$f" || "$f" == \#* ]] || rm -rf "${profil:?}/airootfs/$f"; done < "$repo/paket/dosyalar.txt"
rm -f "$profil/airootfs/usr/local/bin/guncelle"
echo ai-arch >> "$profil/packages.x86_64"
mkdir -p "$sys/multi-user.target.wants"
ln -sf /usr/lib/systemd/system/NetworkManager.service "$sys/multi-user.target.wants/NetworkManager.service"
ln -sf /usr/lib/systemd/system/NetworkManager-dispatcher.service "$sys/dbus-org.freedesktop.nm-dispatcher.service"
# İnternet yokken açılışı bekletmesin
rm -f "$sys/sysinit.target.wants/systemd-time-wait-sync.service"
ln -sf /etc/systemd/system/ollama.service "$sys/multi-user.target.wants/ollama.service"
ln -sf /etc/systemd/system/nvidia-ekran.service "$sys/multi-user.target.wants/nvidia-ekran.service"
ln -sf /etc/systemd/system/wifi-kapat.service "$sys/multi-user.target.wants/wifi-kapat.service"
ln -sf /usr/share/zoneinfo/Europe/Istanbul "$profil/airootfs/etc/localtime"

# Kalıcı modda çekirdek USB'deki ISO'dan gelir; pacman onu güncellerse sürücüler uyuşmaz
cat > "$profil/airootfs/etc/pacman.conf" <<'P'
[options]
HoldPkg     = pacman glibc
Architecture = auto
ParallelDownloads = 5
Color
IgnorePkg   = linux linux-firmware nvidia-open nvidia-utils
SigLevel    = Required DatabaseOptional
LocalFileSigLevel = Optional

[core]
Include = /etc/pacman.d/mirrorlist

[extra]
Include = /etc/pacman.d/mirrorlist
P

printf '\n[ai-arch]\nSigLevel = Optional TrustAll\nServer = https://github.com/mete9009/ai-arch/releases/download/depo\n' >> "$profil/airootfs/etc/pacman.conf"
printf '\n[ai-arch]\nSigLevel = Optional TrustAll\nServer = file://%s\n' "$paketdepo" >> "$profil/pacman.conf"

cat >> "$profil/profiledef.sh" <<'P'
iso_name="ai-arch"
iso_label="AIARCH"
iso_publisher="mete9009"
iso_application="ai-arch (Arch Linux tabanli)"
airootfs_image_tool_options=('-comp' 'zstd' '-Xcompression-level' '19' '-b' '1M')
unset 'file_permissions[/usr/local/bin/choose-mirror]'
file_permissions+=(
  ["/etc/gshadow"]="0:0:400"
  ["/etc/sudoers.d"]="0:0:750"
  ["/etc/sudoers.d/kullanici"]="0:0:440"
)
P
rm -f "$profil/airootfs/usr/local/bin/choose-mirror" "$profil/airootfs/usr/local/bin/Installation_guide"
sed -i '/Installation_guide/d' "$profil/profiledef.sh"

# Açılış menüsü: 01 = canlı, 02 = kalıcı
ent="$profil/efiboot/loader/entries"
[[ -f "$ent/01-archiso-linux.conf" ]] || { echo "HATA: archiso açılış dosyası değişmiş: $(ls "$ent")" >&2; exit 1; }
rm -f "$ent"/02-*
sed -i -e 's/^title .*/title    AI Arch (canli - ayarlar silinir)/' -e '/^options/s/$/ quiet loglevel=3 rd.udev.log_level=3 vt.global_cursor_default=0 copytoram=n cow_spacesize=4G/' "$ent/01-archiso-linux.conf"
sed -e 's/^title .*/title    AI Arch (kalici)/' -e 's/^sort-key .*/sort-key 02/' \
    -e 's/ cow_spacesize=4G/ cow_label=AIKALICI/' "$ent/01-archiso-linux.conf" > "$ent/02-aiarch-kalici.conf"

bios="$profil/syslinux/archiso_sys-linux.cfg"
cat > "$bios" <<'P'
LABEL arch
MENU LABEL AI Arch (canli - ayarlar silinir)
LINUX /%INSTALL_DIR%/boot/%ARCH%/vmlinuz-linux
INITRD /%INSTALL_DIR%/boot/%ARCH%/initramfs-linux.img
APPEND archisobasedir=%INSTALL_DIR% archisosearchuuid=%ARCHISO_UUID% %KERNEL_PARAMS% copytoram=n cow_spacesize=4G

LABEL kalici
MENU LABEL AI Arch (kalici)
LINUX /%INSTALL_DIR%/boot/%ARCH%/vmlinuz-linux
INITRD /%INSTALL_DIR%/boot/%ARCH%/initramfs-linux.img
APPEND archisobasedir=%INSTALL_DIR% archisosearchuuid=%ARCHISO_UUID% %KERNEL_PARAMS% copytoram=n cow_label=AIKALICI
P

[[ -n "${SADECE_PROFIL:-}" ]] && { echo "Profil hazır: $profil"; exit 0; }

# Modeli ISO'nun içine göm: sistem internetsiz de çalışır
model="$(sed -n 's/^MODEL=//p' "$repo/airootfs/etc/ai/ayar.conf")"
export OLLAMA_MODELS="$profil/airootfs/var/lib/ai-modeller" OLLAMA_HOST=127.0.0.1:11500 HOME=/root
mkdir -p "$OLLAMA_MODELS"
ollama serve >/tmp/ollama.log 2>&1 &
sunucu=$!
for _ in $(seq 30); do ollama list >/dev/null 2>&1 && break; sleep 1; done
ollama pull "$model" >/tmp/pull.log 2>&1 || { tail -c 2000 /tmp/pull.log /tmp/ollama.log >&2; exit 1; }
ollama list
kill "$sunucu"; wait "$sunucu" || true
chmod -R a+rX "$OLLAMA_MODELS"
du -sh "$OLLAMA_MODELS"

# Video sesini yazıya çeviren model (Whisper small, MIT lisanslı)
curl -fL --retry 3 -o "$profil/airootfs/usr/share/ai-arch/ses.bin" \
  https://huggingface.co/ggerganov/whisper.cpp/resolve/main/ggml-small-q5_1.bin
[[ $(stat -c %s "$profil/airootfs/usr/share/ai-arch/ses.bin") -gt 100000000 ]]

mkdir -p "$cikti"
mkarchiso -v -r -w /tmp/archiso-is -o "$cikti" "$profil"
