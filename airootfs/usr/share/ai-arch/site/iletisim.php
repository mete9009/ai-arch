<?php require 'inc/header.php'; $var = false; ?>
<section class="sayfa-bas"><h1>İletişim</h1></section>
<dl class="iletisim">
  <?php if ($site['telefon']): $var = true ?><div><dt>Telefon</dt><dd><a href="tel:<?= e(tel($site['telefon'])) ?>"><?= e($site['telefon']) ?></a></dd></div><?php endif ?>
  <?php if ($site['eposta']): $var = true ?><div><dt>E-posta</dt><dd><a href="mailto:<?= e($site['eposta']) ?>"><?= e($site['eposta']) ?></a></dd></div><?php endif ?>
  <?php if ($site['adres']): $var = true ?><div><dt>Adres</dt><dd><a href="https://www.google.com/maps/search/?api=1&amp;query=<?= e(rawurlencode($site['adres'])) ?>"><?= e($site['adres']) ?></a></dd></div><?php endif ?>
  <?php if ($site['saatler']): $var = true ?><div><dt>Çalışma saatleri</dt><dd><?= e($site['saatler']) ?></dd></div><?php endif ?>
</dl>
<?php if (!$var): ?><p class="metin">İletişim bilgileri yakında eklenecek.</p><?php endif ?>
<?php require 'inc/footer.php'; ?>
