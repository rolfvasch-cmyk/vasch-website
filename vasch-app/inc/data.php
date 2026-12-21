<?php
if (!defined('ABSPATH')) exit;

function vapp_t($naam) { global $wpdb; return $wpdb->prefix . 'vapp_' . $naam; }

/* Soorten registraties. 'titel', 'aantal', 'bedrag' en 'btw' zijn eigen kolommen; de rest gaat als JSON in 'velden'.
   type: tekst | getal | keuze | lang */
function vapp_soorten() {
    static $s = null;
    if ($s) return $s;
    return $s = [
        'bon' => ['naam' => 'Inkoopbon', 'meer' => 'Bonnen', 'bestand' => 'Foto of pdf van de bon', 'velden' => [
            'titel' => ['Leverancier', 'tekst', 'lijst' => true],
            'bedrag' => ['Bedrag incl. btw', 'getal', 'voor' => '€'],
            'tarief' => ['Btw-tarief', 'keuze', 'opties' => ['21' => '21%', '9' => '9%', '0' => '0%', 'gemengd' => 'Gemengd', 'verlegd' => 'Verlegd']],
            'btw' => ['Btw-bedrag', 'getal', 'voor' => '€'],
            'betaald' => ['Betaald met', 'keuze', 'opties' => ['zakelijk' => 'Zakelijke pas', 'rekening' => 'Op rekening', 'prive' => 'Privé voorgeschoten', 'contant' => 'Contant']],
            'notitie' => ['Notitie', 'lang'],
        ]],
        'uren' => ['naam' => 'Uren', 'meer' => 'Uren', 'velden' => [
            'aantal' => ['Aantal uren', 'getal', 'verplicht' => true, 'hint' => 'Bijvoorbeeld 7,5'],
            'titel' => ['Wat heb je gedaan?', 'tekst'],
            'notitie' => ['Notitie', 'lang'],
        ]],
        'km' => ['naam' => 'Kilometers', 'meer' => 'Kilometers', 'velden' => [
            'van' => ['Van (adres)', 'tekst', 'verplicht' => true],
            'titel' => ['Naar (adres)', 'tekst', 'verplicht' => true],
            'begin' => ['Beginstand', 'getal', 'half' => true],
            'eind' => ['Eindstand', 'getal', 'half' => true],
            'aantal' => ['Aantal km', 'getal', 'hint' => 'Wordt berekend als je beide standen invult'],
            'rit' => ['Soort rit', 'keuze', 'opties' => ['zakelijk' => 'Zakelijk', 'prive' => 'Privé']],
            'kenteken' => ['Kenteken', 'tekst', 'onthoud' => true],
            'notitie' => ['Doel of afwijkende route', 'lang'],
        ]],
        'materiaal' => ['naam' => 'Materiaal', 'meer' => 'Materiaal', 'velden' => [
            'titel' => ['Artikel', 'tekst', 'verplicht' => true, 'lijst' => true],
            'aantal' => ['Aantal', 'getal', 'verplicht' => true, 'half' => true],
            'eenheid' => ['Eenheid', 'keuze', 'half' => true, 'opties' => ['stuk' => 'Stuks', 'meter' => 'Meter', 'rol' => 'Rol', 'doos' => 'Doos']],
            'prijs' => ['Prijs per eenheid excl. btw', 'getal', 'voor' => '€'],
            'notitie' => ['Notitie', 'lang'],
        ]],
        'installatie' => ['naam' => 'Installatie', 'meer' => 'Installaties', 'bestand' => 'Foto\'s of meetrapport', 'velden' => [
            'type' => ['Wat is geplaatst?', 'keuze', 'opties' => ['laadpaal' => 'Laadpaal', 'groepenkast' => 'Groepenkast', 'thuisbatterij' => 'Thuisbatterij', 'zonnepanelen' => 'Zonnepanelen', 'anders' => 'Anders']],
            'titel' => ['Merk en model', 'tekst', 'verplicht' => true, 'lijst' => true],
            'serie' => ['Serienummer', 'tekst'],
            'aarde' => ['Aardverspreiding (Ω)', 'getal', 'half' => true],
            'isolatie' => ['Isolatie (MΩ)', 'getal', 'half' => true],
            'aardlek' => ['Aardlek uitschakeltijd (ms)', 'getal'],
            'notitie' => ['Notitie', 'lang'],
        ]],
    ];
}

