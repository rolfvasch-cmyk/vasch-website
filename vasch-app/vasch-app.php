<?php
/**
 * Plugin Name: VAkwerk
 * Description: De app van Van Asch op /app: agenda, klussen, inkoopbonnen, uren, kilometers, materiaal en installaties. Los van de website-plugin.
 * Version: 2.0.0
 * Author: Van Asch Elektrotechniek
 * Requires PHP: 7.4
 */
if (!defined('ABSPATH')) exit;

define('VAPP_VER', '2.0.0');
define('VAPP_DB', '2');
define('VAPP_NAAM', 'VAkwerk'); /* naam van de app, overal */
define('VAPP_DIR', __DIR__);
define('VAPP_MAX_MB', 15);

require VAPP_DIR . '/inc/rechten.php';
require VAPP_DIR . '/inc/data.php';
require VAPP_DIR . '/inc/agenda.php';
require VAPP_DIR . '/inc/schermen.php';
require VAPP_DIR . '/inc/export.php';

/* ---------- installatie ---------- */
function vapp_installeer() {
    global $wpdb;
    require_once ABSPATH . 'wp-admin/includes/upgrade.php';
    $cs = $wpdb->get_charset_collate();
    dbDelta("CREATE TABLE " . vapp_t('klussen') . " (
  id bigint(20) unsigned NOT NULL AUTO_INCREMENT,
  naam varchar(190) NOT NULL,
  adres varchar(190) NOT NULL DEFAULT '',
  notitie text NOT NULL,
  klaar tinyint(1) NOT NULL DEFAULT 0,
  user_id bigint(20) unsigned NOT NULL,
  gemaakt datetime NOT NULL,
  PRIMARY KEY  (id),
  KEY klaar (klaar)
) $cs;");
    dbDelta("CREATE TABLE " . vapp_t('regels') . " (
  id bigint(20) unsigned NOT NULL AUTO_INCREMENT,
  uid char(32) NOT NULL,
  soort varchar(20) NOT NULL,
  user_id bigint(20) unsigned NOT NULL,
  klus_id bigint(20) unsigned NOT NULL DEFAULT 0,
  datum date NOT NULL,
  titel varchar(190) NOT NULL DEFAULT '',
  aantal decimal(12,2) DEFAULT NULL,
  bedrag decimal(12,2) DEFAULT NULL,
  btw decimal(12,2) DEFAULT NULL,
  velden longtext NOT NULL,
  zoek text NOT NULL,
  weg tinyint(1) NOT NULL DEFAULT 0,
  gemaakt datetime NOT NULL,
  gewijzigd datetime NOT NULL,
  PRIMARY KEY  (id),
  UNIQUE KEY uid (uid),
  KEY soort_datum (soort,datum),
  KEY user_id (user_id),
  KEY klus_id (klus_id)
) $cs;");
    dbDelta("CREATE TABLE " . vapp_t('bestanden') . " (
  id bigint(20) unsigned NOT NULL AUTO_INCREMENT,
  regel_id bigint(20) unsigned NOT NULL,
  naam varchar(190) NOT NULL,
  mime varchar(60) NOT NULL,
  grootte bigint(20) unsigned NOT NULL,
  sha char(64) NOT NULL,
  pad varchar(190) NOT NULL,
  weg tinyint(1) NOT NULL DEFAULT 0,
  gemaakt datetime NOT NULL,
  PRIMARY KEY  (id),
  KEY regel_id (regel_id),
  KEY sha (sha)
) $cs;");
    dbDelta("CREATE TABLE " . vapp_t('afspraken') . " (
  id bigint(20) unsigned NOT NULL AUTO_INCREMENT,
  uid char(32) NOT NULL,
  soort varchar(20) NOT NULL,
  titel varchar(190) NOT NULL DEFAULT '',
  klus_id bigint(20) unsigned NOT NULL DEFAULT 0,
  start datetime NOT NULL,
  eind datetime NOT NULL,
  hele_dag tinyint(1) NOT NULL DEFAULT 0,
  adres varchar(190) NOT NULL DEFAULT '',
  notitie text NOT NULL,
  user_id bigint(20) unsigned NOT NULL,
  weg tinyint(1) NOT NULL DEFAULT 0,
  gemaakt datetime NOT NULL,
  gewijzigd datetime NOT NULL,
  PRIMARY KEY  (id),
  UNIQUE KEY uid (uid),
  KEY start (start),
  KEY klus_id (klus_id)
) $cs;");
    dbDelta("CREATE TABLE " . vapp_t('afspraak_mensen') . " (
  afspraak_id bigint(20) unsigned NOT NULL,
  user_id bigint(20) unsigned NOT NULL,
  PRIMARY KEY  (afspraak_id,user_id),
  KEY user_id (user_id)
) $cs;");
    vapp_rollen();
    update_option('vapp_db', VAPP_DB);
}
register_activation_hook(__FILE__, 'vapp_installeer');
add_action('init', function () { if (get_option('vapp_db') !== VAPP_DB) vapp_installeer(); }, 5);

