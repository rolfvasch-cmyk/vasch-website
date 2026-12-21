<?php
if (!defined('ABSPATH')) exit;

function vapp_afspraaksoorten() { return ['klus' => 'Klus', 'afspraak' => 'Afspraak', 'vrij' => 'Vrij', 'overig' => 'Overig']; }

/* ---------- lezen ---------- */
/* Zonder recht 'plannen' alleen afspraken waar je op staat of die je zelf maakte. Eindtijd telt niet mee (tot, niet t/m). */
function vapp_afspraken($van, $tot, $f = []) {
    global $wpdb; $a = vapp_t('afspraken'); $m = vapp_t('afspraak_mensen'); $k = vapp_t('klussen'); $ik = get_current_user_id();
    $w = $wpdb->prepare('a.weg=0 AND a.start<%s AND a.eind>%s', $tot, $van);
    if (isset($f['alleen'])) $w .= $wpdb->prepare(" AND a.id IN (SELECT afspraak_id FROM $m WHERE user_id=%d)", $f['alleen']);
    elseif (!vapp_kan('plannen')) $w .= $wpdb->prepare(" AND (a.user_id=%d OR a.id IN (SELECT afspraak_id FROM $m WHERE user_id=%d))", $ik, $ik);
    if (!empty($f['klus'])) $w .= $wpdb->prepare(' AND a.klus_id=%d', $f['klus']);
    return $wpdb->get_results("SELECT a.*, k.naam AS klus, k.adres AS klusadres, (SELECT GROUP_CONCAT(user_id) FROM $m WHERE afspraak_id=a.id) AS wie FROM $a a LEFT JOIN $k k ON k.id=a.klus_id WHERE $w ORDER BY a.start, a.id LIMIT 2000");
}
function vapp_afspraak($id) {
    global $wpdb; $a = vapp_t('afspraken'); $m = vapp_t('afspraak_mensen'); $k = vapp_t('klussen');
    $x = $wpdb->get_row($wpdb->prepare("SELECT a.*, k.naam AS klus, k.adres AS klusadres, (SELECT GROUP_CONCAT(user_id) FROM $m WHERE afspraak_id=a.id) AS wie FROM $a a LEFT JOIN $k k ON k.id=a.klus_id WHERE a.id=%d AND a.weg=0", $id));
    if (!$x) return null;
    return vapp_kan('plannen') || (int) $x->user_id === get_current_user_id() || in_array(get_current_user_id(), vapp_wie($x), true) ? $x : null;
}
function vapp_wie($x) { return array_map('intval', array_filter(explode(',', (string) $x->wie))); }
function vapp_mag_afspraak($x) { return vapp_kan('plannen') || (vapp_kan('agenda_zelf') && (int) $x->user_id === get_current_user_id()); }
function vapp_dagen($d, $n) { return date('Y-m-d', strtotime("$d 12:00 $n days")); }
function vapp_dagnaam($d) { return ['zondag', 'maandag', 'dinsdag', 'woensdag', 'donderdag', 'vrijdag', 'zaterdag'][(int) date('w', strtotime($d))]; }
/* tijd zoals die op deze dag geldt; loopt een afspraak over meer dagen, dan alleen begin of eind */
function vapp_tijd($x, $d) {
    if ($x->hele_dag) return 'Hele dag';
    $s = substr($x->start, 0, 10) === $d ? substr($x->start, 11, 5) : ''; $e = substr($x->eind, 0, 10) === $d ? substr($x->eind, 11, 5) : '';
    return $s && $e ? "$s tot $e" : ($s ? "Vanaf $s" : ($e ? "Tot $e" : 'Hele dag'));
}
function vapp_op_dag($xs, $d) {
    $a = "$d 00:00:00"; $b = vapp_dagen($d, 1) . ' 00:00:00';
    return array_filter($xs, function ($x) use ($a, $b) { return $x->start < $b && $x->eind > $a; });
}
function vapp_afspraaktitel($x) { return $x->titel ?: ($x->klus ?: vapp_afspraaksoorten()[$x->soort] ?? 'Afspraak'); }

