<?php
if (!defined('ABSPATH')) exit;

function vapp_ic($n) {
    $p = [
        'bon' => '<path d="M6 3h12v18l-3-2-3 2-3-2-3 2zM9 8h6M9 12h6"/>',
        'uren' => '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
        'km' => '<path d="M4 16v-4l2-5h12l2 5v4zM4 12h16"/><circle cx="7.5" cy="17" r="2"/><circle cx="16.5" cy="17" r="2"/>',
        'materiaal' => '<path d="M12 3l8 4.5v9L12 21l-8-4.5v-9zM4 7.5l8 4.5 8-4.5M12 12v9"/>',
        'installatie' => '<path d="M13 3L6 13h5l-1 8 8-11h-6z"/>',
        'start' => '<path d="M4 11l8-7 8 7v9h-5v-6H9v6H4z"/>',
        'lijst' => '<path d="M8 6h12M8 12h12M8 18h12M4 6h.01M4 12h.01M4 18h.01"/>',
        'klus' => '<path d="M4 8h16v11H4zM9 8V5h6v3M4 13h16"/>',
        'agenda' => '<path d="M4 6h16v14H4zM4 10.5h16M8 3.5v4M16 3.5v4"/>',
        'meer' => '<path d="M5 12h.01M12 12h.01M19 12h.01"/>',
        'camera' => '<path d="M4 8h4l1.5-3h5L16 8h4v11H4z"/><circle cx="12" cy="13" r="3.5"/>',
        'clip' => '<path d="M8 12l6-6a3 3 0 014 4l-8 8a5 5 0 01-7-7l7-7"/>',
    ];
    return '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true">' . $p[$n] . '</svg>';
}

/* ---------- raamwerk ---------- */
function vapp_kop($titel, $actief = '-', $terug = '', $klas = '') {
    header('Content-Type: text/html; charset=utf-8');
    $a = plugins_url('assets/', VAPP_DIR . '/vasch-app.php');
    $in = is_user_logged_in() && vapp_mag();
    echo '<!doctype html><html lang="nl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'
        . '<title>' . esc_html($titel === VAPP_NAAM ? 'Inloggen' : $titel) . ' | ' . VAPP_NAAM . '</title><meta name="robots" content="noindex,nofollow"><meta name="theme-color" content="#0b3d2c">'
        . '<meta name="apple-mobile-web-app-title" content="' . VAPP_NAAM . '"><meta name="mobile-web-app-capable" content="yes"><meta name="format-detection" content="telephone=no">'
        . '<link rel="manifest" href="' . esc_url(vapp_url('manifest.json')) . '" crossorigin="use-credentials"><link rel="icon" href="' . esc_url($a . 'favicon-64.png') . '"><link rel="apple-touch-icon" href="' . esc_url($a . 'apple-touch-icon.png') . '">'
        . '<link rel="stylesheet" href="' . esc_url($a . 'app.css?v=' . VAPP_VER) . '"><script defer src="' . esc_url($a . 'app.js?v=' . VAPP_VER) . '"></script></head><body>';
    if ($in) {
        echo '<nav class="nav" aria-label="Hoofdmenu">';
        $items = ['' => ['Start', 'start'], 'agenda' => ['Agenda', 'agenda'], 'klussen' => ['Klussen', 'klus'], 'overzicht' => ['Overzicht', 'lijst'], 'meer' => ['Meer', 'meer']];
        if (!vapp_kan('agenda')) unset($items['agenda'], $items['klussen']);
        foreach ($items as $p => $n)
            echo '<a href="' . esc_url(vapp_url($p)) . '"' . ($actief === $p ? ' aria-current="page"' : '') . '>' . vapp_ic($n[1]) . $n[0] . '</a>';
        echo '</nav>';
    }
    echo '<main class="' . trim(($in ? 'm ' : 'm m-login ') . $klas) . '">';
    if ($terug) echo '<a class="terug" href="' . esc_url($terug) . '">Terug</a>';
    echo '<h1>' . esc_html($titel) . '</h1>';
    if ($in && ($f = get_transient('vapp_flits_' . get_current_user_id()))) {
        delete_transient('vapp_flits_' . get_current_user_id());
        echo '<p class="flits" role="status">' . esc_html($f) . '</p>';
    }
}
function vapp_voet() { echo '</main></body></html>'; }
function vapp_fout($tekst) {
    vapp_kop('Dat lukt niet');
    echo '<p>' . esc_html($tekst) . '</p><p><a class="btn btn-lijn" href="' . esc_url(vapp_url()) . '">Naar start</a></p>';
    vapp_voet();
}
function vapp_nonce() { return '<input type="hidden" name="_n" value="' . esc_attr(wp_create_nonce('vapp')) . '">'; }