/* ---------- toegang ---------- */
/* wie alleen de app gebruikt heeft niets te zoeken in het WordPress-beheer */
function vapp_alleen_app() { return is_user_logged_in() && current_user_can('vasch_app') && !current_user_can('edit_posts'); }
add_filter('show_admin_bar', function ($aan) { return vapp_alleen_app() ? false : $aan; });
add_action('admin_init', function () {
    if (vapp_alleen_app() && !wp_doing_ajax()) { wp_safe_redirect(vapp_url()); exit; }
});
add_filter('login_redirect', function ($naar, $gevraagd, $user) {
    return $user instanceof WP_User && $user->has_cap('vasch_app') && !$user->has_cap('edit_posts') ? vapp_url() : $naar;
}, 10, 3);
add_action('admin_menu', function () {
    add_menu_page(VAPP_NAAM, VAPP_NAAM, 'manage_options', 'vasch-app', function () {
        echo '<div class="wrap"><h1>' . VAPP_NAAM . '</h1><p><a class="button button-primary" href="' . esc_url(vapp_url()) . '">Open de app</a></p>'
            . '<p>Mensen toegang geven of intrekken doe je in de app onder <a href="' . esc_url(vapp_url('mensen')) . '">Meer, Mensen en toegang</a>.</p>'
            . '<p>Neem deze map mee in je back-up (hier staan de bonnen en foto\'s):<br><code>' . esc_html(vapp_opslag()) . '</code></p></div>';
    }, 'dashicons-clipboard', 26);
});

/* ---------- adressen ---------- */
function vapp_url($pad = '', $args = []) {
    global $wp_rewrite;
    $pre = !get_option('permalink_structure') || ($wp_rewrite && $wp_rewrite->using_index_permalinks()) ? '/index.php' : '';
    $u = home_url($pre . '/app/' . ltrim($pad, '/'));
    return $args ? add_query_arg(array_map('rawurlencode', $args), $u) : $u;
}
/* pad binnen de app, of null als dit verzoek niet voor de app is */
function vapp_pad() {
    $p = rawurldecode((string) parse_url($_SERVER['REQUEST_URI'] ?? '/', PHP_URL_PATH));
    $basis = (string) parse_url(home_url(), PHP_URL_PATH);
    if ($basis !== '' && strpos($p, $basis) === 0) $p = substr($p, strlen($basis));
    $p = preg_replace('~^index\.php(/|$)~', '', trim($p, '/'));
    if ($p === 'app') return '';
    return strpos($p, 'app/') === 0 ? trim(substr($p, 4), '/') : null;
}

add_action('init', function () {
    if (is_admin() || (defined('WP_CLI') && WP_CLI) || wp_doing_cron()) return;
    $pad = vapp_pad();
    if ($pad === null) return;
    foreach (['DONOTCACHEPAGE', 'DONOTCACHEOBJECT', 'DONOTMINIFY'] as $c) if (!defined($c)) define($c, true);
    nocache_headers();
    header('X-Robots-Tag: noindex, nofollow');
    header('X-Content-Type-Options: nosniff');
    header('Referrer-Policy: same-origin');
    header("Content-Security-Policy: default-src 'self'; img-src 'self' blob: data:; object-src 'none'; base-uri 'none'; form-action 'self'; frame-ancestors 'none'");
    vapp_route($pad);
    exit;
}, 30);