/* ---------- invoer en weergave ---------- */
function vapp_in($k, $bron = null) {
    $bron = $bron ?? $_POST;
    return isset($bron[$k]) && is_string($bron[$k]) ? trim(wp_unslash($bron[$k])) : '';
}
/* Nederlands getal naar float; null = leeg, false = geen getal */
function vapp_getal($t) {
    $t = preg_replace('/[\s€\x{00A0}]/u', '', (string) $t);
    if ($t === '') return null;
    if (strpos($t, ',') !== false) $t = str_replace(',', '.', str_replace('.', '', $t));
    elseif (preg_match('/^-?[1-9]\d{0,2}(\.\d{3})+$/', $t)) $t = str_replace('.', '', $t);
    return preg_match('/^-?\d{1,9}(\.\d+)?$/', $t) ? round((float) $t, 2) : false;
}
function vapp_nl($g, $dec = null) {
    if ($g === null || $g === '') return '';
    $g = (float) $g;
    if ($dec === null) { $t = number_format($g, 2, ',', ''); return strpos($t, ',') !== false ? rtrim(rtrim($t, '0'), ',') : $t; }
    return number_format($g, $dec, ',', '.');
}
function vapp_euro($g) { return $g === null || $g === '' ? '' : '€ ' . vapp_nl($g, 2); }
function vapp_is_datum($d) { return preg_match('/^(\d{4})-(\d\d)-(\d\d)$/', $d, $m) && checkdate((int) $m[2], (int) $m[3], (int) $m[1]); }
function vapp_datum($d) {
    if ($d === wp_date('Y-m-d')) return 'Vandaag';
    [$j, $m, $dag] = explode('-', $d);
    return (int) $dag . ' ' . ['jan', 'feb', 'mrt', 'apr', 'mei', 'jun', 'jul', 'aug', 'sep', 'okt', 'nov', 'dec'][$m - 1] . ' ' . $j;
}
function vapp_naam($id) {
    static $c = [];
    return $c[$id] = $c[$id] ?? (($u = get_userdata($id)) ? $u->display_name : 'Verwijderde gebruiker');
}