/* ---------- inloggen ---------- */
function vapp_scherm_login($post) {
    $fout = '';
    if ($post && isset($_POST['login'])) {
        $u = wp_signon(['user_login' => vapp_in('login'), 'user_password' => (string) ($_POST['ww'] ?? ''), 'remember' => true], is_ssl());
        if (!is_wp_error($u)) { wp_safe_redirect(vapp_url(vapp_pad() === 'uitloggen' ? '' : vapp_pad())); return; }
        $fout = 'De inlognaam of het wachtwoord klopt niet.';
    } elseif ($post) {
        vapp_antwoord_fout('Je bent uitgelogd. Log in een nieuw tabblad in en verstuur dit formulier daarna opnieuw.', 401); return;
    }
    vapp_kop(VAPP_NAAM, '-');
    echo '<p>Van Asch Elektrotechniek</p>';
    if ($fout) echo '<p class="fout" role="alert">' . esc_html($fout) . '</p>';
    echo '<form method="post" class="form"><label>E-mailadres of inlognaam<input name="login" autocomplete="username" autocapitalize="none" required value="' . esc_attr(vapp_in('login')) . '"></label>'
        . '<label>Wachtwoord<input type="password" name="ww" autocomplete="current-password" required></label><button class="btn btn-geel">Inloggen</button></form>'
        . '<p><a href="' . esc_url(wp_lostpassword_url(vapp_url())) . '">Wachtwoord vergeten</a></p>';
    vapp_voet();
}

