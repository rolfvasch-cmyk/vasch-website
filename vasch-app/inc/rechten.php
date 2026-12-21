<?php
if (!defined('ABSPATH')) exit;

/* Niveaus. 'mag' = losse rechten, 'zien' en 'maken' = soorten registraties.
   alles_zien/alles_wijzigen: ook registraties van anderen. klussen: alle klussen; zonder dit recht alleen klussen waarop je bent ingepland. */
function vapp_niveaus() {
    $alle = ['bon', 'uren', 'km', 'materiaal', 'installatie'];
    return [
        'beheerder' => ['naam' => 'Beheerder', 'uitleg' => 'Ziet en wijzigt alles en geeft mensen toegang.', 'zien' => $alle, 'maken' => $alle,
            'mag' => ['alles_zien', 'alles_wijzigen', 'agenda', 'agenda_zelf', 'plannen', 'klussen', 'klussen_maken', 'export', 'mensen', 'prullenbak']],
        'kantoor' => ['naam' => 'Kantoor', 'uitleg' => 'Plant iedereen in, ziet en wijzigt alle registraties en downloadt voor de boekhouding.', 'zien' => $alle, 'maken' => $alle,
            'mag' => ['alles_zien', 'alles_wijzigen', 'agenda', 'agenda_zelf', 'plannen', 'klussen', 'klussen_maken', 'export']],
        'monteur' => ['naam' => 'Monteur', 'uitleg' => 'Eigen agenda en eigen registraties, en alle klussen.', 'zien' => $alle, 'maken' => $alle,
            'mag' => ['agenda', 'agenda_zelf', 'klussen', 'klussen_maken']],
        'beperkt' => ['naam' => 'Inhuur of stagiair', 'uitleg' => 'Ziet alleen de eigen planning en de klussen daarvan, en schrijft uren.', 'zien' => ['uren'], 'maken' => ['uren'], 'mag' => ['agenda']],
        'boekhouder' => ['naam' => 'Boekhouder', 'uitleg' => 'Bekijkt en downloadt alle bonnen, uren en kilometers, maar wijzigt niets.', 'zien' => ['bon', 'uren', 'km'], 'maken' => [], 'mag' => ['alles_zien', 'export']],
    ];
}
function vapp_niveau($user = null) {
    $user = $user ?: wp_get_current_user();
    if (!$user || !$user->ID) return '';
    if ($user->has_cap('manage_options')) return 'beheerder';
    foreach (vapp_niveaus() as $n => $x) if (in_array("vasch_$n", (array) $user->roles, true)) return $n;
    return '';
}
function vapp_kan($recht, $user = null) { $n = vapp_niveau($user); return $n !== '' && in_array($recht, vapp_niveaus()[$n]['mag'], true); }
function vapp_ziet_soorten() { $n = vapp_niveau(); return $n === '' ? [] : vapp_niveaus()[$n]['zien']; }
function vapp_maakt($soort) { $n = vapp_niveau(); return $n !== '' && in_array($soort, vapp_niveaus()[$n]['maken'], true); }
function vapp_mag_wijzig($r) { return vapp_maakt($r->soort) && (vapp_kan('alles_wijzigen') || (int) $r->user_id === get_current_user_id()); }
function vapp_mag() { return vapp_niveau() !== ''; }

function vapp_rollen() {
    foreach (vapp_niveaus() as $n => $x) {
        $caps = ['read' => true, 'vasch_app' => true];
        remove_role("vasch_$n"); /* alleen de definitie; gebruikers houden hun rol */
        add_role("vasch_$n", VAPP_NAAM . ': ' . $x['naam'], $caps);
    }
}
/* Iedereen met toegang; $recht beperkt de lijst */
function vapp_mensen($recht = '') {
    static $c = null;
    if ($c === null) $c = get_users(['role__in' => array_merge(['administrator'], array_map(function ($n) { return "vasch_$n"; }, array_keys(vapp_niveaus()))), 'orderby' => 'display_name']);
    return $recht === '' ? $c : array_values(array_filter($c, function ($u) use ($recht) { return vapp_kan($recht, $u); }));
}

