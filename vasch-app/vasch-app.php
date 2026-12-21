<?php
/**
 * Plugin Name: Van Asch app
 * Description: Interne app op /app: inkoopbonnen, uren, kilometers, materiaal en installaties. Los van de website-plugin.
 * Version: 1.0.0
 * Author: Van Asch Elektrotechniek
 * Requires PHP: 7.4
 */
if (!defined('ABSPATH')) exit;

define('VAPP_VER', '1.0.0');
define('VAPP_DB', '1');
define('VAPP_DIR', __DIR__);
define('VAPP_MAX_MB', 15);

require VAPP_DIR . '/inc/data.php';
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
    if (!get_role('vasch_monteur')) add_role('vasch_monteur', 'Monteur (Van Asch app)', ['read' => true, 'vasch_app' => true]);
    update_option('vapp_db', VAPP_DB);
}
register_activation_hook(__FILE__, 'vapp_installeer');
add_action('init', function () { if (get_option('vapp_db') !== VAPP_DB) vapp_installeer(); }, 5);

/* ---------- toegang ---------- */
function vapp_beheer() { return current_user_can('manage_options'); }
function vapp_mag() { return vapp_beheer() || current_user_can('vasch_app'); }
/* een monteur heeft niets te zoeken in het WordPress-beheer */
function vapp_alleen_app() { return is_user_logged_in() && current_user_can('vasch_app') && !current_user_can('edit_posts'); }
add_filter('show_admin_bar', function ($aan) { return vapp_alleen_app() ? false : $aan; });
add_action('admin_init', function () {
    if (vapp_alleen_app() && !wp_doing_ajax()) { wp_safe_redirect(vapp_url()); exit; }
});
add_filter('login_redirect', function ($naar, $gevraagd, $user) {
    return $user instanceof WP_User && $user->has_cap('vasch_app') && !$user->has_cap('edit_posts') ? vapp_url() : $naar;
}, 10, 3);
add_action('admin_menu', function () {
    add_menu_page('Van Asch app', 'Van Asch app', 'manage_options', 'vasch-app', function () {
        echo '<div class="wrap"><h1>Van Asch app</h1><p><a class="button button-primary" href="' . esc_url(vapp_url()) . '">Open de app</a></p>'
            . '<p>Nieuwe monteur: <a href="' . esc_url(admin_url('user-new.php')) . '">voeg een gebruiker toe</a> met de rol <strong>Monteur (Van Asch app)</strong>. Een monteur ziet alleen eigen registraties.</p>'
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
        echo wp_json_encode(['name' => 'Van Asch app', 'short_name' => 'Van Asch', 'lang' => 'nl', 'start_url' => vapp_url(), 'scope' => vapp_url(),
            'display' => 'standalone', 'background_color' => '#ffffff', 'theme_color' => '#0b3d2c',
            'icons' => [['src' => $a . 'icon-512.png', 'sizes' => '512x512', 'type' => 'image/png']]]);
        return;
    }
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
    if ($pad === 'klussen') { vapp_scherm_klussen(); return; }
    if ($pad === 'meer') { vapp_scherm_meer(); return; }
    if ($pad === 'export' && vapp_beheer() && $post) { vapp_export(); return; }
    if ($s[0] === 'bestand' && isset($s[1])) { vapp_toon_bestand((int) $s[1]); return; }
    if ($s[0] === 'klus' && isset($s[1])) {
        if ($s[1] === 'nieuw') { $post ? vapp_bewaar_klus(null) : vapp_scherm_klus_form(null); return; }
        $k = vapp_klus((int) $s[1]);
        if ($k) {
            if (($s[2] ?? '') === 'wijzig' && vapp_mag_klus($k)) { $post ? vapp_bewaar_klus($k) : vapp_scherm_klus_form($k); return; }
            if (!isset($s[2])) { vapp_scherm_klus($k); return; }
        }
    }
    if (isset($soorten[$s[0]], $s[1])) {
        if ($s[1] === 'nieuw') { $post ? vapp_bewaar_regel($s[0], null) : vapp_scherm_regel($s[0], null); return; }
        $r = vapp_regel((int) $s[1]);
        if ($r && $r->soort === $s[0]) {
            $actie = $s[2] ?? '';
            if ($actie === '') { $post ? vapp_bewaar_regel($s[0], $r) : vapp_scherm_regel($s[0], $r); return; }
            if ($post && in_array($actie, ['weg', 'terug'], true)) { vapp_zet_weg($r, $actie === 'weg'); return; }
        }
    }
    status_header(404);
    vapp_fout('Deze pagina bestaat niet of is niet van jou.');
}
