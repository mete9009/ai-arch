</main>
<footer class="alt">
  <p class="alt-ad"><?= e($site['ad']) ?></p>
  <p><?= e($site['slogan']) ?></p>
  <nav><?php foreach ($sayfalar as $dosya => $ad): ?><a href="<?= e($dosya) ?>"><?= e($ad) ?></a><?php endforeach ?></nav>
  <small>© <?= date('Y') ?> <?= e($site['ad']) ?></small>
</footer>
<?php if ($site['telefon']): ?><a class="ara" href="tel:<?= e(tel($site['telefon'])) ?>">Hemen ara</a><?php endif ?>
<script src="assets/js/common.js"></script>
</body>
</html>