/* ---------- schermen ---------- */
function vapp_afspraaklijst($xs, $d) {
    echo '<ul class="afs">';
    foreach ($xs as $x) {
        $namen = array_map('vapp_naam', vapp_kan('plannen') ? vapp_wie($x) : []);
        $sub = array_filter([$x->titel && $x->klus && $x->titel !== $x->klus ? $x->klus : '', $x->adres ?: $x->klusadres, implode(', ', $namen)]);
        echo '<li><a class="s-' . esc_attr($x->soort) . '" href="' . esc_url(vapp_url("agenda/$x->id")) . '"><time>' . esc_html(vapp_tijd($x, $d)) . '</time><b>' . esc_html(vapp_afspraaktitel($x)) . '</b>' . ($sub ? '<small>' . implode('<br>', array_map('esc_html', $sub)) . '</small>' : '') . '</a></li>';
    }
    echo '</ul>';
}
function vapp_scherm_agenda() {
    $d = vapp_in('datum', $_GET); if (!vapp_is_datum($d)) $d = wp_date('Y-m-d');
    $maand = vapp_in('weergave', $_GET) === 'maand'; $wie = vapp_kan('plannen') ? (int) vapp_in('wie', $_GET) : 0;
    $q = array_filter(['weergave' => $maand ? 'maand' : '', 'wie' => $wie ? (string) $wie : '']);
    $ma = vapp_dagen($d, 1 - (int) date('N', strtotime($d)));
    if ($maand) {
        $eerste = substr($d, 0, 8) . '01'; $van = vapp_dagen($eerste, 1 - (int) date('N', strtotime($eerste)));
        $laatste = date('Y-m-t', strtotime($d)); $n = (int) round((strtotime("$laatste 12:00") - strtotime("$van 12:00")) / 86400) + 1; $n = (int) ceil($n / 7) * 7;
        $titel = ucfirst(['januari', 'februari', 'maart', 'april', 'mei', 'juni', 'juli', 'augustus', 'september', 'oktober', 'november', 'december'][(int) substr($d, 5, 2) - 1]) . ' ' . substr($d, 0, 4);
        $vorige = vapp_dagen($eerste, -1); $volgende = vapp_dagen($laatste, 1);
    } else { $van = $ma; $n = 7; $titel = 'Week ' . (int) date('W', strtotime($d)); $vorige = vapp_dagen($ma, -7); $volgende = vapp_dagen($ma, 7); }
    $xs = vapp_afspraken("$van 00:00:00", vapp_dagen($van, $n) . ' 00:00:00', $wie ? ['alleen' => $wie] : []);

    vapp_kop('Agenda', 'agenda', '', 'm-breed');
    if (vapp_kan('agenda_zelf')) echo '<a class="btn btn-geel btn-groot" href="' . esc_url(vapp_url('agenda/nieuw', $maand ? [] : ['datum' => $d])) . '">Inplannen</a>';
    $u = function ($dag, $extra = []) use ($q) { return esc_url(vapp_url('agenda', array_filter(array_merge($q, ['datum' => $dag], $extra)))); };
    echo '<div class="agnav"><a class="btn btn-lijn" href="' . $u($vorige) . '" aria-label="Vorige">‹</a><h2>' . esc_html($titel) . '</h2><a class="btn btn-lijn" href="' . $u($volgende) . '" aria-label="Volgende">›</a></div>'
        . '<p class="agopt"><a href="' . $u(wp_date('Y-m-d')) . '">Vandaag</a><a href="' . $u($d, ['weergave' => $maand ? '' : 'maand']) . '">' . ($maand ? 'Toon week' : 'Toon maand') . '</a></p>';
    if (vapp_kan('plannen') && count($mensen = vapp_mensen('agenda')) > 1) {
        echo '<form method="get" class="wiefilter" action="' . esc_url(vapp_url('agenda')) . '"><input type="hidden" name="datum" value="' . esc_attr($d) . '">' . ($maand ? '<input type="hidden" name="weergave" value="maand">' : '') . '<label>Agenda van<select name="wie" data-direct><option value="">Iedereen</option>';
        foreach ($mensen as $m) echo '<option value="' . (int) $m->ID . '"' . selected($wie, $m->ID, false) . '>' . esc_html($m->display_name) . '</option>';
        echo '</select></label><button class="btn btn-lijn">Toon</button></form>';
    }
    $nu = wp_date('Y-m-d');
    if ($maand) {
        echo '<div class="maand">';
        foreach (['ma', 'di', 'wo', 'do', 'vr', 'za', 'zo'] as $x) echo '<span class="mk">' . $x . '</span>';
        for ($i = 0; $i < $n; $i++) {
            $dag = vapp_dagen($van, $i); $op = vapp_op_dag($xs, $dag);
            echo '<a class="' . (substr($dag, 0, 7) !== substr($d, 0, 7) ? 'buiten' : '') . ($dag === $nu ? ' nu' : '') . '" href="' . $u($dag, ['weergave' => '']) . '" aria-label="' . esc_attr(vapp_datum($dag) . ', ' . count($op) . ' gepland') . '"><i>' . (int) substr($dag, 8) . '</i>';
            foreach (array_slice($op, 0, 3) as $x) echo '<span class="s-' . esc_attr($x->soort) . '">' . esc_html(vapp_afspraaktitel($x)) . '</span>';
            if (count($op) > 3) echo '<em>+' . (count($op) - 3) . '</em>';
            echo '</a>';
        }
        echo '</div>';
    } else {
        echo '<div class="week">';
        for ($i = 0; $i < 7; $i++) {
            $dag = vapp_dagen($van, $i); $op = vapp_op_dag($xs, $dag);
            echo '<section' . ($dag === $nu ? ' class="nu"' : '') . '><h3>' . ucfirst(vapp_dagnaam($dag)) . ' <span>' . (int) substr($dag, 8) . ' ' . explode(' ', vapp_datum_vol($dag))[1] . '</span></h3>';
            if ($op) vapp_afspraaklijst($op, $dag); else echo '<p class="leeg">Niets gepland</p>';
            echo '</section>';
        }
        echo '</div>';
    }
    vapp_voet();
}
function vapp_scherm_afspraak($x) {
    $s = substr($x->start, 0, 10); $e = substr(date('Y-m-d H:i:s', strtotime($x->eind) - 1), 0, 10);
    vapp_kop(vapp_afspraaktitel($x), 'agenda', vapp_url('agenda', ['datum' => $s]));
    $adres = $x->adres ?: $x->klusadres;
    echo '<dl class="feit"><dt>Wanneer</dt><dd>' . esc_html(ucfirst(vapp_dagnaam($s)) . ' ' . vapp_datum_vol($s) . ($e !== $s ? ' t/m ' . vapp_dagnaam($e) . ' ' . vapp_datum_vol($e) : '')) . '<br>' . esc_html($x->hele_dag ? 'Hele dag' : substr($x->start, 11, 5) . ' tot ' . substr($x->eind, 11, 5)) . '</dd>';
    if ($x->klus && vapp_klus($x->klus_id)) echo '<dt>Klus</dt><dd><a href="' . esc_url(vapp_url("klus/$x->klus_id")) . '">' . esc_html($x->klus) . '</a></dd>';
    if ($adres) echo '<dt>Adres</dt><dd>' . esc_html($adres) . '</dd>';
    echo '<dt>Wie</dt><dd>' . esc_html(implode(', ', array_map('vapp_naam', vapp_wie($x))) ?: 'Nog niemand') . '</dd>';
    if ($x->notitie) echo '<dt>Notitie</dt><dd>' . nl2br(esc_html($x->notitie)) . '</dd>';
    echo '</dl>';
    if ($adres) echo '<p><a class="btn btn-donker btn-groot" target="_blank" rel="noopener noreferrer" href="' . esc_url('https://www.google.com/maps/dir/?api=1&destination=' . rawurlencode($adres)) . '">Route openen</a></p>';
    if ($x->soort !== 'vrij') {
        $uren = $x->hele_dag || $s !== $e ? '' : vapp_nl(round((strtotime($x->eind) - strtotime($x->start)) / 3600, 2));
        echo '<div class="snel">';
        foreach (vapp_soorten() as $k => $def) if (vapp_maakt($k)) echo '<a href="' . esc_url(vapp_url("$k/nieuw", array_filter(['klus' => (string) ($x->klus_id ?: ''), 'datum' => $s, 'aantal' => $k === 'uren' ? $uren : '']))) . '">' . vapp_ic($k) . esc_html($def['naam']) . '</a>';
        echo '</div>';
    }
    if (vapp_mag_afspraak($x)) echo '<p><a class="btn btn-lijn" href="' . esc_url(vapp_url("agenda/$x->id/wijzig")) . '">Wijzigen</a></p><form method="post" action="' . esc_url(vapp_url("agenda/$x->id/weg")) . '" data-vraag="Uit de agenda halen?">' . vapp_nonce() . '<button class="btn-tekst">Uit agenda halen</button></form>';
    vapp_voet();
}
function vapp_scherm_afspraak_form($x) {
    $d = vapp_in('datum', $_GET); if (!vapp_is_datum($d)) $d = wp_date('Y-m-d');
    $s = $x ? substr($x->start, 0, 10) : $d; $e = $x ? substr(date('Y-m-d H:i:s', strtotime($x->eind) - 1), 0, 10) : $d;
    $kid = $x ? (int) $x->klus_id : (int) vapp_in('klus', $_GET); $wie = $x ? vapp_wie($x) : [get_current_user_id()];
    vapp_kop($x ? 'Afspraak wijzigen' : 'Inplannen', 'agenda', $x ? vapp_url("agenda/$x->id") : vapp_url('agenda', ['datum' => $d]));
    echo '<form method="post" class="form" data-stuur data-soort="agenda" action="' . esc_url(vapp_url($x ? "agenda/$x->id/wijzig" : 'agenda/nieuw')) . '">' . vapp_nonce() . '<input type="hidden" name="uid" value="' . ($x ? esc_attr($x->uid) : bin2hex(random_bytes(16))) . '">'
        . '<label>Soort<select name="soort">';
    foreach (vapp_afspraaksoorten() as $k => $n) echo '<option value="' . $k . '"' . selected($x->soort ?? 'klus', $k, false) . '>' . $n . '</option>';
    echo '</select></label>' . vapp_klusveld($kid) . '<label>Omschrijving<input name="titel" maxlength="190" autocomplete="off" value="' . esc_attr($x->titel ?? '') . '"></label>'
        . '<label class="half">Van<input type="date" name="datum" required value="' . esc_attr($s) . '"></label><label class="half">Tot en met<input type="date" name="einddatum" required value="' . esc_attr($e) . '"></label>'
        . '<label class="vink"><input type="checkbox" name="hele_dag" value="1"' . checked($x->hele_dag ?? 0, 1, false) . '>Hele dag</label>'
        . '<label class="half" data-tijd>Begintijd<input type="time" name="van" value="' . esc_attr($x && !$x->hele_dag ? substr($x->start, 11, 5) : '08:00') . '"></label><label class="half" data-tijd>Eindtijd<input type="time" name="tot" value="' . esc_attr($x && !$x->hele_dag ? substr($x->eind, 11, 5) : '16:30') . '"></label>'
        . '<label>Adres<input name="adres" maxlength="190" autocomplete="off" value="' . esc_attr($x->adres ?? '') . '"><small>Leeg laten als het adres al bij de klus staat</small></label>';
    if (vapp_kan('plannen')) {
        echo '<fieldset class="niveaus"><legend>Wie</legend>';
        foreach (vapp_mensen('agenda') as $m) echo '<label class="vink"><input type="checkbox" name="wie[]" value="' . (int) $m->ID . '"' . checked(in_array($m->ID, $wie, true), true, false) . '><span>' . esc_html($m->display_name) . '</span></label>';
        echo '</fieldset>';
    }
    echo '<label>Notitie<textarea name="notitie" rows="3">' . esc_textarea($x->notitie ?? '') . '</textarea></label><p class="fout" role="alert" hidden></p><button class="btn btn-geel btn-groot">Opslaan in agenda</button></form>';
    vapp_voet();
}
function vapp_datum_vol($d) { [$j, $m, $dag] = explode('-', $d); return (int) $dag . ' ' . ['jan', 'feb', 'mrt', 'apr', 'mei', 'jun', 'jul', 'aug', 'sep', 'okt', 'nov', 'dec'][$m - 1] . ' ' . $j; }

