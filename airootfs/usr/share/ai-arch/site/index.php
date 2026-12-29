<?php require 'inc/header.php'; ?>
<section class="giris">
  <div class="sekil" aria-hidden="true"><i></i><i></i><i></i></div>
  <div class="giris-yazi">
    <h1><?= e($site['slogan']) ?></h1>
    <p><?= e($site['tanitim']) ?></p>
    <p class="dugmeler"><a class="dugme" href="hizmetler.php"><?= e($site['hizmet_basligi']) ?></a> <a class="dugme cizgi" href="iletisim.php">İletişim</a></p>
  </div>
</section>
<section class="ozet">
  <h2 class="gel"><?= e($site['hizmet_basligi']) ?></h2>
  <ul class="ozet-liste">
    <?php foreach (array_slice($site['hizmetler'], 0, 6) as $h): ?>
    <li class="gel"><a href="hizmetler.php"><strong><?= e($h['ad']) ?></strong><span><?= e($h['kisa']) ?></span></a></li>
    <?php endforeach ?>
  </ul>
</section>
<?php if ($site['neden']): ?>
<section class="neden">
  <h2 class="gel">Neden <?= e($site['ad']) ?>?</h2>
  <?php foreach ($site['neden'] as $n): ?>
  <div class="gel"><h3><?= e($n['baslik']) ?></h3><p><?= e($n['metin']) ?></p></div>
  <?php endforeach ?>
</section>
<?php endif ?>
<section class="cagri gel">
  <h2>Bize ulaşın</h2>
  <a class="dugme" href="iletisim.php">İletişim bilgileri</a>
</section>
<?php require 'inc/footer.php'; ?>
