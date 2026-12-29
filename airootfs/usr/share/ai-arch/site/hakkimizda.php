<?php require 'inc/header.php'; ?>
<section class="sayfa-bas"><h1>Hakkımızda</h1></section>
<div class="metin">
  <?php foreach (preg_split('/\n+/', trim($site['hakkimizda'])) as $p): ?><p class="gel"><?= e($p) ?></p><?php endforeach ?>
</div>
<?php require 'inc/footer.php'; ?>