function vapp_route($pad) {
    $post = ($_SERVER['REQUEST_METHOD'] ?? 'GET') === 'POST';
    if ($pad === 'manifest.json') {
        header('Content-Type: application/manifest+json; charset=utf-8');
        $a = plugins_url('assets/', __FILE__);
        echo wp_json_encode(['name' => VAPP_NAAM, 'short_name' => VAPP_NAAM, 'id' => vapp_url(), 'lang' => 'nl', 'start_url' => vapp_url(), 'scope' => vapp_url(),
            'display' => 'standalone', 'background_color' => '#ffffff', 'theme_color' => '#0b3d2c',
            'icons' => [['src' => $a . 'icon-512.png', 'sizes' => '512x512', 'type' => 'image/png']]]);
        return;
    }
    if ($pad === 'sw.js') {
        header('Content-Type: text/javascript; charset=utf-8');
        $a = plugins_url('assets/', __FILE__);
        echo 'const V=' . wp_json_encode('vapp-' . VAPP_VER) . ',O=' . wp_json_encode($a . 'offline.html') . ',B=[O,' . wp_json_encode($a . 'icon-512.png') . "];\n";
        readfile(VAPP_DIR . '/assets/sw.js');
        return;
    }
    if (preg_match('~^agenda/ics/([a-f0-9]+)\.ics$~', $pad, $x)) { vapp_ics($x[1]); return; }
    if (!is_user_logged_in()) { vapp_scherm_login($post); return; }
    if (!vapp_mag()) { status_header(403); vapp_fout('Dit account heeft geen toegang tot de app.'); return; }

    if ($post) {
        if (!$_POST && (int) ($_SERVER['CONTENT_LENGTH'] ?? 0) > 0) { vapp_antwoord_fout('De bestanden zijn samen te groot voor de server. Voeg er minder tegelijk toe.', 413); return; }
        if (!wp_verify_nonce((string) ($_POST['_n'] ?? ''), 'vapp')) { vapp_antwoord_fout('De pagina stond te lang open. Probeer het opnieuw.', 403, ['nonce' => wp_create_nonce('vapp')]); return; }
    }

    $s = explode('/', $pad);
    $soorten = vapp_soorten();
    if ($pad === '') { vapp_scherm_start(); return; }
    if ($pad === 'uitloggen' && $post) { wp_logout(); wp_safe_redirect(vapp_url()); return; }
    if ($pad === 'overzicht') { vapp_scherm_overzicht(); return; }
    if ($s[0] === 'mensen' && vapp_kan('mensen')) {
        if (!isset($s[1])) { vapp_scherm_mensen(); return; }
        if ($s[1] === 'nieuw') { $post ? vapp_bewaar_mens(null) : vapp_scherm_mens(null); return; }
        $u = get_userdata((int) $s[1]); $actie = $s[2] ?? '';
        if (vapp_beheerbaar($u)) {
            if ($actie === '') { $post ? vapp_bewaar_mens($u) : vapp_scherm_mens($u); return; }
            if ($actie === 'dicht' && $post) { vapp_sluit_mens($u); return; }
            if ($actie === 'mail' && $post && vapp_niveau($u) !== '') { vapp_klaar(vapp_url('mensen'), vapp_mail_uitnodiging($u) ? 'Uitnodiging verstuurd.' : 'De mail kon niet worden verstuurd.'); return; }
        }
    }
    if ($s[0] === 'agenda' && vapp_kan('agenda')) {
        if (!isset($s[1])) { vapp_scherm_agenda(); return; }
        if ($s[1] === 'nieuw' && vapp_kan('agenda_zelf')) { $post ? vapp_bewaar_afspraak(null) : vapp_scherm_afspraak_form(null); return; }
        if ($s[1] === 'koppel' && $post) { update_user_meta(get_current_user_id(), 'vapp_ics', bin2hex(random_bytes(24))); vapp_klaar(vapp_url('meer'), 'De link staat klaar.'); return; }
        $x = vapp_afspraak((int) $s[1]); $actie = $s[2] ?? '';
        if ($x && $actie === '') { vapp_scherm_afspraak($x); return; }
        if ($x && vapp_mag_afspraak($x)) {
            if ($actie === 'wijzig') { $post ? vapp_bewaar_afspraak($x) : vapp_scherm_afspraak_form($x); return; }
            if ($actie === 'weg' && $post) {
                global $wpdb;
                if ($wpdb->update(vapp_t('afspraken'), ['weg' => 1, 'gewijzigd' => current_time('mysql')], ['id' => $x->id]) === false) { vapp_antwoord_fout('Dat is niet gelukt. Probeer het opnieuw.', 500); return; }
                vapp_klaar(vapp_url('agenda', ['datum' => substr($x->start, 0, 10)]), 'Uit de agenda gehaald.'); return;
            }
        }
    }
    if ($pad === 'klussen' && (vapp_kan('klussen') || vapp_kan('agenda'))) { vapp_scherm_klussen(); return; }
    if ($pad === 'meer') { vapp_scherm_meer(); return; }
    if ($pad === 'export' && vapp_kan('export') && $post) { vapp_export(); return; }
    if ($s[0] === 'bestand' && isset($s[1])) { vapp_toon_bestand((int) $s[1]); return; }
    if ($s[0] === 'klus' && isset($s[1])) {
        if ($s[1] === 'nieuw' && vapp_kan('klussen_maken')) { $post ? vapp_bewaar_klus(null) : vapp_scherm_klus_form(null); return; }
        $k = vapp_klus((int) $s[1]);
        if ($k) {
            if (($s[2] ?? '') === 'wijzig' && vapp_mag_klus($k)) { $post ? vapp_bewaar_klus($k) : vapp_scherm_klus_form($k); return; }
            if (!isset($s[2])) { vapp_scherm_klus($k); return; }
        }
    }
    if (isset($soorten[$s[0]], $s[1])) {
        if ($s[1] === 'nieuw' && vapp_maakt($s[0])) { $post ? vapp_bewaar_regel($s[0], null) : vapp_scherm_regel($s[0], null); return; }
        $r = vapp_regel((int) $s[1]);
        if ($r && $r->soort === $s[0]) {
            $actie = $s[2] ?? '';
            if ($actie === '' && !$post) { vapp_scherm_regel($s[0], $r); return; }
            if ($actie === '' && vapp_mag_wijzig($r) && !$r->weg) { vapp_bewaar_regel($s[0], $r); return; }
            if ($post && in_array($actie, ['weg', 'terug'], true) && vapp_mag_wijzig($r) && ($actie === 'weg' || vapp_kan('prullenbak'))) { vapp_zet_weg($r, $actie === 'weg'); return; }
        }
    }
    status_header(404);
    vapp_fout('Deze pagina bestaat niet of is niet van jou.');
}