/* ---------- lijst ---------- */
function vapp_waarde($r) {
    if ($r->soort === 'bon') return $r->bedrag === null ? 'Bedrag invullen' : vapp_euro($r->bedrag);
    if ($r->soort === 'uren') return vapp_nl($r->aantal) . ' uur';
    if ($r->soort === 'km') return vapp_nl($r->aantal) . ' km';
    if ($r->soort === 'materiaal') return vapp_nl($r->aantal) . ' ' . (['stuk' => 'st.', 'meter' => 'm', 'rol' => 'rol', 'doos' => 'doos'][$r->velden['eenheid'] ?? ''] ?? '');
    return vapp_soorten()['installatie']['velden']['type']['opties'][$r->velden['type'] ?? ''] ?? '';
}
function vapp_lijst($rs, $leeg, $metklus = true) {
    if (!$rs) { echo '<p class="leeg">' . esc_html($leeg) . '</p>'; return; }
    $dag = '';
    foreach ($rs as $r) {
        if ($r->datum !== $dag) { echo ($dag ? '</ul>' : '') . '<h3 class="dag">' . esc_html(vapp_datum($r->datum)) . '</h3><ul class="lijst">'; $dag = $r->datum; }
        $def = vapp_soorten()[$r->soort];
        $titel = $r->soort === 'km' ? ($r->velden['van'] ?? '') . ' naar ' . $r->titel : ($r->titel ?: $def['naam']);
        $sub = array_filter([$titel === $def['naam'] ? '' : $def['naam'], $metklus ? $r->klus : '', vapp_kan('alles_zien') && (int) $r->user_id !== get_current_user_id() ? vapp_naam($r->user_id) : '',
            $r->soort === 'bon' && ($r->velden['betaald'] ?? '') === 'prive' ? 'privé betaald' : '', $r->soort === 'bon' && !$r->bijlagen ? 'geen foto' : '']);
        echo '<li><a href="' . esc_url(vapp_url("$r->soort/$r->id")) . '">' . vapp_ic($r->soort) . '<span class="t"><b>' . esc_html($titel) . '</b><small>' . esc_html(implode(', ', $sub)) . '</small></span>'
            . '<span class="w' . (vapp_is_open($r) ? ' open' : '') . '">' . esc_html(vapp_is_open($r) && $r->bedrag !== null ? 'Aanvullen' : vapp_waarde($r)) . '</span></a></li>';
    }
    echo '</ul>';
}
function vapp_totaalblok($t) {
    $uit = [];
    if (isset($t['bon'])) { $uit[] = ['Bonnen incl. btw', vapp_euro($t['bon']->bedrag ?? 0)]; $uit[] = ['Waarvan btw', vapp_euro($t['bon']->btw ?? 0)]; }
    if (isset($t['uren'])) $uit[] = ['Uren', vapp_nl($t['uren']->aantal)];
    if (isset($t['km'])) $uit[] = ['Kilometers', vapp_nl($t['km']->aantal)];
    if (isset($t['materiaal'])) $uit[] = ['Materiaal excl. btw', vapp_euro($t['materiaal']->bedrag ?? 0)];
    if (isset($t['installatie'])) $uit[] = ['Installaties', $t['installatie']->n];
    if (!$uit) return;
    echo '<dl class="totaal">';
    foreach ($uit as $u) echo '<div><dt>' . esc_html($u[0]) . '</dt><dd>' . esc_html($u[1]) . '</dd></div>';
    echo '</dl>';
}
function vapp_knoppen($klus = 0) {
    $a = $klus ? ['klus' => $klus] : [];
    if (vapp_maakt('bon')) echo '<a class="btn btn-geel btn-groot" href="' . esc_url(vapp_url('bon/nieuw', $a)) . '">' . vapp_ic('camera') . 'Bon toevoegen</a>';
    echo '<div class="snel">';
    foreach (vapp_soorten() as $k => $s) if ($k !== 'bon' && vapp_maakt($k)) echo '<a href="' . esc_url(vapp_url("$k/nieuw", $a)) . '">' . vapp_ic($k) . esc_html($s['naam']) . '</a>';
    echo '</div>';
}

