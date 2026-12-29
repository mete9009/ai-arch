#!/usr/bin/env bash
# vpn-kur'u gerçek bir Ubuntu'da dener: ayrı ağdaki "telefon" sadece VPN üzerinden internete çıkabilmeli.
set -euxo pipefail
apt-get install -yq openssh-server qrencode wireguard-tools >/dev/null
export HOME=/root; mkdir -p ~/.ssh /run/sshd; chmod 700 ~/.ssh; ssh-keygen -qt ed25519 -N '' -f ~/.ssh/t; cat ~/.ssh/t.pub >> ~/.ssh/authorized_keys
systemctl restart ssh
export VPN_SSH="-i /root/.ssh/t -o StrictHostKeyChecking=no"
mkdir -p /etc/netns/tel; echo nameserver 1.1.1.1 > /etc/netns/tel/resolv.conf
ip netns add tel; ip link add v0 type veth peer name v1 netns tel
ip addr add 10.200.0.1/24 dev v0; ip link set v0 up
ip -n tel addr add 10.200.0.2/24 dev v1; ip -n tel link set v1 up; ip -n tel link set lo up; ip -n tel route add default via 10.200.0.1
docker run -d --name site -p 8088:80 nginx:alpine; sleep 3; curl -sf localhost:8088 >/dev/null
iptables-save | grep -v '^[#:]' | sort > /tmp/once
if ip netns exec tel curl -s4m5 https://api.ipify.org; then echo "TEST HATALI: VPN olmadan da çıkıyor"; exit 1; fi
K=$PWD/airootfs/usr/local/bin/vpn-kur
bash "$K" root@10.200.0.1 telefon; bash "$K" root@10.200.0.1 laptop
if bash "$K" root@10.200.0.1 telefon; then echo "aynı ad kabul edildi"; exit 1; fi
sed '/^DNS/d' ~/vpn/telefon.conf > /etc/wireguard/wgt.conf; chmod 600 /etc/wireguard/wgt.conf
grep -q "10.66.66.2/32" /etc/wireguard/wgt.conf; grep -q "10.66.66.3/32" ~/vpn/laptop.conf
ip netns exec tel wg-quick up /etc/wireguard/wgt.conf
ip netns exec tel ping -c2 -W3 10.66.66.1
echo "VPN üzerinden çıkan IP: $(ip netns exec tel curl -s4m10 https://api.ipify.org) sunucunun IP'si: $(curl -s4m10 https://api.ipify.org)"
ip netns exec tel curl -s4fm10 https://api.ipify.org >/dev/null
curl -sf localhost:8088 >/dev/null
ip netns exec tel wg-quick down /etc/wireguard/wgt.conf
bash "$K" --kaldir root@10.200.0.1
iptables-save | grep -v '^[#:]' | sort > /tmp/sonra; diff /tmp/once /tmp/sonra
test ! -e /etc/wireguard/ai-arch.conf; curl -sf localhost:8088 >/dev/null
echo "vpn-kur: tüm denemeler geçti"