/* ---------- opslaan ---------- */
function vapp_bewaar_afspraak($x) {
    global $wpdb; $t = vapp_t('afspraken'); $m = vapp_t('afspraak_mensen');
    $uid = vapp_in('uid');
    if (!$x) {
        if (!preg_match('/^[a-f0-9]{32}$/', $uid)) $uid = bin2hex(random_bytes(16));
        $id = $wpdb->get_var($wpdb->prepare("SELECT id FROM $t WHERE uid=%s", $uid));
        if ($id && (!($x = vapp_afspraak((int) $id)) || !vapp_mag_afspraak($x))) { vapp_antwoord_fout('Dit formulier is al gebruikt. Begin opnieuw.'); return; }
    }
    $s = vapp_in('datum'); $e = vapp_in('einddatum') ?: $s; $heel = vapp_in('hele_dag') === '1' ? 1 : 0;
    if (!vapp_is_datum($s) || !vapp_is_datum($e)) { vapp_antwoord_fout('Vul geldige datums in.'); return; }
    if ($heel) { $start = "$s 00:00:00"; $eind = vapp_dagen($e, 1) . ' 00:00:00'; }
    else {
        foreach (['van', 'tot'] as $k) if (!preg_match('/^([01]\d|2[0-3]):[0-5]\d$/', vapp_in($k))) { vapp_antwoord_fout('Vul een begin- en eindtijd in, of kies Hele dag.'); return; }
        $start = "$s " . vapp_in('van') . ':00'; $eind = "$e " . vapp_in('tot') . ':00';
    }
    if ($eind <= $start) { vapp_antwoord_fout('Het einde ligt voor het begin.'); return; }
    $soort = vapp_in('soort'); if (!isset(vapp_afspraaksoorten()[$soort])) $soort = 'afspraak';
    $titel = mb_substr(sanitize_text_field(vapp_in('titel')), 0, 190);
    $klus = vapp_kies_klus($x ? (int) $x->klus_id : 0);
    if ($klus === false) { vapp_antwoord_fout('De klus kon niet worden opgeslagen.', 500); return; }
    if (!$klus && $titel === '' && $soort !== 'vrij') { vapp_antwoord_fout('Kies een klus of vul een omschrijving in.'); return; }

    if (vapp_kan('plannen')) {
        $mag = array_map(function ($u) { return (int) $u->ID; }, vapp_mensen('agenda'));
        if ($x) $mag = array_merge($mag, vapp_wie($x));
        $wie = array_values(array_unique(array_intersect(array_map('intval', (array) ($_POST['wie'] ?? [])), $mag)));
        if (!$wie) { vapp_antwoord_fout('Kies minstens één persoon.'); return; }
    } else $wie = $x ? vapp_wie($x) : [get_current_user_id()];

    $rij = ['soort' => $soort, 'titel' => $titel, 'klus_id' => $klus, 'start' => $start, 'eind' => $eind, 'hele_dag' => $heel, 'adres' => mb_substr(sanitize_text_field(vapp_in('adres')), 0, 190), 'notitie' => sanitize_textarea_field(vapp_in('notitie')), 'gewijzigd' => current_time('mysql')];
    if ($x) { $ok = $wpdb->update($t, $rij, ['id' => $x->id]) !== false; $id = (int) $x->id; }
    else { $ok = $wpdb->insert($t, $rij + ['uid' => $uid, 'user_id' => get_current_user_id(), 'gemaakt' => current_time('mysql')]); $id = (int) $wpdb->insert_id; }
    $oud = $x ? vapp_wie($x) : [];
    foreach ($ok ? array_diff($wie, $oud) : [] as $w) $ok = $ok && $wpdb->replace($m, ['afspraak_id' => $id, 'user_id' => $w]);
    foreach ($ok ? array_diff($oud, $wie) : [] as $w) $ok = $ok && $wpdb->delete($m, ['afspraak_id' => $id, 'user_id' => $w]) !== false;
    if (!$ok) { vapp_antwoord_fout('Opslaan is niet gelukt. Probeer het opnieuw.', 500); return; }

    $dubbel = $wpdb->get_col($wpdb->prepare("SELECT DISTINCT p.user_id FROM $m p JOIN $t a ON a.id=p.afspraak_id WHERE a.weg=0 AND a.id<>%d AND a.start<%s AND a.eind>%s AND p.user_id IN (" . implode(',', array_map('intval', $wie)) . ')', $id, $eind, $start));
    vapp_klaar(vapp_url('agenda', ['datum' => $s]), 'Opgeslagen in de agenda.' . ($dubbel ? ' Let op: dubbel gepland voor ' . implode(', ', array_map('vapp_naam', $dubbel)) . '.' : ''));
}

