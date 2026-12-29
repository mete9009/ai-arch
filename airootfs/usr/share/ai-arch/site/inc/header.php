<?php require_once __DIR__ . '/ayar.php'; $ana = $simdiki === 'index.php'; ?>
<!doctype html>
<html lang="tr" data-renk="<?= e($site['renk']) ?>">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title><?= e($ana ? $site['ad'] . ' | ' . $site['slogan'] : $sayfalar[$simdiki] . ' | ' . $site['ad']) ?></title>
<meta name="description" content="<?= e($aciklama ?? $site['tanitim']) ?>">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500;12..96,700&family=Figtree:wght@400;500;600&display=swap">
<link rel="stylesheet" href="assets/css/common.css">
<link rel="stylesheet" href="assets/css/<?= $ana ? 'default' : 'content' ?>.css">
</head>
<body>
<a class="atla" href="#icerik">İçeriğe geç</a>
<header class="ust">
  <a class="marka" href="index.php"><?= e($site['ad']) ?></a>
  <button class="menu-ac" aria-expanded="false" aria-controls="menu">Menü</button>
  <nav id="menu">
    <?php foreach ($sayfalar as $dosya => $ad): ?>
    <a href="<?= e($dosya) ?>"<?= $dosya === $simdiki ? ' aria-current="page"' : '' ?>><?= e($ad) ?></a>
    <?php endforeach ?>
  </nav>
</header>
<main id="icerik">
