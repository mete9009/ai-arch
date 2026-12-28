#!/bin/sh
# XFCE'nin varsayılan duvar kağıdını ve menü simgesini ai-arch'ınkilerle değiştirir.
d=/usr/share/ai-arch
for f in /usr/share/backgrounds/xfce/*; do
  case "$f" in
    *.svg) cp "$d/duvar.svg" "$f" ;;
    *.png|*.jpg) cp "$d/duvar.png" "$f" ;;
  esac
done
find /usr/share/icons/hicolor -name 'org.xfce.panel.applicationsmenu.png' -delete
mkdir -p /usr/share/icons/hicolor/scalable/apps
cp "$d/simge.svg" /usr/share/icons/hicolor/scalable/apps/org.xfce.panel.applicationsmenu.svg
gtk-update-icon-cache -qtf /usr/share/icons/hicolor 2>/dev/null || true
