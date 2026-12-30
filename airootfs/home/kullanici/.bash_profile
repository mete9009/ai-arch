[[ -f ~/.bashrc ]] && . ~/.bashrc
if [[ -z $DISPLAY && $(tty) == /dev/tty1 ]] && ! systemctl is-active -q lightdm; then
  ilk-sifre
  exec startx
fi