/* ---------- lezen ---------- */
/* zonder recht 'klussen' alleen klussen waarop je staat ingepland */
function vapp_klus_waar() {
    global $wpdb;
    if (vapp_kan('klussen')) return '1=1';
    return $wpdb->prepare('id IN (SELECT a.klus_id FROM ' . vapp_t('afspraken') . ' a JOIN ' . vapp_t('afspraak_mensen') . ' m ON m.afspraak_id=a.id WHERE a.weg=0 AND m.user_id=%d)', get_current_user_id());
}
function vapp_klus($id, $altijd = false) { global $wpdb; return $wpdb->get_row($wpdb->prepare('SELECT * FROM ' . vapp_t('klussen') . ' WHERE id=%d', $id) . ' AND ' . ($altijd ? '1=1' : vapp_klus_waar())); }
/* gekozen of nieuw getypte klus uit het formulier; false = opslaan mislukt */
function vapp_kies_klus($oud = 0) {
    $nieuw = mb_substr(sanitize_text_field(vapp_in('nieuwe_klus')), 0, 190);
    if ($nieuw !== '' && vapp_kan('klussen_maken')) return vapp_nieuwe_klus($nieuw, mb_substr(sanitize_text_field(vapp_in('adres')), 0, 190)) ?: false;
    $k = (int) vapp_in('klus_id');
    return $k && ($k === $oud || vapp_klus($k)) ? $k : 0;
}
function vapp_klussen($klaar = 0) { global $wpdb; return $wpdb->get_results($wpdb->prepare('SELECT * FROM ' . vapp_t('klussen') . ' WHERE klaar=%d', $klaar) . ' AND ' . vapp_klus_waar() . ' ORDER BY id DESC LIMIT 500'); }
function vapp_mag_klus($k) { return vapp_kan('plannen') || (vapp_kan('klussen_maken') && (int) $k->user_id === get_current_user_id()); }
function vapp_uitpakken($r) { $r->velden = json_decode($r->velden, true) ?: []; return $r; }
function vapp_regel($id) {
    global $wpdb;
    $r = $wpdb->get_row($wpdb->prepare('SELECT * FROM ' . vapp_t('regels') . ' WHERE id=%d', $id));
    if (!$r || !in_array($r->soort, vapp_ziet_soorten(), true)) return null;
    if ((!vapp_kan('alles_zien') && (int) $r->user_id !== get_current_user_id()) || ($r->weg && !vapp_kan('prullenbak'))) return null;
    return vapp_uitpakken($r);
}
/* WHERE-deel van een filter; rechten zitten hierin, dus gelden voor lijsten, totalen en export */
function vapp_waar($f) {
    global $wpdb;
    $w = [$wpdb->prepare('r.weg=%d', empty($f['weg']) ? 0 : 1)];
    $w[] = "r.soort IN ('" . implode("','", vapp_ziet_soorten() ?: ['-']) . "')";
    if (!vapp_kan('alles_zien')) $w[] = $wpdb->prepare('r.user_id=%d', get_current_user_id());
    elseif (!empty($f['wie'])) $w[] = $wpdb->prepare('r.user_id=%d', $f['wie']);
    if (!empty($f['soort'])) $w[] = $wpdb->prepare('r.soort=%s', $f['soort']);
    if (!empty($f['klus'])) $w[] = $wpdb->prepare('r.klus_id=%d', $f['klus']);
    if (!empty($f['van'])) $w[] = $wpdb->prepare('r.datum>=%s', $f['van']);
    if (!empty($f['tot'])) $w[] = $wpdb->prepare('r.datum<=%s', $f['tot']);
    if (!empty($f['open'])) $w[] = "r.soort='bon' AND (r.bedrag IS NULL OR r.btw IS NULL OR r.titel='')";
    if (isset($f['q']) && $f['q'] !== '') { $l = '%' . $wpdb->esc_like($f['q']) . '%'; $w[] = $wpdb->prepare('(r.zoek LIKE %s OR k.naam LIKE %s)', $l, $l); }
    return implode(' AND ', $w);
}
function vapp_regels($f, $max = 200) {
    global $wpdb;
    $rs = $wpdb->get_results('SELECT r.*, k.naam AS klus, (SELECT COUNT(*) FROM ' . vapp_t('bestanden') . ' b WHERE b.regel_id=r.id AND b.weg=0) AS bijlagen FROM ' . vapp_t('regels') . ' r LEFT JOIN ' . vapp_t('klussen')
        . ' k ON k.id=r.klus_id WHERE ' . vapp_waar($f) . ' ORDER BY r.datum DESC, r.id DESC' . ($max ? ' LIMIT ' . (int) $max : ''));
    return array_map('vapp_uitpakken', $rs);
}
function vapp_totalen($f) {
    global $wpdb;
    return $wpdb->get_results('SELECT r.soort, COUNT(*) AS n, SUM(r.aantal) AS aantal, SUM(r.bedrag) AS bedrag, SUM(r.btw) AS btw FROM ' . vapp_t('regels') . ' r LEFT JOIN ' . vapp_t('klussen')
        . ' k ON k.id=r.klus_id WHERE ' . vapp_waar($f) . ' GROUP BY r.soort', OBJECT_K);
}
function vapp_bestanden($regel) { global $wpdb; return $wpdb->get_results($wpdb->prepare('SELECT * FROM ' . vapp_t('bestanden') . ' WHERE regel_id=%d AND weg=0 ORDER BY id', $regel)); }
function vapp_is_open($r) { return $r->soort === 'bon' && ($r->bedrag === null || $r->btw === null || $r->titel === ''); }

