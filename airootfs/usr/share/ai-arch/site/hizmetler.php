<?php require 'inc/header.php'; ?>
<section class="sayfa-bas"><h1><?= e($site['hizmet_basligi']) ?></h1></section>
<div class="hizmetler">
  <?php foreach ($site['hizmetler'] as $h): ?>
  <article class="gel">
    <h2><?= e($h['ad']) ?></h2>
    <div><p class="one"><?= e($h['kisa']) ?></p><p><?= e($h['detay']) ?></p></div>
  </article>
  <?php endforeach ?>
</div>
<?php require 'inc/footer.php'; ?>
