---
ad: dosya-bul
aciklama: Adından ya da içinden dosya arar
anahtar: dosyayı bul, dosya ara, nerede bu dosya, dosyam nerede
---
1. Adından: find ~ -iname "*KELIME*" -not -path "*/.*" 2>/dev/null | head -20
2. İçinden: grep -rIl --exclude-dir=".*" "KELIME" ~ | head -20
3. Bulunanların tam yolunu söyle. Bulamadıysan bulamadığını söyle.