/* ---------- bestanden ---------- */
/* Buiten de mediabibliotheek, in een map met een niet te raden naam en zonder uitvoerbare extensies.
   Nog veiliger: zet in wp-config.php  define('VAPP_OPSLAG', '/pad/buiten/de/website'); */
function vapp_opslag() {
    if (defined('VAPP_OPSLAG')) $d = untrailingslashit(VAPP_OPSLAG);
    else {
        $n = get_option('vapp_map');
        if (!$n) { $n = 'vasch-app-' . bin2hex(random_bytes(12)); add_option('vapp_map', $n, '', false); $n = get_option('vapp_map'); }
        $d = WP_CONTENT_DIR . '/' . $n;
    }
    if (!is_dir($d)) wp_mkdir_p($d);
    if (is_dir($d) && !file_exists($d . '/.htaccess')) {
        @file_put_contents($d . '/.htaccess', "<IfModule mod_authz_core.c>\nRequire all denied\n</IfModule>\n<IfModule !mod_authz_core.c>\nDeny from all\n</IfModule>\n");
        @file_put_contents($d . '/index.php', "<?php\n");
    }
    return $d;
}
function vapp_mimes() { return ['image/jpeg' => 'jpg', 'image/png' => 'png', 'image/webp' => 'webp', 'image/heic' => 'heic', 'image/heif' => 'heif', 'application/pdf' => 'pdf']; }

/* Controleert de geüploade bestanden; geeft [lijst, foutmelding] */
function vapp_uploads() {
    $uit = [];
    $f = $_FILES['bestanden'] ?? null;
    if (!$f || !is_array($f['name'])) return [$uit, ''];
    foreach ($f['name'] as $i => $naam) {
        if ($f['error'][$i] === UPLOAD_ERR_NO_FILE) continue;
        $naam = sanitize_text_field(wp_unslash($naam));
        if (in_array($f['error'][$i], [UPLOAD_ERR_INI_SIZE, UPLOAD_ERR_FORM_SIZE], true) || $f['size'][$i] > VAPP_MAX_MB * MB_IN_BYTES) return [[], "“{$naam}” is te groot."];
        if ($f['error'][$i] !== UPLOAD_ERR_OK || !is_uploaded_file($f['tmp_name'][$i])) return [[], "“{$naam}” is niet goed aangekomen. Probeer het opnieuw."];
        $fi = finfo_open(FILEINFO_MIME_TYPE);
        $mime = (string) finfo_file($fi, $f['tmp_name'][$i]);
        if (!isset(vapp_mimes()[$mime])) return [[], "“{$naam}” is geen foto of pdf."];
        $uit[] = ['tmp' => $f['tmp_name'][$i], 'naam' => mb_substr($naam, 0, 180), 'mime' => $mime, 'grootte' => (int) $f['size'][$i], 'sha' => hash_file('sha256', $f['tmp_name'][$i])];
    }
    return [$uit, ''];
}
function vapp_bewaar_bestanden($regel, $lijst) {
    global $wpdb;
    $map = vapp_opslag(); $jaar = wp_date('Y');
    if ($lijst && !wp_mkdir_p("$map/$jaar")) return false;
    foreach ($lijst as $b) {
        /* zelfde bestand al bij deze regel (opnieuw verstuurd na wegvallend bereik): overslaan */
        if ($wpdb->get_var($wpdb->prepare('SELECT id FROM ' . vapp_t('bestanden') . ' WHERE regel_id=%d AND sha=%s AND weg=0', $regel, $b['sha']))) continue;
        $pad = $jaar . '/' . bin2hex(random_bytes(16)) . '.bestand';
        if (!move_uploaded_file($b['tmp'], "$map/$pad")) return false;
        $ok = $wpdb->insert(vapp_t('bestanden'), ['regel_id' => $regel, 'naam' => $b['naam'], 'mime' => $b['mime'], 'grootte' => $b['grootte'], 'sha' => $b['sha'], 'pad' => $pad, 'gemaakt' => current_time('mysql')]);
        if (!$ok) { @unlink("$map/$pad"); return false; }
    }
    return true;
}
function vapp_toon_bestand($id) {
    global $wpdb;
    $b = $wpdb->get_row($wpdb->prepare('SELECT * FROM ' . vapp_t('bestanden') . ' WHERE id=%d', $id));
    $pad = $b ? vapp_opslag() . '/' . $b->pad : '';
    if (!$b || !vapp_regel((int) $b->regel_id) || !is_file($pad)) { status_header(404); vapp_fout('Dit bestand bestaat niet of is niet van jou.'); return; }
    while (ob_get_level()) ob_end_clean();
    header('Content-Type: ' . $b->mime);
    header('Content-Length: ' . filesize($pad));
    header('Cache-Control: private, max-age=86400');
    header("Content-Security-Policy: default-src 'none'; style-src 'unsafe-inline'; img-src 'self'");
    header('Content-Disposition: ' . (preg_match('/hei[cf]$/', $b->mime) ? 'attachment' : 'inline') . '; filename="' . vapp_bestandsnaam(pathinfo($b->naam, PATHINFO_FILENAME)) . '.' . vapp_mimes()[$b->mime] . '"');
    readfile($pad);
}
function vapp_bestandsnaam($t) { $t = trim(preg_replace('/[^a-z0-9]+/', '-', strtolower(remove_accents((string) $t))), '-'); return $t === '' ? 'bestand' : substr($t, 0, 60); }