/* ---------- abonnement voor de telefoonagenda ---------- */
function vapp_ics_tekst($t) { return str_replace(["\\", ';', ',', "\r\n", "\n", "\r"], ["\\\\", '\;', '\,', '\n', '\n', ''], (string) $t); }
function vapp_ics($sleutel) {
    $us = preg_match('/^[a-f0-9]{48}$/', $sleutel) ? get_users(['meta_key' => 'vapp_ics', 'meta_value' => $sleutel, 'number' => 1]) : [];
    if (!$us || !vapp_kan('agenda', $us[0])) { status_header(404); echo 'Niet gevonden'; return; }
    $r = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//Van Asch//' . VAPP_NAAM . '//NL', 'CALSCALE:GREGORIAN', 'X-WR-CALNAME:' . VAPP_NAAM, 'REFRESH-INTERVAL;VALUE=DURATION:PT1H'];
    $utc = function ($d) { return (new DateTime($d, wp_timezone()))->setTimezone(new DateTimeZone('UTC'))->format('Ymd\THis\Z'); };
    foreach (vapp_afspraken(wp_date('Y-m-d H:i:s', time() - 60 * DAY_IN_SECONDS), wp_date('Y-m-d H:i:s', time() + 400 * DAY_IN_SECONDS), ['alleen' => $us[0]->ID]) as $x) {
        $kaal = function ($d) { return str_replace('-', '', substr($d, 0, 10)); };
        array_push($r, 'BEGIN:VEVENT', 'UID:' . $x->uid . '@' . parse_url(home_url(), PHP_URL_HOST), 'DTSTAMP:' . $utc($x->gewijzigd));
        if ($x->hele_dag) array_push($r, 'DTSTART;VALUE=DATE:' . $kaal($x->start), 'DTEND;VALUE=DATE:' . $kaal($x->eind));
        else array_push($r, 'DTSTART:' . $utc($x->start), 'DTEND:' . $utc($x->eind));
        array_push($r, 'SUMMARY:' . vapp_ics_tekst(vapp_afspraaktitel($x)), 'LOCATION:' . vapp_ics_tekst($x->adres ?: $x->klusadres), 'DESCRIPTION:' . vapp_ics_tekst(trim($x->notitie . "\n" . vapp_url("agenda/$x->id"))), 'END:VEVENT');
    }
    $r[] = 'END:VCALENDAR';
    header('Content-Type: text/calendar; charset=utf-8');
    foreach ($r as $l) { while (strlen($l) > 73) { $d = mb_strcut($l, 0, 73, 'UTF-8'); echo $d . "\r\n"; $l = ' ' . substr($l, strlen($d)); } echo $l . "\r\n"; }
}
function vapp_ics_blok() {
    $s = get_user_meta(get_current_user_id(), 'vapp_ics', true);
    echo '<h2>In je telefoonagenda</h2><p>Zie je planning ook in de agenda van je iPhone of in Google Agenda. Wijzigen doe je in ' . VAPP_NAAM . '.</p>';
    if ($s) {
        $u = vapp_url("agenda/ics/$s.ics");
        echo '<p><a class="btn btn-lijn" href="' . esc_url(preg_replace('~^https?~', 'webcal', $u), ['webcal']) . '">Toevoegen op iPhone</a></p><label>Link voor Google Agenda (via Url)<input readonly value="' . esc_attr($u) . '"></label><p class="hint">Deel deze link niet: wie hem heeft, ziet je planning.</p>';
    }
    echo '<form method="post" action="' . esc_url(vapp_url('agenda/koppel')) . '">' . vapp_nonce() . '<button class="' . ($s ? 'btn-tekst">Nieuwe link maken (oude stopt)' : 'btn btn-lijn">Link maken') . '</button></form>';
}