/* ---------- scherm Mensen ---------- */
function vapp_niveau_keuze($nu = 'monteur') {
    $h = '<fieldset class="niveaus"><legend>Wat mag deze persoon?</legend>';
    foreach (vapp_niveaus() as $n => $x) $h .= '<label class="vink"><input type="radio" name="niveau" value="' . $n . '"' . checked($nu, $n, false) . '><span>' . esc_html($x['naam']) . '<small>' . esc_html($x['uitleg']) . '</small></span></label>';
    return $h . '</fieldset>';
}
function vapp_scherm_mensen() {
    vapp_kop('Mensen en toegang', 'meer', vapp_url('meer'));
    echo '<a class="btn btn-geel btn-groot" href="' . esc_url(vapp_url('mensen/nieuw')) . '">Iemand toegang geven</a><ul class="lijst">';
    $rij = function ($u, $sub, $link) {
        $in = '<span class="t"><b>' . esc_html($u->display_name) . '</b><small>' . esc_html($u->user_email) . '</small></span><span class="w">' . esc_html($sub) . '</span>';
        echo '<li>' . ($link ? '<a href="' . esc_url(vapp_url("mensen/$u->ID")) . '">' . $in . '</a>' : '<div class="rij">' . $in . '</div>') . '</li>';
    };
    foreach (vapp_mensen() as $u) $rij($u, vapp_niveaus()[vapp_niveau($u)]['naam'], vapp_beheerbaar($u));
    echo '</ul>';
    $dicht = get_users(['meta_key' => 'vapp_geblokkeerd', 'meta_value' => '1']);
    if ($dicht) { echo '<h2>Geen toegang meer</h2><ul class="lijst">'; foreach ($dicht as $u) $rij($u, 'Ingetrokken', vapp_beheerbaar($u)); echo '</ul>'; }
    vapp_voet();
}
/* Alleen accounts die bij de app horen: nooit jezelf, een websitebeheerder of een ander WordPress-account */
function vapp_beheerbaar($u) {
    if (!$u || $u->ID === get_current_user_id() || $u->has_cap('edit_posts') || $u->has_cap('manage_options')) return false;
    return vapp_niveau($u) !== '' || get_user_meta($u->ID, 'vapp_geblokkeerd', true) === '1';
}
function vapp_scherm_mens($u) {
    $dicht = $u && get_user_meta($u->ID, 'vapp_geblokkeerd', true) === '1';
    vapp_kop($u ? $u->display_name : 'Iemand toegang geven', 'meer', vapp_url('mensen'));
    if ($dicht) echo '<p class="fout">Deze persoon heeft geen toegang. Sla op om opnieuw toegang te geven.</p>';
    echo '<form method="post" class="form" data-stuur>' . vapp_nonce();
    if ($u) echo '<p>' . esc_html($u->user_email) . '</p>';
    else echo '<label>Naam<input name="naam" required maxlength="80" autocomplete="off"></label><label>E-mailadres<input type="email" name="email" required autocomplete="off"></label>';
    echo vapp_niveau_keuze($u && !$dicht ? vapp_niveau($u) : 'monteur') . '<p class="fout" role="alert" hidden></p><button class="btn btn-geel btn-groot">' . ($u ? 'Opslaan' : 'Uitnodigen') . '</button></form>';
    if (!$u) echo '<p class="hint">Diegene krijgt een mail met een link om een wachtwoord te kiezen.</p>';
    elseif (!$dicht) echo '<form method="post" action="' . esc_url(vapp_url("mensen/$u->ID/mail")) . '">' . vapp_nonce() . '<button class="btn btn-lijn">Uitnodiging opnieuw mailen</button></form>'
        . '<form method="post" action="' . esc_url(vapp_url("mensen/$u->ID/dicht")) . '" data-vraag="Toegang van ' . esc_attr($u->display_name) . ' intrekken?">' . vapp_nonce() . '<button class="btn-tekst">Toegang intrekken</button></form>';
    vapp_voet();
}
function vapp_mail_uitnodiging($u) {
    $sleutel = get_password_reset_key($u);
    if (is_wp_error($sleutel)) return false;
    $link = network_site_url('wp-login.php?action=rp&key=' . $sleutel . '&login=' . rawurlencode($u->user_login), 'login');
    return wp_mail($u->user_email, 'Je toegang tot ' . VAPP_NAAM, "Hoi {$u->display_name},\n\nJe hebt toegang gekregen tot " . VAPP_NAAM . ", de app van Van Asch Elektrotechniek.\n\n1. Kies je wachtwoord (de link werkt 24 uur):\n$link\n\n2. Open daarna de app en log in met {$u->user_email}:\n" . vapp_url()
        . "\n\nLink verlopen? Kies op het inlogscherm Wachtwoord vergeten.\n");
}
function vapp_bewaar_mens($u) {
    $n = vapp_in('niveau');
    if (!isset(vapp_niveaus()[$n])) { vapp_antwoord_fout('Kies wat deze persoon mag.'); return; }
    if ($u) {
        $u->set_role("vasch_$n"); delete_user_meta($u->ID, 'vapp_geblokkeerd');
        vapp_klaar(vapp_url('mensen'), $u->display_name . ' is nu ' . strtolower(vapp_niveaus()[$n]['naam']) . '.'); return;
    }
    $naam = mb_substr(sanitize_text_field(vapp_in('naam')), 0, 80); $mail = sanitize_email(vapp_in('email'));
    if ($naam === '' || !is_email($mail)) { vapp_antwoord_fout('Vul een naam en een geldig e-mailadres in.'); return; }
    if (email_exists($mail) || username_exists($mail)) { vapp_antwoord_fout('Dit e-mailadres heeft al een account op de website. Kijk in de lijst, of geef het account in WordPress een ' . VAPP_NAAM . '-rol.'); return; }
    $id = wp_insert_user(['user_login' => $mail, 'user_email' => $mail, 'user_pass' => wp_generate_password(32), 'user_nicename' => 'u' . bin2hex(random_bytes(6)), 'display_name' => $naam, 'first_name' => $naam, 'nickname' => $naam, 'role' => "vasch_$n"]);
    if (is_wp_error($id)) { vapp_antwoord_fout('Het account kon niet worden gemaakt.', 500); return; }
    vapp_klaar(vapp_url('mensen'), vapp_mail_uitnodiging(get_userdata($id)) ? "$naam is uitgenodigd per mail." : "$naam heeft toegang, maar de mail kon niet worden verstuurd. Laat diegene op het inlogscherm Wachtwoord vergeten kiezen.");
}
function vapp_sluit_mens($u) {
    $u->set_role(''); update_user_meta($u->ID, 'vapp_geblokkeerd', '1'); delete_user_meta($u->ID, 'vapp_ics');
    WP_Session_Tokens::get_instance($u->ID)->destroy_all();
    vapp_klaar(vapp_url('mensen'), 'Toegang van ' . $u->display_name . ' is ingetrokken.');
}
