<?php
// Bütün yazılar icerik.json dosyasındadır; siteyi değiştirmek için onu düzenle.
$site = json_decode(file_get_contents(__DIR__ . '/../icerik.json'), true, 512, JSON_THROW_ON_ERROR);
$sayfalar = ['index.php' => 'Ana sayfa', 'hizmetler.php' => $site['hizmet_basligi'], 'hakkimizda.php' => 'Hakkımızda', 'iletisim.php' => 'İletişim'];
$simdiki = basename($_SERVER['SCRIPT_NAME']);
function e($yazi) { return htmlspecialchars((string) $yazi, ENT_QUOTES, 'UTF-8'); }
function tel($no) { return preg_replace('/[^0-9+]/', '', (string) $no); }
