<?php
/**
 * Plugin Name: Thuisaccusnel → Van Asch
 * Description: Stuurt alle bezoekers van thuisaccusnel.nl permanent (301) door naar de juiste pagina op vasch.nl. Het WordPress-beheer blijft bereikbaar.
 * Version: 1.0
 * Author: Van Asch Elektrotechniek
 */
if (!defined('ABSPATH')) exit;

add_action('plugins_loaded', function () {
    if (is_admin() || wp_doing_ajax() || wp_doing_cron() || (defined('REST_REQUEST') && REST_REQUEST) || (defined('WP_CLI') && WP_CLI)) return;
    $uri = strtolower((string) ($_SERVER['REQUEST_URI'] ?? '/'));
    if (preg_match('~^/(wp-login\.php|wp-admin|wp-json|xmlrpc\.php)~', $uri)) return;
    $path = trim((string) parse_url($uri, PHP_URL_PATH), '/');
    $to = 'https://vasch.nl/thuisbatterij/';
    $map = [
        '~^(contact|over-ons|over)~' => 'https://vasch.nl/contact/',
        '~^(offerte|aanvraag|advies)~' => 'https://vasch.nl/offerte/?dienst=duurzaam',
        '~salderen~' => 'https://vasch.nl/kennisbank-salderen-stopt-thuisbatterij/',
        '~(hoe-werkt|uitleg)~' => 'https://vasch.nl/kennisbank-thuisbatterij-hoe-werkt-het/',
        '~zonnepanelen~' => 'https://vasch.nl/kennisbank-zonnepanelen-groepenkast/',
        '~(privacy)~' => 'https://vasch.nl/privacyverklaring/',
        '~(voorwaarden)~' => 'https://vasch.nl/algemene-voorwaarden/',
    ];
    foreach ($map as $re => $url) { if (preg_match($re, $path)) { $to = $url; break; } }
    nocache_headers();
    wp_redirect($to, 301, 'Thuisaccusnel');
    exit;
}, 0);