/* ---------- schermen ---------- */
function vapp_scherm_start() {
    vapp_kop('Hoi ' . (wp_get_current_user()->first_name ?: wp_get_current_user()->display_name), '');
    vapp_knoppen();
    if (vapp_kan('agenda')) {
        $d = wp_date('Y-m-d'); $xs = vapp_afspraken("$d 00:00:00", vapp_dagen($d, 1) . ' 00:00:00');
        echo '<h2>Vandaag</h2>';
        if ($xs) vapp_afspraaklijst($xs, $d); else echo '<p class="leeg">Niets gepland. <a href="' . esc_url(vapp_url('agenda')) . '">Bekijk de week</a></p>';
    }
    if ($open = vapp_regels(['open' => 1], 20)) { echo '<h2>Nog aanvullen</h2>'; vapp_lijst($open, ''); }
    echo '<h2>Laatst toegevoegd</h2>';
    vapp_lijst(vapp_regels([], 12), 'Nog niets toegevoegd.');
    vapp_voet();
}
function vapp_kwartalen() {
    $u = []; $j = (int) wp_date('Y'); $k = (int) ceil(wp_date('n') / 3);
    for ($i = 0; $i < 8; $i++) {
        $van = sprintf('%d-%02d-01', $j, $k * 3 - 2);
        $u["$j-$k"] = ["Kwartaal $k van $j", $van, date('Y-m-t', strtotime(sprintf('%d-%02d-01', $j, $k * 3)))];
        if (--$k < 1) { $k = 4; $j--; }
    }
    return $u;
}
function vapp_scherm_overzicht() {
    $kw = vapp_kwartalen(); $p = vapp_in('periode', $_GET);
    $f = ['soort' => vapp_in('soort', $_GET), 'wie' => (int) vapp_in('wie', $_GET), 'q' => vapp_in('q', $_GET), 'weg' => vapp_kan('prullenbak') && vapp_in('weg', $_GET) === '1'];
    if (!isset(vapp_soorten()[$f['soort']])) $f['soort'] = '';
    if ($p === 'maand') { $f['van'] = wp_date('Y-m-01'); $f['tot'] = wp_date('Y-m-t'); }
    elseif (isset($kw[$p])) { $f['van'] = $kw[$p][1]; $f['tot'] = $kw[$p][2]; }
    vapp_kop($f['weg'] ? 'Prullenbak' : 'Overzicht', $f['weg'] ? 'meer' : 'overzicht');
    echo '<form class="filter" method="get" action="' . esc_url(vapp_url('overzicht')) . '">' . ($f['weg'] ? '<input type="hidden" name="weg" value="1">' : '')
        . '<label class="breed">Zoeken<input type="search" name="q" value="' . esc_attr($f['q']) . '" placeholder="Leverancier, klus, serienummer"></label><label>Soort<select name="soort"><option value="">Alles</option>';
    foreach (vapp_soorten() as $k => $s) if (in_array($k, vapp_ziet_soorten(), true)) echo '<option value="' . $k . '"' . selected($f['soort'], $k, false) . '>' . esc_html($s['meer']) . '</option>';
    echo '</select></label><label>Periode<select name="periode"><option value="">Alles</option><option value="maand"' . selected($p, 'maand', false) . '>Deze maand</option>';
    foreach ($kw as $k => $x) echo '<option value="' . $k . '"' . selected($p, $k, false) . '>' . esc_html($x[0]) . '</option>';
    echo '</select></label>';
    if (vapp_kan('alles_zien')) {
        global $wpdb;
        $ids = $wpdb->get_col('SELECT DISTINCT user_id FROM ' . vapp_t('regels'));
        if (count($ids) > 1) {
            echo '<label>Wie<select name="wie"><option value="">Iedereen</option>';
            foreach ($ids as $i) echo '<option value="' . (int) $i . '"' . selected($f['wie'], (int) $i, false) . '>' . esc_html(vapp_naam($i)) . '</option>';
            echo '</select></label>';
        }
    }
    echo '<button class="btn btn-lijn">Toon</button></form>';
    vapp_totaalblok(vapp_totalen($f));
    $rs = vapp_regels($f, 300);
    vapp_lijst($rs, $f['weg'] ? 'De prullenbak is leeg.' : 'Niets gevonden met deze filters.');
    if (count($rs) === 300) echo '<p class="leeg">Alleen de laatste 300 staan hier. Kies een periode om verder terug te kijken.</p>';
    vapp_voet();
}
function vapp_scherm_klussen() {
    $klaar = vapp_in('klaar', $_GET) === '1';
    vapp_kop($klaar ? 'Afgeronde klussen' : 'Klussen', 'klussen', $klaar ? vapp_url('klussen') : '');
    if (!$klaar && vapp_kan('klussen_maken')) echo '<a class="btn btn-geel btn-groot" href="' . esc_url(vapp_url('klus/nieuw')) . '">Klus toevoegen</a>';
    $ks = vapp_klussen($klaar ? 1 : 0);
    if (!$ks) echo '<p class="leeg">' . ($klaar ? 'Nog geen afgeronde klussen.' : 'Nog geen lopende klussen.') . '</p>';
    else {
        echo '<ul class="lijst">';
        foreach ($ks as $k) echo '<li><a href="' . esc_url(vapp_url("klus/$k->id")) . '">' . vapp_ic('klus') . '<span class="t"><b>' . esc_html($k->naam) . '</b><small>' . esc_html($k->adres) . '</small></span></a></li>';
        echo '</ul>';
    }
    if (!$klaar) echo '<p><a href="' . esc_url(vapp_url('klussen', ['klaar' => '1'])) . '">Afgeronde klussen</a></p>';
    vapp_voet();
}
function vapp_scherm_klus($k) {
    vapp_kop($k->naam, 'klussen', vapp_url('klussen'));
    if ($k->adres) echo '<p><a href="' . esc_url('https://www.google.com/maps/search/?api=1&query=' . rawurlencode($k->adres)) . '" target="_blank" rel="noopener noreferrer">' . esc_html($k->adres) . '</a></p>';
    if ($k->notitie) echo '<p>' . nl2br(esc_html($k->notitie)) . '</p>';
    if ($k->klaar) echo '<p class="flits">Deze klus is afgerond.</p>'; else vapp_knoppen((int) $k->id);
    if (vapp_kan('agenda')) {
        $xs = vapp_afspraken(wp_date('Y-m-d 00:00:00'), '2100-01-01', ['klus' => $k->id]);
        echo '<h2>Gepland</h2>';
        if (!$xs) echo '<p class="leeg">Niets gepland.</p>';
        foreach (array_slice($xs, 0, 10) as $x) { $d = substr($x->start, 0, 10); echo '<h3 class="dag">' . esc_html(ucfirst(vapp_dagnaam($d)) . ' ' . vapp_datum_vol($d)) . '</h3>'; vapp_afspraaklijst([$x], $d); }
        if (!$k->klaar && vapp_kan('agenda_zelf')) echo '<p><a class="btn btn-lijn" href="' . esc_url(vapp_url('agenda/nieuw', ['klus' => (string) $k->id])) . '">Deze klus inplannen</a></p>';
        echo '<h2>Geregistreerd</h2>';
    }
    vapp_totaalblok(vapp_totalen(['klus' => $k->id]));
    vapp_lijst(vapp_regels(['klus' => $k->id], 500), 'Nog niets geregistreerd op deze klus.', false);
    if (vapp_mag_klus($k)) echo '<p><a class="btn btn-lijn" href="' . esc_url(vapp_url("klus/$k->id/wijzig")) . '">Klus wijzigen</a></p>';
    vapp_voet();
}
function vapp_scherm_klus_form($k) {
    vapp_kop($k ? 'Klus wijzigen' : 'Klus toevoegen', 'klussen', vapp_url($k ? "klus/$k->id" : 'klussen'));
    echo '<form method="post" class="form" data-stuur>' . vapp_nonce() . '<p class="fout" role="alert" hidden></p>'
        . '<label>Naam<input name="naam" required maxlength="190" value="' . esc_attr($k->naam ?? '') . '" placeholder="Bijvoorbeeld Jansen, laadpaal"></label>'
        . '<label>Adres<input name="adres" maxlength="190" autocomplete="off" value="' . esc_attr($k->adres ?? '') . '"></label>'
        . '<label>Notitie<textarea name="notitie" rows="3">' . esc_textarea($k->notitie ?? '') . '</textarea></label>'
        . ($k ? '<label class="vink"><input type="checkbox" name="klaar" value="1"' . checked($k->klaar, 1, false) . '>Klus is afgerond</label>' : '')
        . '<button class="btn btn-geel btn-groot">Klus opslaan</button></form>';
    vapp_voet();
}
function vapp_klusveld($kid) {
    $ks = vapp_klussen(); $h = '<label>Klus<select name="klus_id"><option value="0">Geen klus</option>';
    if ($kid && !in_array($kid, array_map(function ($k) { return (int) $k->id; }, $ks), true) && ($x = vapp_klus($kid, true))) array_unshift($ks, $x);
    foreach ($ks as $x) $h .= '<option value="' . (int) $x->id . '"' . selected($kid, (int) $x->id, false) . '>' . esc_html($x->naam . ($x->adres ? ', ' . $x->adres : '')) . '</option>';
    return $h . '</select></label>' . (vapp_kan('klussen_maken') ? '<label>Of een nieuwe klus<input name="nieuwe_klus" maxlength="190" autocomplete="off" placeholder="Naam van de klus"></label>' : '');
}
function vapp_scherm_regel($soort, $r) {
    global $wpdb;
    $def = vapp_soorten()[$soort];
    $kid = $r ? (int) $r->klus_id : (int) vapp_in('klus', $_GET); $lees = $r && !vapp_mag_wijzig($r);
    vapp_kop($r ? $def['naam'] : $def['naam'] . ' toevoegen', '-', $kid && !$r ? vapp_url("klus/$kid") : vapp_url($r ? 'overzicht' : ''));
    $act = vapp_url($r ? "$soort/$r->id" : "$soort/nieuw");
    if ($r && $r->weg) {
        echo '<p class="fout">Deze registratie staat in de prullenbak.</p><form method="post" action="' . esc_url("$act/terug") . '">' . vapp_nonce() . '<button class="btn btn-geel">Terugzetten</button></form>';
        vapp_voet(); return;
    }
    if ($r && (int) $r->user_id !== get_current_user_id()) echo '<p>Toegevoegd door ' . esc_html(vapp_naam($r->user_id)) . '</p>';
    echo $lees ? '<fieldset class="form lees" disabled>' : '<form method="post" enctype="multipart/form-data" class="form" action="' . esc_url($act) . '" data-stuur data-soort="' . $soort . '">' . vapp_nonce()
        . '<input type="hidden" name="uid" value="' . ($r ? esc_attr($r->uid) : bin2hex(random_bytes(16))) . '">' . (!$r && $kid ? '<input type="hidden" name="terug" value="klus">' : '');

    if (isset($def['bestand'])) {
        $bs = $r ? vapp_bestanden($r->id) : [];
        echo '<fieldset class="best"><legend>' . esc_html($def['bestand']) . '</legend>';
        if ($bs) {
            echo '<ul class="fotos">';
            foreach ($bs as $b) {
                $u = esc_url(vapp_url("bestand/$b->id"));
                echo '<li><a href="' . $u . '" target="_blank">' . (preg_match('~^image/(jpeg|png|webp)$~', $b->mime) ? '<img src="' . $u . '" alt="' . esc_attr($b->naam) . '" loading="lazy">' : '<span class="doc">' . esc_html($b->naam) . '</span>')
                    . '</a>' . ($lees ? '' : '<label class="vink"><input type="checkbox" name="bestand_weg[]" value="' . (int) $b->id . '">Verwijderen</label>') . '</li>';
            }
            echo '</ul>';
        }
        echo $lees ? '</fieldset>' : '<ul class="fotos" data-nieuw></ul><div class="kies"><label class="btn btn-donker" data-camera hidden>' . vapp_ic('camera') . 'Foto maken<input type="file" accept="image/*" capture="environment"></label>'
            . '<label class="btn btn-lijn">' . vapp_ic('clip') . 'Bestand kiezen<input type="file" name="bestanden[]" multiple accept="image/*,application/pdf"></label></div></fieldset>';
        if ($soort === 'bon' && !$r) echo '<p class="hint">Weinig tijd? Sla alleen de foto op en vul de rest later aan.</p>';
    }
    echo '<label>Datum<input type="date" name="datum" required value="' . esc_attr($r ? $r->datum : (vapp_is_datum(vapp_in('datum', $_GET)) ? vapp_in('datum', $_GET) : wp_date('Y-m-d'))) . '"></label>';

    foreach ($def['velden'] as $k => $v) {
        $w = !$r ? '' : (in_array($k, ['titel', 'aantal', 'bedrag', 'btw'], true) ? $r->$k : ($r->velden[$k] ?? ''));
        if (!$r && !empty($v['onthoud'])) $w = get_user_meta(get_current_user_id(), 'vapp_' . $k, true);
        if (!$r && $k === 'aantal') $w = vapp_getal(vapp_in('aantal', $_GET)) ?: '';
        $req = !empty($v['verplicht']) ? ' required' : '';
        echo '<label class="' . (!empty($v['half']) || in_array($k, ['tarief', 'btw'], true) ? 'half' : '') . '"><span>' . esc_html($v[0]) . '</span>';
        if ($v[1] === 'keuze') {
            echo '<select name="' . $k . '">';
            foreach ($v['opties'] as $o => $n) echo '<option value="' . esc_attr($o) . '"' . selected((string) $w, (string) $o, false) . '>' . esc_html($n) . '</option>';
            echo '</select>';
        } elseif ($v[1] === 'lang') echo '<textarea name="' . $k . '" rows="2">' . esc_textarea($w) . '</textarea>';
        elseif ($v[1] === 'getal') {
            $waarde = isset($v['voor']) && $w !== '' && $w !== null ? number_format((float) $w, 2, ',', '') : vapp_nl($w);
            echo '<span class="getal">' . (isset($v['voor']) ? '<i>' . $v['voor'] . '</i>' : '') . '<input name="' . $k . '" inputmode="decimal" autocomplete="off" value="' . esc_attr($waarde) . '"' . $req . '></span>';
        }
        else {
            echo '<input name="' . $k . '" maxlength="190" autocomplete="off" value="' . esc_attr($w) . '"' . $req . (!empty($v['lijst']) ? ' list="l-' . $k . '"' : '') . '>';
            if (!empty($v['lijst'])) {
                echo '<datalist id="l-' . $k . '">';
                $eigen = vapp_kan('alles_zien') ? '' : $wpdb->prepare(' AND user_id=%d', get_current_user_id());
                foreach ($wpdb->get_col($wpdb->prepare('SELECT titel FROM ' . vapp_t('regels') . " WHERE soort=%s AND weg=0 AND titel<>''", $soort) . $eigen . ' GROUP BY titel ORDER BY COUNT(*) DESC LIMIT 60') as $x) echo '<option value="' . esc_attr($x) . '"></option>';
                echo '</datalist>';
            }
        }
        echo (!empty($v['hint']) ? '<small>' . esc_html($v['hint']) . '</small>' : '') . '</label>';
    }

    echo vapp_klusveld($kid);
    if ($lees) { echo '</fieldset>'; vapp_voet(); return; }
    echo '<p class="fout" role="alert" hidden></p><button class="btn btn-geel btn-groot">' . esc_html($def['naam']) . ' opslaan</button></form>';
    if ($r) echo '<form method="post" action="' . esc_url("$act/weg") . '" data-vraag="Naar de prullenbak verplaatsen?">' . vapp_nonce() . '<button class="btn-tekst">Naar prullenbak</button></form>';
    vapp_voet();
}
function vapp_scherm_meer() {
    vapp_kop('Meer', 'meer');
    if (vapp_kan('mensen') || vapp_kan('prullenbak')) echo '<ul class="links"><li><a href="' . esc_url(vapp_url('mensen')) . '">Mensen en toegang</a><small>Wie mag wat in de app</small></li><li><a href="' . esc_url(vapp_url('overzicht', ['weg' => '1'])) . '">Prullenbak</a></li></ul>';
    if (vapp_kan('export')) {
        echo '<h2>Downloaden voor de boekhouding</h2><p>Je krijgt een zip met alle bonnen en per soort een lijst voor Excel.</p><form method="post" class="form" action="' . esc_url(vapp_url('export')) . '">' . vapp_nonce() . '<label>Periode<select name="periode">';
        foreach (vapp_kwartalen() as $k => $x) echo '<option value="' . $k . '">' . esc_html($x[0]) . '</option>';
        echo '<option value="alles">Alles</option></select></label><button class="btn btn-geel">Zip downloaden</button></form>';
    }
    if (vapp_kan('agenda')) vapp_ics_blok();
    echo '<h2>Installeren als app</h2><p data-installeer hidden><button type="button" class="btn btn-lijn">Installeren</button></p><p>iPhone: tik in Safari op Delen en kies Zet op beginscherm. Android: open het menu van Chrome en kies Toevoegen aan startscherm.</p>'
        . '<h2>Account</h2><p>Ingelogd als ' . esc_html(wp_get_current_user()->display_name . ' (' . vapp_niveaus()[vapp_niveau()]['naam'] . ')') . '</p><form method="post" action="' . esc_url(vapp_url('uitloggen')) . '">' . vapp_nonce() . '<button class="btn btn-lijn">Uitloggen</button></form>';
    vapp_voet();
}