/* ---------- opslaan ---------- */
function vapp_wil_json() { return ($_SERVER['HTTP_X_VAPP'] ?? '') === '1'; }
function vapp_antwoord_fout($tekst, $code = 422, $extra = []) {
    status_header($code);
    if (vapp_wil_json()) { header('Content-Type: application/json; charset=utf-8'); echo wp_json_encode(['fout' => $tekst] + $extra); return; }
    vapp_fout($tekst);
}
function vapp_klaar($url, $melding) {
    set_transient('vapp_flits_' . get_current_user_id(), $melding, 60);
    if (vapp_wil_json()) { header('Content-Type: application/json; charset=utf-8'); echo wp_json_encode(['naar' => $url]); return; }
    wp_safe_redirect($url);
}
function vapp_nieuwe_klus($naam, $adres = '', $notitie = '') {
    global $wpdb;
    $id = (int) $wpdb->get_var($wpdb->prepare('SELECT id FROM ' . vapp_t('klussen') . ' WHERE naam=%s AND adres=%s AND klaar=0', $naam, $adres));
    if ($id) return $id;
    return $wpdb->insert(vapp_t('klussen'), ['naam' => $naam, 'adres' => $adres, 'notitie' => $notitie, 'user_id' => get_current_user_id(), 'gemaakt' => current_time('mysql')]) ? (int) $wpdb->insert_id : 0;
}
function vapp_bewaar_klus($k) {
    global $wpdb;
    $naam = mb_substr(sanitize_text_field(vapp_in('naam')), 0, 190);
    if ($naam === '') { vapp_antwoord_fout('Vul een naam in voor de klus.'); return; }
    $adres = mb_substr(sanitize_text_field(vapp_in('adres')), 0, 190); $notitie = sanitize_textarea_field(vapp_in('notitie'));
    if ($k) $id = $wpdb->update(vapp_t('klussen'), ['naam' => $naam, 'adres' => $adres, 'notitie' => $notitie, 'klaar' => vapp_in('klaar') === '1' ? 1 : 0], ['id' => $k->id]) === false ? 0 : (int) $k->id;
    else $id = vapp_nieuwe_klus($naam, $adres, $notitie);
    if (!$id) { vapp_antwoord_fout('Opslaan is niet gelukt. Probeer het opnieuw.', 500); return; }
    vapp_klaar(vapp_url("klus/$id"), 'Klus opgeslagen.');
}
function vapp_bewaar_regel($soort, $r) {
    global $wpdb;
    $def = vapp_soorten()[$soort]; $t = vapp_t('regels');
    $uid = vapp_in('uid');
    if (!$r) {
        if (!preg_match('/^[a-f0-9]{32}$/', $uid)) $uid = bin2hex(random_bytes(16));
        /* zelfde formulier nog eens verstuurd: bijwerken in plaats van dubbel opslaan */
        $id = $wpdb->get_var($wpdb->prepare("SELECT id FROM $t WHERE uid=%s", $uid));
        if ($id) { $r = vapp_regel((int) $id); if (!$r || $r->soort !== $soort || !vapp_mag_wijzig($r)) { vapp_antwoord_fout('Dit formulier is al gebruikt. Begin opnieuw.'); return; } }
    }
    $datum = vapp_in('datum');
    if (!vapp_is_datum($datum)) { vapp_antwoord_fout('Vul een geldige datum in.'); return; }

    $w = [];
    foreach ($def['velden'] as $k => $v) {
        $x = vapp_in($k);
        if ($v[1] === 'getal') {
            $x = vapp_getal($x);
            if ($x === false) { vapp_antwoord_fout("“{$v[0]}” is geen geldig getal."); return; }
            if ($x !== null && $x < 0 && !in_array($k, ['bedrag', 'btw'], true)) { vapp_antwoord_fout("“{$v[0]}” kan niet negatief zijn."); return; }
        } elseif ($v[1] === 'keuze') { if (!isset($v['opties'][$x])) $x = (string) array_key_first($v['opties']); }
        elseif ($v[1] === 'lang') $x = mb_substr(sanitize_textarea_field($x), 0, 5000);
        else $x = mb_substr(sanitize_text_field($x), 0, 190);
        $w[$k] = $x;
    }
    if ($soort === 'km') {
        if ($w['begin'] !== null && $w['eind'] !== null) {
            if ($w['eind'] < $w['begin']) { vapp_antwoord_fout('De eindstand is lager dan de beginstand.'); return; }
            $w['aantal'] = $w['eind'] - $w['begin'];
        }
        if ($w['aantal'] === null) { vapp_antwoord_fout('Vul het aantal km in, of de begin- en eindstand.'); return; }
        $w['kenteken'] = strtoupper($w['kenteken']);
        if ($w['kenteken'] !== '') update_user_meta(get_current_user_id(), 'vapp_kenteken', $w['kenteken']);
    }
    if ($soort === 'uren' && $w['aantal'] !== null && ($w['aantal'] <= 0 || $w['aantal'] > 24)) { vapp_antwoord_fout('Het aantal uren moet tussen 0 en 24 liggen.'); return; }
    if ($soort === 'bon' && $w['bedrag'] !== null) {
        if (in_array($w['tarief'], ['0', 'verlegd'], true)) $w['btw'] = 0.0;
        elseif ($w['btw'] === null && $w['tarief'] !== 'gemengd') $w['btw'] = round($w['bedrag'] * $w['tarief'] / (100 + $w['tarief']), 2);
        if ($w['btw'] !== null && (abs($w['btw']) > abs($w['bedrag']) || $w['btw'] * $w['bedrag'] < 0)) { vapp_antwoord_fout('Het btw-bedrag klopt niet bij het totaalbedrag.'); return; }
    }
    if ($soort === 'materiaal') $w['bedrag'] = $w['prijs'] === null || $w['aantal'] === null ? null : round($w['prijs'] * $w['aantal'], 2);
    foreach ($def['velden'] as $k => $v) if (!empty($v['verplicht']) && ($w[$k] === null || $w[$k] === '')) { vapp_antwoord_fout("Vul “{$v[0]}” in."); return; }

    [$bestanden, $fout] = isset($def['bestand']) ? vapp_uploads() : [[], ''];
    if ($fout) { vapp_antwoord_fout($fout); return; }
    if ($soort === 'bon' && !$r && !$bestanden) { vapp_antwoord_fout('Voeg een foto of pdf van de bon toe.'); return; }

    $klus = vapp_kies_klus($r ? (int) $r->klus_id : 0);
    if ($klus === false) { vapp_antwoord_fout('De klus kon niet worden opgeslagen.', 500); return; }

    $rij = ['klus_id' => $klus, 'datum' => $datum, 'titel' => $w['titel'] ?? '', 'aantal' => $w['aantal'] ?? null, 'bedrag' => $w['bedrag'] ?? null, 'btw' => $w['btw'] ?? null,
        'velden' => wp_json_encode(array_diff_key($w, array_flip(['titel', 'aantal', 'bedrag', 'btw'])), JSON_UNESCAPED_UNICODE),
        'zoek' => implode(' ', array_filter(array_map(function ($x) { return is_float($x) ? vapp_nl($x) : (string) $x; }, $w), 'strlen')),
        'gewijzigd' => current_time('mysql')];
    if ($r) { $ok = $wpdb->update($t, $rij, ['id' => $r->id]) !== false; $id = (int) $r->id; }
    else { $ok = $wpdb->insert($t, $rij + ['uid' => $uid, 'soort' => $soort, 'user_id' => get_current_user_id(), 'gemaakt' => current_time('mysql')]); $id = (int) $wpdb->insert_id; }
    if (!$ok) { vapp_antwoord_fout('Opslaan is niet gelukt. Probeer het opnieuw.', 500); return; }
    if (!vapp_bewaar_bestanden($id, $bestanden)) {
        if (!$r && !vapp_bestanden($id)) $wpdb->delete($t, ['id' => $id]);
        vapp_antwoord_fout('Het bestand kon niet worden bewaard. Probeer het opnieuw.', 500); return;
    }
    $houd = array_map('intval', (array) ($_POST['bestand_weg'] ?? []));
    foreach ($r ? $houd : [] as $b) $wpdb->update(vapp_t('bestanden'), ['weg' => 1], ['id' => $b, 'regel_id' => $id]);

    $melding = $def['naam'] . ' opgeslagen.';
    if ($soort === 'bon' && vapp_dubbel($id)) $melding .= ' Let op: deze bon lijkt al eerder te zijn toegevoegd.';
    vapp_klaar($r ? vapp_url("$soort/$id") : ($klus && vapp_in('terug') === 'klus' ? vapp_url("klus/$klus") : vapp_url()), $melding);
}
/* zelfde bestand, of zelfde leverancier + datum + bedrag */
function vapp_dubbel($id) {
    global $wpdb; $t = vapp_t('regels'); $b = vapp_t('bestanden');
    return $wpdb->get_var($wpdb->prepare("SELECT r2.id FROM $t r1 JOIN $t r2 ON r2.id<>r1.id AND r2.soort='bon' AND r2.weg=0 AND r2.titel=r1.titel AND r2.datum=r1.datum AND r2.bedrag=r1.bedrag WHERE r1.id=%d AND r1.titel<>'' LIMIT 1", $id))
        || $wpdb->get_var($wpdb->prepare("SELECT b2.id FROM $b b1 JOIN $b b2 ON b2.sha=b1.sha AND b2.regel_id<>b1.regel_id AND b2.weg=0 JOIN $t r ON r.id=b2.regel_id AND r.weg=0 WHERE b1.regel_id=%d AND b1.weg=0 LIMIT 1", $id));
}
/* Nooit echt wissen: bonnen vallen onder de bewaarplicht van 7 jaar. Alleen de beheerder kan terugzetten. */
function vapp_zet_weg($r, $weg) {
    global $wpdb;
    $ok = $wpdb->update(vapp_t('regels'), ['weg' => $weg ? 1 : 0, 'gewijzigd' => current_time('mysql')], ['id' => $r->id]);
    if ($ok === false) { vapp_antwoord_fout('Dat is niet gelukt. Probeer het opnieuw.', 500); return; }
    vapp_klaar($weg ? vapp_url('overzicht') : vapp_url("$r->soort/$r->id"), $weg ? 'Verplaatst naar de prullenbak.' : 'Teruggezet.');
}
