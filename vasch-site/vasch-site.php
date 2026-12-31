<?php
/**
 * Plugin Name: Van Asch website
 * Description: De nieuwe vasch.nl. Testmodus: alleen zichtbaar voor ingelogde beheerders via ?vasch_preview=1. Live zetten via Instellingen › Van Asch website.
 * Version: 2.20261231.1215
 * Author: Van Asch Elektrotechniek
 * Requires PHP: 7.4
 */
if (!defined('ABSPATH')) exit;

define('VASCH_VER', '6295b9da');

/* www.vasch.nl -> vasch.nl (301), zodat Google één versie van de site ziet */
add_action('init', function () {
    $h = strtolower((string) ($_SERVER['HTTP_HOST'] ?? ''));
    if (strpos($h, 'www.') !== 0 || (defined('WP_CLI') && WP_CLI) || wp_doing_cron()) return;
    $base = untrailingslashit(home_url()); if (stripos($base, '://www.') !== false) return;
    wp_redirect($base . ($_SERVER['REQUEST_URI'] ?? '/'), 301, 'Van Asch'); exit;
}, 0);
define('VASCH_DIR', __DIR__);
/* ontvanger van aanvragen: in te stellen onder Instellingen > Van Asch website (standaard aanvraag@vasch.nl) */
define('VASCH_MAIL_DEFAULT', 'aanvraag@vasch.nl');
/* afzender en antwoordadres van alle aanvraagmails (bevestiging, intern, vervolgmails) */
define('VASCH_MAIL_FROM', 'aanvraag@vasch.nl');
/* ontvangers van aanvragen: één of meer adressen, gescheiden door komma's (22 dec 2026) */
function vasch_mail_lijst($m) { $o = []; foreach (preg_split('~[,;\s]+~', (string) $m) as $x) { $x = sanitize_email($x); if (is_email($x) && !in_array($x, $o, true)) $o[] = $x; } return $o; }
function vasch_mail_to() { $l = vasch_mail_lijst(get_option('vasch_mail_to', '')); return $l ? implode(', ', $l) : VASCH_MAIL_DEFAULT; }

/* ---------- basis ---------- */
function vasch_manifest() {
    static $m = null;
    if ($m === null) $m = json_decode(file_get_contents(VASCH_DIR . '/content/manifest.json'), true) ?: [];
    return $m;
}
function vasch_redirects() {
    static $r = null;
    if ($r === null) $r = json_decode(@file_get_contents(VASCH_DIR . '/content/redirects.json'), true) ?: [];
    return $r;
}
/* bedankt en conceptpagina's (slug eindigt op -concept): noindex, niet in sitemap/IndexNow */
/* Particulier | Zakelijk: zk-pagina's zijn zakelijk, 'mix'-pagina's (gedeeld) volgen de laatst gekozen kant van de bezoeker.
   Google ziet altijd de standaardversie; de zakelijke header/footer staan in een <template>. */
const VASCH_SIDE_MIX = ['contact', 'offerte', 'projecten', 'over-ons', 'werkwijze', 'werkgebied', 'storingen', 'beveiliging', 'bedankt'];
const VASCH_SIDE_JS = "(function(){var b=document.body,m=b.getAttribute('data-side');try{if(m==='zk')localStorage.setItem('vside','zk');else if(m==='pt')localStorage.setItem('vside','pt');else if(m==='mix'){if(/[?&](type|dienst)=zakelijk/.test(location.search))localStorage.setItem('vside','zk');if(localStorage.getItem('vside')==='zk')b.classList.add('zk')}}catch(e){}})()";
const VASCH_SIDE_SWAP_H = "(function(){if(!document.body.classList.contains('zk'))return;var t=document.getElementById('vz-h'),h=document.querySelector('header.hd');if(t&&h)h.replaceWith(t.content.cloneNode(true))})()";
const VASCH_SIDE_SWAP_F = "(function(){if(!document.body.classList.contains('zk'))return;var t=document.getElementById('vz-f'),h=document.querySelector('footer.f5,footer.f4');if(t&&h)h.replaceWith(t.content.cloneNode(true))})()";
const VASCH_SIDE_TXT = "(function(){if(!document.body.classList.contains('zk'))return;document.querySelectorAll('[data-zk]').forEach(function(e){e.textContent=e.getAttribute('data-zk')});document.querySelectorAll('[data-zksrc]').forEach(function(e){e.src=e.getAttribute('data-zksrc');e.removeAttribute('srcset')})})()";
function vasch_side($p) {
    $cls = (string) ($p['bodycls'] ?? '');
    if (preg_match('/(^|\s)zk(\s|$)/', $cls) && file_exists(VASCH_DIR . '/content/_header_zk.html')) return 'zk';
    $s = (string) ($p['slug'] ?? '');
    if (strpos($cls, 'page-pjd') !== false || in_array($s, VASCH_SIDE_MIX, true)) return 'mix';
    if (strpos($cls, 'page-404') !== false || strpos($cls, 'page-wp') !== false || strpos($s, 'kennisbank') === 0 || in_array($s, ['algemene-voorwaarden', 'privacyverklaring', 'sitemap'], true)) return 'neutraal';
    return 'pt';
}

function vasch_is_hidden($s) { return $s === 'bedankt' || substr((string)$s, -8) === '-concept'; }
function vasch_assets() { return plugins_url('assets', __FILE__); }
/* width/height voor <img> (voorkomt verspringen bij laden) */
function vasch_wh($url) {
    static $c = []; if (isset($c[$url])) return $c[$url];
    $f = ''; $a = vasch_assets();
    if (strpos($url, $a) === 0) $f = plugin_dir_path(__FILE__) . 'assets' . substr(strtok($url, '?'), strlen($a));
    else { $id = attachment_url_to_postid($url); if ($id) { $m = wp_get_attachment_image_src($id, 'full'); if ($m) return $c[$url] = ' width="' . (int)$m[1] . '" height="' . (int)$m[2] . '"'; } }
    $d = ($f && file_exists($f)) ? @getimagesize($f) : false;
    return $c[$url] = $d ? ' width="' . (int)$d[0] . '" height="' . (int)$d[1] . '"' : '';
}
/* inlognamen niet openbaar: ?author=N en REST users alleen voor ingelogde beheerders */
add_action('template_redirect', function () {
    if (!is_admin() && isset($_GET['author']) && !current_user_can('list_users')) { wp_safe_redirect(home_url('/'), 301); exit; }
}, 1);
add_filter('rest_endpoints', function ($e) {
    if (!current_user_can('list_users')) { unset($e['/wp/v2/users'], $e['/wp/v2/users/(?P<id>[\\d]+)']); }
    return $e;
});
add_filter('author_link', function () { return home_url('/'); });
add_filter('wp_sitemaps_add_provider', function ($p, $n) { return $n === 'users' ? false : $p; }, 10, 2);
function vasch_base() {
    global $wp_rewrite;
    $pre = ($wp_rewrite && $wp_rewrite->using_index_permalinks()) || !get_option('permalink_structure') ? '/index.php' : '';
    return untrailingslashit(home_url()) . $pre;
}
function vasch_url($slug) { return vasch_base() . '/' . ($slug === '' ? '' : $slug . '/'); }
function vasch_fill($s) {
    $s = vasch_rv_fill($s);
    return strtr($s, [
        '{{T}}' => vasch_assets(),
        '{{U}}' => vasch_base(),
        '{{REST}}' => esc_url(rest_url('vasch/v1/aanvraag')),
        '{{SOCIAL}}' => vasch_social_html(),
        '"{{SAMEAS}}"' => wp_json_encode(array_merge(['https://www.google.com/maps?cid=9886393264014528068'], array_values(array_map(function ($l) { return $l[1]; }, vasch_social_links()))), JSON_UNESCAPED_SLASHES),
    ]);
}
/* ---------- social media (in te vullen onder Instellingen > Van Asch website) ---------- */
function vasch_social_links() {
    $out = [];
    foreach (['facebook' => 'Facebook', 'linkedin' => 'LinkedIn', 'instagram' => 'Instagram'] as $k => $n) {
        $u = trim((string) get_option('vasch_social_' . $k, ''));
        if ($u !== '') $out[$k] = [$n, $u];
    }
    return $out;
}
function vasch_social_html() {
    static $h = null; if ($h !== null) return $h;
    $ic = [
        'facebook' => '<path d="M14 8h3V4h-3a4 4 0 0 0-4 4v2H8v4h2v8h4v-8h3l1-4h-4V8z"/>',
        'linkedin' => '<path d="M4 9h4v12H4zM6 3a2 2 0 1 1 0 4 2 2 0 0 1 0-4zm4 6h4v1.7c.6-1 1.9-2 3.8-2 4 0 4.2 2.6 4.2 6V21h-4v-5.6c0-1.5 0-3.3-2-3.3s-2.3 1.5-2.3 3.2V21h-4z"/>',
        'instagram' => '<path d="M7 2h10a5 5 0 0 1 5 5v10a5 5 0 0 1-5 5H7a5 5 0 0 1-5-5V7a5 5 0 0 1 5-5zm0 2a3 3 0 0 0-3 3v10a3 3 0 0 0 3 3h10a3 3 0 0 0 3-3V7a3 3 0 0 0-3-3zm5 3.5a4.5 4.5 0 1 1 0 9 4.5 4.5 0 0 1 0-9zm0 2a2.5 2.5 0 1 0 0 5 2.5 2.5 0 0 0 0-5zM17.5 5.3a1.2 1.2 0 1 1 0 2.4 1.2 1.2 0 0 1 0-2.4z"/>',
    ];
    $h = '';
    foreach (vasch_social_links() as $k => $l) {
        $h .= '<a href="' . esc_url($l[1]) . '" target="_blank" rel="noopener" aria-label="Van Asch Elektrotechniek op ' . esc_attr($l[0]) . '"><svg viewBox="0 0 24 24" aria-hidden="true" fill="currentColor">' . $ic[$k] . '</svg></a>';
    }
    if ($h !== '') $h = '<div class="f4-so">' . $h . '</div>';
    return $h;
}
/* Google Ads: ID (AW-...) en conversielabels, in te vullen onder Instellingen > Van Asch */
function vasch_ads() {
    $o = get_option('vasch_ads'); $o = is_array($o) ? $o : [];
    $r = ['id' => '', 'generate_lead' => '', 'click_tel' => '', 'click_whatsapp' => ''];
    foreach ($r as $k => $v) $r[$k] = preg_replace('/[^A-Za-z0-9_\-]/', '', (string) ($o[$k] ?? ''));
    if ($r['id'] && !preg_match('/^AW-\d{6,}$/', $r['id'])) $r['id'] = '';
    return $r;
}
function vasch_is_live() { return get_option('vasch_live') === '1'; }
function vasch_preview() {
    return current_user_can('edit_pages') && !empty($_COOKIE['vasch_preview']);
}
function vasch_active() { return vasch_is_live() || vasch_preview(); }

/* Previewcookie aan/uit: ?vasch_preview=1 of 0 (alleen beheerders) */
add_action('init', function () {
    if (!isset($_GET['vasch_preview']) || !current_user_can('edit_pages')) return;
    $on = $_GET['vasch_preview'] === '1';
    setcookie('vasch_preview', $on ? '1' : '', $on ? time() + 30 * DAY_IN_SECONDS : time() - 3600, COOKIEPATH ?: '/', COOKIE_DOMAIN, is_ssl(), true);
    $_COOKIE['vasch_preview'] = $on ? '1' : '';
    wp_safe_redirect(remove_query_arg('vasch_preview'));
    exit;
});

/* Huidige slug uit het request-pad */
function vasch_request_slug() {
    $path = rawurldecode(parse_url($_SERVER['REQUEST_URI'] ?? '/', PHP_URL_PATH) ?: '/');
    $home = parse_url(home_url(), PHP_URL_PATH) ?: '';
    if ($home && strpos($path, $home) === 0) $path = substr($path, strlen($home));
    $path = trim($path, '/');
    if ($path === 'index.php') $path = '';
    if (strpos($path, 'index.php/') === 0) $path = substr($path, 10);
    return trim($path, '/');
}

/* ---------- weergave ---------- */
$GLOBALS['vasch_page'] = null;

add_action('template_redirect', function () {
    if (!vasch_active() || is_admin() || is_feed() || is_customize_preview()) return;
    $slug = vasch_request_slug();
    $m = vasch_manifest();

    // oude adressen met /index.php/ doorsturen naar de nette adressen
    $ps = (string) get_option('permalink_structure');
    $uri = $_SERVER['REQUEST_URI'] ?? '/';
    if ($ps !== '' && strpos($ps, '/index.php') !== 0 && preg_match('~^/index\.php/~', $uri)) {
        wp_redirect(home_url('/' . ltrim(substr($uri, 11), '/')), 301);
        exit;
    }

    $redir = vasch_redirects();
    if (preg_match('~^([a-z0-9-]+)\.html$~', $slug, $x)) {
        $t = $x[1] === 'index' ? '' : $x[1];
        $t = $redir[$t] ?? $t;
        if (isset($m[$t])) { wp_redirect(vasch_url($t), 301); exit; }
    }
    if (isset($redir[$slug])) { wp_redirect(vasch_url($redir[$slug]), 301); exit; }

    if ($slug === 'sitemap.xml' && vasch_is_live()) { vasch_sitemap(); exit; }

    if ($slug === '') {
        $q = array_intersect(array_keys($_GET), ['s', 'p', 'page_id', 'preview', 'cat', 'm', 'feed', 'attachment_id']);
        if ($q) return;
    }
    if (isset($m[$slug])) {
        vasch_render($slug);
        exit;
    }
    if (is_page() && metadata_exists('post', get_queried_object_id(), '_vasch_slug')) { wp_redirect(vasch_url(get_post_meta(get_queried_object_id(), '_vasch_slug', true)), 301); exit; }
    if (is_page()) { vasch_render_wp_page(); exit; }
    if (is_404()) { vasch_render_404(); exit; }
}, 1);

/* Site Kit (Analytics-tag) registreert zich op template_redirect; wij renderen eerder, dus roepen die stappen zelf aan */
function vasch_run_sitekit_tags() {
    global $wp_filter; static $done = false; if ($done || empty($wp_filter['template_redirect'])) return; $done = true;
    foreach ($wp_filter['template_redirect']->callbacks as $prio => $cbs) {
        foreach ($cbs as $cb) {
            $f = $cb['function'];
            try {
                if (is_array($f)) { $file = (new ReflectionMethod(is_object($f[0]) ? get_class($f[0]) : $f[0], $f[1]))->getFileName(); }
                elseif ($f instanceof Closure || is_string($f)) { $file = (new ReflectionFunction($f))->getFileName(); }
                else continue;
                if ($file && strpos($file, '/google-site-kit/') !== false) call_user_func($f);
            } catch (Throwable $e) {}
        }
    }
}
function vasch_prepare($page) {
    vasch_run_sitekit_tags();
    global $wp_query;
    $GLOBALS['vasch_page'] = $page;
    if ($wp_query) { $wp_query->is_404 = false; }
    if (!vasch_is_live()) {
        nocache_headers();
        do_action('litespeed_control_set_nocache', 'vasch preview');
    }
}

function vasch_render($slug) {
    $p = vasch_manifest()[$slug];
    $p['slug'] = $slug;
    if (vasch_is_hidden($slug)) { $p['noindex'] = true; nocache_headers(); }
    vasch_seo_override($p, $slug);
    $main = vasch_main_html($slug);
    if (vasch_edit_mode()) {
        $post = vasch_page_post($slug);
        if ($post) { $dr = (string) get_post_meta($post->ID, '_vasch_draft', true); if ($dr !== '') $main = $dr; }
        $main = vasch_number($main);
        $p['noindex'] = true; nocache_headers();
        $GLOBALS['vasch_edit'] = ['slug' => $slug, 'post' => $post ? $post->ID : 0, 'src' => $main];
    }
    vasch_prepare($p);
    status_header(200);
    vasch_output($p, apply_filters('vasch_main', vasch_fill($main), $slug));
}

/* =====================================================================
   VISUEEL BEWERKEN: teksten, afbeeldingen en blokken op de pagina zelf
   ===================================================================== */
function vasch_page_post($slug) {
    $pg = get_posts(['post_type' => 'page', 'name' => $slug === '' ? 'home' : $slug, 'post_status' => 'any', 'numberposts' => 1, 'meta_key' => '_vasch_slug']);
    return $pg ? $pg[0] : null;
}
function vasch_main_html($slug) {
    $post = vasch_page_post($slug);
    if ($post) { $o = (string) get_post_meta($post->ID, '_vasch_html', true); if ($o !== '') return $o; }
    return (string) file_get_contents(VASCH_DIR . '/content/' . ($slug === '' ? 'index' : $slug) . '.html');
}
function vasch_can_edit() { return is_user_logged_in() && current_user_can('edit_pages') && current_user_can('unfiltered_html'); }
function vasch_edit_mode() { return !empty($_GET['vasch_edit']) && vasch_can_edit(); }
function vasch_edit_url($slug) { return add_query_arg('vasch_edit', '1', vasch_url($slug)); }
/* elk element een vast nummer geven, zodat de editor wijzigingen op de bron kan terugzetten */
function vasch_number($html) {
    $n = 0;
    $parts = preg_split('~(<script\b.*?</script>|<style\b.*?</style>|<!--.*?-->)~is', $html, -1, PREG_SPLIT_DELIM_CAPTURE);
    foreach ($parts as $i => &$part) {
        if ($i % 2) continue;
        $part = preg_replace_callback('~<([a-zA-Z][a-zA-Z0-9-]*)(?=[\s/>])~', function ($m) use (&$n) { $n++; return '<' . $m[1] . ' data-ve="' . $n . '"'; }, $part);
    }
    unset($part);
    return implode('', $parts);
}
/* Tekst voor de Yoast-analyse: zonder scripts en zonder navigatie (kruimelpad, inhoudsopgave), net als Yoast zelf kruimelpaden overslaat */
/* Kopie voor de Yoast-analyse: alleen de leestekst, zonder knoppen, formulieren, reviews en rekentools (zelfde regels als tools/yoast_strip.js) */
function vasch_yoast_copy($html) {
    $c = vasch_fill($html);
    foreach (['#<script\b[^>]*>.*?</script>#is', '#<nav\b[^>]*>.*?</nav>#is', '#<!--yx-->.*?<!--/yx-->#s', '#<form\b[^>]*>.*?</form>#is', '#<button\b[^>]*>.*?</button>#is',
              '#<section class="(?:rv-mini|x-cta)[^"]*"[^>]*>.*?</section>#is', '#<div class="x-act"[^>]*>.*?</div>#is', '#<a class="x-rv"[^>]*>.*?</a>#is',
              '#<ul class="x-ticks"[^>]*>.*?</ul>#is', '#<p class="eyebrow"[^>]*>.*?</p>#is',
              '#<article class="x-card kb-c pj"[^>]*>.*?</article>#is',
              '#<section class="[^"]*\\bkcl\\b[^"]*"[^>]*>.*?</section>#is',
              '#<section\\b[^>]*>(?:(?!</section>).)*?<h2>(?:Ook interessant|Meer over dit onderwerp|Meer over keukens|Alles over uw keukeninstallatie|Alles over uw thuisbatterij|Liever eerst lezen\\?|Meer lezen over thuisbatterijen|Meer uit de kennisbank)</h2>.*?</section>#is'] as $re) {
        $c = preg_replace($re, '', $c);
    }
    return $c;
}
/* Yoast-scores die tijdens het bouwen met de Yoast-analyse (yoastseo, Nederlands) zijn berekend; alleen zolang de pagina niet in de editor is aangepast */
function vasch_yoast_scores($id, $slug) {
    static $sc = null;
    if ($sc === null) { $f = VASCH_DIR . '/content/yoast-scores.json'; $sc = is_file($f) ? (array) json_decode((string) file_get_contents($f), true) : []; }
    if (!isset($sc[$slug]) || (string) get_post_meta($id, '_vasch_html', true) !== '') return;
    $seo = (int) $sc[$slug]['seo']; $read = (int) $sc[$slug]['read'];
    update_post_meta($id, '_yoast_wpseo_linkdex', (string) $seo);
    update_post_meta($id, '_yoast_wpseo_content_score', (string) $read);
    try {
        if (function_exists('YoastSEO') && class_exists('Yoast\\WP\\SEO\\Repositories\\Indexable_Repository')) {
            $repo = YoastSEO()->classes->get('Yoast\\WP\\SEO\\Repositories\\Indexable_Repository');
            $ind = $repo ? $repo->find_by_id_and_type($id, 'post') : null;
            if ($ind) { $ind->primary_focus_keyword_score = $seo; $ind->readability_score = $read; $ind->save(); }
        }
    } catch (\Throwable $e) {}
}
function vasch_copy_for_yoast($id, $html) {
    global $wpdb;
    $copy = vasch_yoast_copy($html);
    $wpdb->update($wpdb->posts, ['post_content' => $copy, 'post_modified' => current_time('mysql'), 'post_modified_gmt' => current_time('mysql', 1)], ['ID' => $id]);
    clean_post_cache($id);
    update_post_meta($id, '_vasch_content_md5', md5($copy));
}
add_action('rest_api_init', function () {
    register_rest_route('vasch/v1', '/edit/(?P<id>\d+)', [
        ['methods' => 'POST', 'permission_callback' => function ($r) { return current_user_can('edit_post', (int) $r['id']) && current_user_can('unfiltered_html'); },
         'callback' => function ($r) {
            $id = (int) $r['id']; $html = (string) $r->get_param('html');
            if (!metadata_exists('post', $id, '_vasch_slug') || strlen($html) < 50) return new WP_Error('vasch', 'Ongeldige pagina', ['status' => 400]);
            if ($r->get_param('mode') === 'draft') {
                update_post_meta($id, '_vasch_draft', wp_slash($html));
                update_post_meta($id, '_vasch_draft_time', current_time('mysql'));
                return ['ok' => true, 'mode' => 'draft'];
            }
            delete_post_meta($id, '_vasch_draft'); delete_post_meta($id, '_vasch_draft_time');
            update_post_meta($id, '_vasch_html', wp_slash($html));
            update_post_meta($id, '_vasch_html_time', current_time('mysql'));
            vasch_copy_for_yoast($id, $html);
            do_action('litespeed_purge_all');
            return ['ok' => true];
         }],
        ['methods' => 'DELETE', 'permission_callback' => function ($r) { return current_user_can('edit_post', (int) $r['id']); },
         'callback' => function ($r) {
            $id = (int) $r['id']; $slug = (string) get_post_meta($id, '_vasch_slug', true);
            delete_post_meta($id, '_vasch_draft'); delete_post_meta($id, '_vasch_draft_time');
            if ($r->get_param('what') === 'draft') return ['ok' => true];
            delete_post_meta($id, '_vasch_html'); delete_post_meta($id, '_vasch_html_time');
            vasch_copy_for_yoast($id, (string) file_get_contents(VASCH_DIR . '/content/' . ($slug === '' ? 'index' : $slug) . '.html'));
            do_action('litespeed_purge_all');
            return ['ok' => true];
         }],
    ]);
});
add_action('wp_enqueue_scripts', function () {
    if (empty($GLOBALS['vasch_edit'])) return;
    $e = $GLOBALS['vasch_edit']; $T = vasch_assets();
    wp_enqueue_media();
    wp_enqueue_style('vasch-editor', $T . '/editor.css', [], VASCH_VER);
    wp_enqueue_script('vasch-editor', $T . '/editor.js', ['media-editor'], VASCH_VER, true);
    wp_add_inline_script('vasch-editor', 'window.VE=' . wp_json_encode([
        'rest' => $e['post'] ? rest_url('vasch/v1/edit/' . $e['post']) : '', 'nonce' => wp_create_nonce('wp_rest'),
        'assets' => $T, 'base' => vasch_base(), 'view' => vasch_url($e['slug']),
        'custom' => $e['post'] ? (string) get_post_meta($e['post'], '_vasch_html_time', true) : '',
        'draft' => $e['post'] ? (string) get_post_meta($e['post'], '_vasch_draft_time', true) : '',
        'seo' => $e['post'] ? get_edit_post_link($e['post'], 'raw') : '',
    ]) . ';', 'before');
}, 30);
add_action('wp_head', function () { if (!empty($GLOBALS['vasch_edit'])) echo "<script>try{sessionStorage.setItem('vi','1')}catch(e){}</script>\n"; }, 1);
add_action('wp_footer', function () {
    if (empty($GLOBALS['vasch_edit'])) return;
    echo '<template id="ve-src">' . $GLOBALS['vasch_edit']['src'] . '</template>';
}, 1);
/* "Pagina bewerken" in de zwarte WordPress-balk op de website */
add_action('admin_bar_menu', function ($bar) {
    if (is_admin() || empty($GLOBALS['vasch_page']) || !vasch_can_edit() || !isset($GLOBALS['vasch_page']['slug']) || $GLOBALS['vasch_page']['slug'] === null) return;
    $slug = $GLOBALS['vasch_page']['slug']; if (!isset(vasch_manifest()[$slug])) return;
    $bar->remove_node('edit');
    $bar->add_node(['id' => 'vasch-edit', 'title' => '<span class="ab-icon dashicons dashicons-edit" style="margin-top:2px"></span>Visueel bewerken', 'href' => vasch_edit_url($slug)]);
}, 80);
/* In WordPress > Pagina's: "Bewerken" opent de pagina zelf om te bewerken; SEO apart */
add_filter('page_row_actions', function ($a, $post) {
    if (!metadata_exists('post', $post->ID, '_vasch_slug')) return $a;
    $slug = (string) get_post_meta($post->ID, '_vasch_slug', true);
    $seo = '<a href="' . esc_url(get_edit_post_link($post->ID)) . '">SEO (Yoast)</a>';
    $new = ['vasch_edit' => '<a href="' . esc_url(vasch_edit_url($slug)) . '"><b>Visueel bewerken</b></a>', 'vasch_seo' => $seo];
    unset($a['edit'], $a['inline hide-if-no-js']);
    return $new + $a;
}, 10, 2);
add_filter('display_post_states', function ($st, $post) {
    if ($post->post_type !== 'page') return $st;
    if (get_post_meta($post->ID, '_vasch_html', true) !== '') $st['vasch_custom'] = 'zelf aangepast';
    if (get_post_meta($post->ID, '_vasch_draft', true) !== '') $st['vasch_draft'] = 'concept klaar';
    return $st;
}, 11, 2);

function vasch_render_wp_page() {
    $post = get_queried_object();
    $p = ['title' => get_the_title($post) . ' | Van Asch Elektrotechniek', 'desc' => '', 'ld' => '', 'bodycls' => 'page-wp', 'scripts' => [], 'slug' => $post->post_name, 'noindex' => vasch_is_live() ? false : true];
    vasch_prepare($p);
    $content = apply_filters('the_content', $post->post_content);
    $g = function ($k) use ($post) { return trim((string) get_post_meta($post->ID, '_vasch_' . $k, true)); };
    $kort = $g('kort'); $on = (array) get_post_meta($post->ID, '_vasch_spec_on', true);
    $meta = ($pl ? '<span>📍 ' . esc_html($pl) . '</span>' : '') . ($g('spec_opgeleverd') && in_array('opgeleverd', $on, true) ? '<span>Opgeleverd: ' . esc_html($g('spec_opgeleverd')) . '</span>' : '') . ($g('klant') ? '<span>' . esc_html($g('klant')) . '</span>' : '');
    $specs = ''; foreach (vasch_pj_specs() as $fields) foreach ($fields as $k => $lbl) { if ($k === 'opgeleverd' || !in_array($k, $on, true) || $g('spec_' . $k) === '') continue; $specs .= '<div><dt>' . esc_html($lbl) . '</dt><dd>' . esc_html($g('spec_' . $k)) . '</dd></div>'; }
    $secs = '';
    foreach (['vraag' => 'De vraag van de klant', 'aanpak' => 'Onze aanpak', 'resultaat' => 'Het resultaat'] as $k => $h) if ($g($k) !== '') $secs .= '<div class="pjd-s"><h2>' . $h . '</h2>' . wpautop(esc_html($g($k))) . '</div>';
    if ($g('quote') !== '') $secs .= '<blockquote class="pjd-q"><span class="rv-st" aria-hidden="true">★★★★★</span><p>“' . esc_html($g('quote')) . '”</p>' . ($g('quote_naam') ? '<cite>' . esc_html($g('quote_naam')) . '</cite>' : '') . '</blockquote>';
    $gal = ''; foreach (array_filter(array_map('absint', explode(',', $g('gal')))) as $gid) { $u2 = wp_get_attachment_image_url($gid, 'large'); if ($u2) $gal .= '<figure><img src="' . esc_url($u2) . '"' . vasch_wh($u2) . ' alt="' . esc_attr(get_post_meta($gid, '_wp_attachment_image_alt', true) ?: $t) . '" loading="lazy"></figure>'; }
    $plain = trim(wp_strip_all_tags($content));
    $extra = ($secs || $gal || ($plain !== '' && $plain !== trim(wp_strip_all_tags(get_the_excerpt($post))))) ? '<section class="x-sec pjd-more"><div class="c"><div class="pjd-cols">' . $secs . ($plain !== '' && $plain !== trim(wp_strip_all_tags(get_the_excerpt($post))) ? '<div class="pjd-s pjd-free">' . $content . '</div>' : '') . '</div>' . ($gal ? '<div class="pf-g pf-g3 pjd-gal2">' . $gal . '</div>' : '') . '</div></section>' : '';
    if (!$kort && !$secs) $kort = trim(wp_strip_all_tags(get_the_excerpt($post)));
    $main = '<section class="x-sec"><div class="c lf-art wp-tekst"><h1>' . esc_html(get_the_title($post)) . '</h1>' . $content . '</div></section>';
    vasch_output($p, $main);
}

function vasch_render_404() {
    $p = ['title' => 'Pagina niet gevonden | Van Asch Elektrotechniek', 'desc' => '', 'ld' => '', 'bodycls' => 'page-404', 'scripts' => [], 'slug' => null, 'noindex' => true];
    vasch_prepare($p);
    status_header(404);
    $f = VASCH_DIR . '/content/_404.html';
    if (file_exists($f)) {
        $main = vasch_fill(file_get_contents($f));
    } else {
        $u = vasch_base();
        $main = '<section class="x-sec"><div class="c wp-tekst" style="padding:80px 0;max-width:720px"><h1>Deze pagina bestaat niet (meer)</h1><p><a class="btn btn-cta" href="' . esc_url($u . '/') . '">Naar de homepage</a></p></div></section>';
    }
    vasch_output($p, $main);
}

/* Clarity en de oude cookiebanner (CookieYes) niet op onze pagina's: wij laden Clarity zelf, pas na toestemming */
function vasch_strip_trackers() {
    global $wp_filter;
    foreach (['wp_head', 'wp_footer', 'wp_body_open', 'wp_enqueue_scripts'] as $hook) {
        if (empty($wp_filter[$hook])) continue;
        foreach ($wp_filter[$hook]->callbacks as $prio => $cbs) {
            foreach ($cbs as $key => $cb) {
                $f = $cb['function'];
                $name = is_string($f) ? $f : (is_array($f) ? (is_object($f[0]) ? get_class($f[0]) : (string) $f[0]) . '::' . $f[1] : '');
                if ($name && preg_match('~clarity|cookieyes|cookie_law|cookielawinfo|\\cky|^cky~i', $name)) {
                    remove_action($hook, $f, $prio);
                }
            }
        }
    }
    foreach (wp_scripts()->queue as $h) { if (preg_match('~cookieyes|cookie-law|cky|clarity~i', $h)) wp_dequeue_script($h); }
}

function vasch_output($p, $main) {
    $T = vasch_assets();
    $canon = $p['slug'] !== null ? vasch_url($p['slug']) : (string) ($GLOBALS['vasch_canon'] ?? '');
    $title = $p['title'];
    $desc = $p['desc'];
    $noindex = !empty($p['noindex']);
    ?><!doctype html>
<html lang="nl"><head>
<meta charset="utf-8"><script>document.documentElement.classList.add('v2');try{var q=location.search;if(/[?&]v1\b/.test(q))localStorage.setItem('vasch_v1','1');if(/[?&]v2\b/.test(q))localStorage.removeItem('vasch_v1');if(localStorage.getItem('vasch_v1'))document.documentElement.classList.remove('v2')}catch(e){}</script><meta name="viewport" id="vvp" content="width=device-width,initial-scale=0.9"><script>/* 90% op telefoon: iOS negeert initial-scale<1 bij device-width, daarom een iets bredere layout die precies past */(function(){try{var w=Math.min(screen.width,screen.height);if(w&&w<768){document.getElementById("vvp").setAttribute("content","width="+Math.round(w/0.9)+",initial-scale=0.9")}}catch(e){}})()</script>
<title><?php echo esc_html(html_entity_decode($title, ENT_QUOTES, 'UTF-8')); ?></title>
<?php if ($desc): ?><meta name="description" content="<?php echo esc_attr(html_entity_decode($desc, ENT_QUOTES, 'UTF-8')); ?>">
<?php endif; ?>
<?php if ($noindex): ?><meta name="robots" content="noindex,follow">
<?php elseif ($canon): ?><link rel="canonical" href="<?php echo esc_url($canon); ?>"><link rel="alternate" hreflang="nl-NL" href="<?php echo esc_url($canon); ?>"><link rel="alternate" hreflang="x-default" href="<?php echo esc_url($canon); ?>">
<?php endif; ?>
<meta property="og:type" content="website"><meta property="og:locale" content="nl_NL"><meta property="og:site_name" content="Van Asch Elektrotechniek">
<meta property="og:title" content="<?php echo esc_attr(html_entity_decode($title, ENT_QUOTES, 'UTF-8')); ?>">
<?php if ($desc): ?><meta property="og:description" content="<?php echo esc_attr(html_entity_decode($desc, ENT_QUOTES, 'UTF-8')); ?>"><?php endif; ?>
<meta property="og:image" content="<?php echo esc_url($T . '/img/vasch-logo-delen.jpg'); ?>"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:type" content="image/jpeg"><meta property="og:image:alt" content="Van Asch Elektrotechniek, elektricien in Amersfoort en Midden-Nederland">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="<?php echo esc_url($T . '/img/vasch-logo-delen.jpg'); ?>">
<?php if ($canon): ?><meta property="og:url" content="<?php echo esc_url($canon); ?>"><?php endif; ?>
<meta name="theme-color" content="#0b2c22">
<link rel="icon" type="image/png" sizes="64x64" href="<?php echo esc_url($T . '/img/favicon-64.png'); ?>"><link rel="icon" type="image/png" sizes="512x512" href="<?php echo esc_url($T . '/img/icon-512.png'); ?>"><link rel="apple-touch-icon" href="<?php echo esc_url($T . '/img/apple-touch-icon.png'); ?>">
<link rel="preload" href="<?php echo esc_url($T . '/fonts/archivo.woff2'); ?>" as="font" type="font/woff2" crossorigin>
<?php if (!empty($p['ld'])): ?><script type="application/ld+json"><?php echo vasch_fill($p['ld']); ?></script>
<?php endif; ?><?php if ($p['slug'] && strpos((string) ($p['ld'] ?? ''), 'BreadcrumbList') === false): ?><script type="application/ld+json"><?php echo wp_json_encode(['@context' => 'https://schema.org', '@type' => 'BreadcrumbList', 'itemListElement' => [['@type' => 'ListItem', 'position' => 1, 'name' => 'Home', 'item' => vasch_url('')], ['@type' => 'ListItem', 'position' => 2, 'name' => trim(explode('|', html_entity_decode($p['title'], ENT_QUOTES, 'UTF-8'))[0]), 'item' => vasch_url($p['slug'])]]], JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES); ?></script>
<?php endif; ?>
<script>window.VB=<?php echo wp_json_encode(vasch_base()); ?>;window.VCL=<?php echo wp_json_encode((string) get_option('clarity_project_id', 'z3wez91fno') ?: 'z3wez91fno'); ?>;
window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}
gtag('consent','default',{analytics_storage:'denied',ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',wait_for_update:500});
gtag('set','ads_data_redaction',true);
(function(){var m=document.cookie.match(/(?:^|; )vasch_consent=([^;]+)/),v=m&&m[1],s=v==='stats'||v==='all',a=v==='ads'||v==='all';if(s||a)gtag('consent','update',{analytics_storage:s?'granted':'denied',ad_storage:a?'granted':'denied',ad_user_data:a?'granted':'denied'})})();
<?php $vads = vasch_ads(); if ($vads['id']): ?>window.VADS=<?php echo wp_json_encode($vads); ?>;gtag('js',new Date());gtag('config',VADS.id,{allow_enhanced_conversions:false});</script>
<script async src="https://www.googletagmanager.com/gtag/js?id=<?php echo esc_attr($vads['id']); ?>"></script><script><?php endif; ?>
/* Google Ads-conversie naast het GA4-event; doet niets zolang er geen Ads-ID is ingevuld */
window.vaschConv=function(k){var V=window.VADS;if(!V||!V.id||!V[k]||!window.gtag)return;gtag('event','conversion',{send_to:V.id+'/'+V[k]})};</script>
<?php vasch_strip_trackers(); wp_head(); ?>
</head><?php $vside = vasch_side($p); ?><body <?php body_class($p['bodycls']); ?> data-side="<?php echo esc_attr($vside); ?>">
<script><?php echo VASCH_SIDE_JS; ?></script>
<?php wp_body_open(); ?>
<a class="skip" href="#main">Naar inhoud</a>
<?php echo vasch_fill(file_get_contents(VASCH_DIR . '/content/' . ($vside === 'zk' ? '_header_zk.html' : '_header.html'))); if ($vside === 'mix') { echo '<template id="vz-h">' . vasch_fill(file_get_contents(VASCH_DIR . '/content/_header_zk.html')) . '</template><script>' . VASCH_SIDE_SWAP_H . '</script>'; } ?>
<main id="main">
<?php echo $main; ?>
</main>
<?php if ($vside === 'mix') echo '<script>' . VASCH_SIDE_TXT . '</script>'; echo vasch_fill(file_get_contents(VASCH_DIR . '/content/' . ($vside === 'zk' ? '_footer_zk.html' : '_footer.html'))); if ($vside === 'mix') { echo '<template id="vz-f">' . vasch_fill(file_get_contents(VASCH_DIR . '/content/_footer_zk.html')) . '</template><script>' . VASCH_SIDE_SWAP_F . '</script>'; } ?>
<?php wp_footer(); ?>
</body></html><?php
}

/* Assets alleen op onze pagina's; thema- en blokstijlen eruit */
add_action('wp_enqueue_scripts', function () {
    if (!$GLOBALS['vasch_page']) return;
    $T = vasch_assets();
    /* snelheid: per pagina een eigen kleine CSS (tools/css_page.py), anders de complete */
    $vs = $GLOBALS['vasch_page']['slug'] ?? null; $vs = ($vs === '') ? 'index' : $vs;
    $vpc = (is_string($vs) && $vs !== '' && preg_match('/^[a-z0-9-]+$/', $vs) && file_exists(__DIR__ . '/assets/pc/' . $vs . '.css')) ? '/pc/' . $vs . '.css' : null;
    wp_enqueue_style('vasch', $T . ($vpc ?: (file_exists(__DIR__ . '/assets/style.min.css') ? '/style.min.css' : '/style.css')), [], VASCH_VER);
    wp_add_inline_style('vasch', 'body.admin-bar .hd.h2{top:32px}@media(max-width:782px){body.admin-bar .hd.h2{top:46px}}.wp-tekst{max-width:760px}.wp-tekst h1{margin:56px 0 24px}.wp-tekst h2{margin-top:36px}.wp-tekst p,.wp-tekst li{line-height:1.7}');
    wp_enqueue_script('vasch-site', $T . '/site.js', [], VASCH_VER, ['strategy' => 'defer', 'in_footer' => false]);
    foreach ((array)($GLOBALS['vasch_page']['scripts'] ?? []) as $js) {
        wp_enqueue_script('vasch-' . sanitize_key(basename($js, '.js')), $T . '/' . $js, [], VASCH_VER, ['strategy' => 'defer', 'in_footer' => false]);
    }
}, 20);

add_action('wp_enqueue_scripts', function () {
    if (!$GLOBALS['vasch_page']) return;
    global $wp_styles;
    foreach ((array)($wp_styles->queue ?? []) as $h) {
        if (preg_match('~^(hello-|elementor|wp-block-library|wp-img-auto|global-styles|classic-theme-styles|core-block|block-style|e-|font-awesome|swiper|google-fonts)~', $h)
            || strpos($h, get_stylesheet()) === 0 || strpos($h, get_template()) === 0) wp_dequeue_style($h);
    }
}, 999);
/* thema-scripts van Hello/Elementor zijn niet nodig op onze pagina's (sneller laden) */
add_action('wp_enqueue_scripts', function () {
    if (!$GLOBALS['vasch_page']) return;
    global $wp_scripts;
    foreach ((array)($wp_scripts->queue ?? []) as $h) if (preg_match('~^(hello-theme|hello-elementor|elementor)~', $h)) wp_dequeue_script($h);
}, 999);
/* AdSense-code van Site Kit niet plaatsen: geen advertenties op de bedrijfssite en scheelt veel laadtijd */
add_filter('googlesitekit_adsense_tag_blocked', '__return_true');

/* ---------- mail: afleverbaarheid (SPF/DKIM-uitlijning + tekstversie) ---------- */
function vasch_html_naar_tekst($html) {
    $t = preg_replace('~<(style|script|head)[^>]*>.*?</\1>~is', '', (string) $html);
    $t = preg_replace_callback('~<a\s[^>]*href=["\']([^"\']+)["\'][^>]*>(.*?)</a>~is', function ($m) {
        $txt = trim(wp_strip_all_tags($m[2])); $url = html_entity_decode($m[1]);
        if (strpos($url, 'mailto:') === 0 || strpos($url, 'tel:') === 0) return $txt;
        return ($txt && $txt !== $url) ? $txt . ' (' . $url . ')' : $url;
    }, $t);
    $t = preg_replace('~<br\s*/?>~i', "\n", $t);
    $t = preg_replace('~</(p|div|tr|h[1-6]|li|table|blockquote)>~i', "\n", $t);
    $t = preg_replace('~</t[hd]>~i', "  ", $t);
    $t = html_entity_decode(wp_strip_all_tags($t), ENT_QUOTES, 'UTF-8');
    $t = preg_replace("~[ \t\x{00A0}]+~u", ' ', $t);
    $t = preg_replace("~ *\n *~", "\n", $t);
    return trim(preg_replace("~\n{3,}~", "\n\n", $t));
}
function vasch_smtp() { $o = get_option('vasch_smtp'); return is_array($o) ? $o + ['host' => '', 'port' => '587', 'user' => '', 'pass' => '', 'aan' => '0'] : ['host' => '', 'port' => '587', 'user' => '', 'pass' => '', 'aan' => '0']; }
add_action('phpmailer_init', function ($m) {
    // Verzenden via een mailservice (bijv. Brevo) i.p.v. de gedeelde webserver
    $o = vasch_smtp();
    if ($o['aan'] === '1' && $o['host'] && $o['user'] && $o['pass']) {
        $m->isSMTP(); $m->Host = $o['host']; $m->Port = (int) $o['port'] ?: 587; $m->SMTPAuth = true;
        $m->Username = $o['user']; $m->Password = $o['pass'];
        $m->SMTPSecure = ((int) $m->Port === 465) ? 'ssl' : 'tls'; $m->Timeout = 20;
    }
}, 98);
add_action('wp_mail_failed', function ($e) { update_option('vasch_mail_fout', wp_date('d-m-Y H:i') . ' – ' . $e->get_error_message(), false); });
add_action('phpmailer_init', function ($m) {
    // Afzender op de envelop gelijk aan het From-adres: dan klopt SPF voor vasch.nl
    // en ondertekent de mailserver het bericht met de DKIM-sleutel van vasch.nl.
    if (stripos((string) $m->From, '@vasch.nl') !== false && empty($m->Sender)) $m->Sender = $m->From;
    if (stripos((string) $m->ContentType, 'html') !== false && trim((string) $m->AltBody) === '') $m->AltBody = vasch_html_naar_tekst($m->Body);
    if (empty($m->Hostname)) $m->Hostname = 'vasch.nl';
}, 99);
add_action('admin_post_vasch_mail_tester', function () {
    // alleen voor een afleverbaarheidstest via mail-tester.com
    if (!current_user_can('manage_options')) wp_die('Geen toegang');
    $to = sanitize_email($_GET['to'] ?? ''); $w = sanitize_key($_GET['w'] ?? 'klant');
    if (!preg_match('~@(srv\d+\.)?mail-tester\.com$~', $to)) wp_die('Alleen mail-tester.com');
    $from = 'From: "Van Asch Elektrotechniek" <' . VASCH_MAIL_FROM . '>';
    [$d, $pairs, $notes] = vasch_mail_sample('thuisbatterij'); $nr = vasch_voorbeeld_nr();
    if ($w === 'intern') $ok = wp_mail($to, 'Nieuwe offerteaanvraag ' . $nr . ' – Jan Jansen – ' . $d, vasch_mail_intern('Offerte', 'Jan Jansen', $d, $pairs, $notes, 'jan@voorbeeld.nl', '06 12345678', admin_url(), $nr), ['Content-Type: text/html; charset=UTF-8', $from, 'Reply-To: Jan Jansen <jan@voorbeeld.nl>']);
    else $ok = wp_mail($to, vasch_mail_cfg()['onderwerp'] . ' (' . $nr . ')', vasch_mail_klant('Jan Jansen', 'Offerte', $d, $pairs, $notes, $nr), ['Content-Type: text/html; charset=UTF-8', $from, 'Reply-To: Van Asch Elektrotechniek <' . VASCH_MAIL_FROM . '>'], vasch_mail_bijlagen($d, 'Offerte'));
    wp_send_json(['ok' => $ok]);
});
add_action('admin_post_vasch_mail_diag', function () {
    if (!current_user_can('manage_options')) wp_die('Geen toegang');
    $info = ['sendmail_path' => ini_get('sendmail_path'), 'sendmail_from' => ini_get('sendmail_from'), 'host' => php_uname('n')];
    global $phpmailer;
    $cap = function ($m) use (&$info) { $info['mailer'] = $m->Mailer; $info['host_smtp'] = $m->Host; $info['sender'] = $m->Sender; $info['from'] = $m->From; $info['alt_len'] = strlen($m->AltBody); $info['alt'] = $m->AltBody; $m->clearAllRecipients(); };
    add_action('phpmailer_init', $cap, 1000);
    wp_mail('diag@example.invalid', 'diag', '<p>diag <a href="https://vasch.nl/">link</a></p>', ['Content-Type: text/html; charset=UTF-8', 'From: "Van Asch" <info@vasch.nl>']);
    remove_action('phpmailer_init', $cap, 1000);
    $wpo = get_option('wpo365_options'); $info['wpo365_mail'] = [];
    if (is_array($wpo)) foreach ($wpo as $k => $v) if (stripos($k, 'mail') !== false && !is_array($v) && stripos($k, 'secret') === false) $info['wpo365_mail'][$k] = $v;
    wp_send_json($info);
});

/* "AI vragen"-knop van Microsoft Clarity (brand agent) niet laden */
add_action('wp_enqueue_scripts', function () {
    if (!vasch_active()) return;
    if (function_exists('wp_dequeue_script_module')) { wp_dequeue_script_module('brand-agent-frontend'); }
    wp_dequeue_script('brand-agent-frontend');
}, 9999);
add_action('wp_footer', function () {
    if (!vasch_active()) return;
    if (function_exists('wp_dequeue_script_module')) { wp_dequeue_script_module('brand-agent-frontend'); }
}, 1);

/* Dubbele head-tags van WP/Yoast weg op onze pagina's */
add_filter('wpseo_frontend_presenters', function ($pr) { return $GLOBALS['vasch_page'] ? [] : $pr; }, 99);
add_filter('wpseo_json_ld_output', function ($d) { return $GLOBALS['vasch_page'] ? false : $d; }, 99);
add_action('wp_head', function () {
    if (!$GLOBALS['vasch_page']) return;
    remove_action('wp_head', '_wp_render_title_tag', 1);
    remove_action('wp_head', 'rel_canonical');
    remove_action('wp_head', 'wp_shortlink_wp_head', 10);
    remove_action('wp_head', 'print_emoji_detection_script', 7);
    remove_action('wp_head', 'feed_links_extra', 3);
    remove_action('wp_head', 'wp_robots', 1);
    remove_action('wp_print_styles', 'print_emoji_styles');
    remove_action('wp_head', 'wp_print_font_faces', 50);
    remove_action('wp_head', 'wp_print_font_faces_from_style_variations', 50);
    remove_action('wp_head', 'feed_links', 2);
    remove_action('wp_head', 'rsd_link');
    remove_action('wp_head', 'wp_generator');
    remove_action('wp_head', 'rest_output_link_wp_head', 10);
    remove_action('wp_head', 'wp_oembed_add_discovery_links');
    remove_action('wp_head', 'wp_site_icon', 99); /* eigen favicon staat al in onze head; WP-site-icoon gaf een tweede, ander icoon */
}, -100);
add_filter('body_class', function ($c) {
    if (!$GLOBALS['vasch_page']) return $c;
    return array_values(array_diff($c, ['error404', 'blog', 'home', 'page', 'page-template-default']));
});

/* ---------- sitemap + robots (live) ---------- */
function vasch_sitemap() {
    header('Content-Type: application/xml; charset=UTF-8');
    echo '<?xml version="1.0" encoding="UTF-8"?>' . "\n" . '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' . "\n";
    $d0 = gmdate('Y-m-d', filemtime(VASCH_DIR . '/content/manifest.json')); $lm = vasch_lastmods();
    foreach (array_keys(vasch_manifest()) as $s) {
        $d = isset($lm[$s]['d']) ? $lm[$s]['d'] : $d0;
        if (vasch_is_hidden($s)) continue;
        $pr = $s === '' ? '1.0' : (strpos($s, 'elektricien-') === 0 || strpos($s, 'kennisbank-') === 0 ? '0.7' : '0.8');
        echo '<url><loc>' . esc_url(vasch_url($s)) . '</loc><lastmod>' . $d . '</lastmod><priority>' . $pr . "</priority></url>\n";
    }
    if (function_exists('vasch_pj_posts')) foreach (vasch_pj_posts() as $pp) echo '<url><loc>' . esc_url($pp->post_name ? home_url('/projecten/' . $pp->post_name . '/') : get_permalink($pp)) . '</loc><lastmod>' . get_the_modified_date('Y-m-d', $pp) . "</lastmod><priority>0.6</priority></url>\n";
    echo '</urlset>';
}
add_filter('wpseo_enable_xml_sitemap', function ($on) { return vasch_is_live() ? false : $on; });
// Yoast-sitemaps uit zodra de site live is; onze /sitemap.xml vroeg serveren
add_filter('option_wpseo', function ($o) { if (vasch_is_live() && is_array($o)) $o['enable_xml_sitemap'] = false; return $o; });
add_action('init', function () {
    if (!vasch_is_live()) return;
    $p = strtok($_SERVER['REQUEST_URI'] ?? '', '?');
    if ($p === '/sitemap.xml') { vasch_sitemap(); exit; }
    if (preg_match('~^/([a-z0-9_-]*sitemap[a-z0-9_-]*\.xml|wp-sitemap[a-z0-9_-]*\.xml)$~', $p)) { wp_redirect(home_url('/sitemap.xml'), 301); exit; }
}, 0);
/* ---------- IndexNow: Bing (en daarmee ook ChatGPT-zoeken, DuckDuckGo, Yahoo) direct laten weten wat er nieuw is ---------- */
define('VASCH_INDEXNOW_KEY', '5ad17fe5a62580f6b83e35e592003434');
add_action('init', function () {
    $p = strtok($_SERVER['REQUEST_URI'] ?? '', '?');
    if ($p === '/' . VASCH_INDEXNOW_KEY . '.txt') { header('Content-Type: text/plain; charset=UTF-8'); echo VASCH_INDEXNOW_KEY; exit; }
    if ($p === '/llms.txt') { header('Content-Type: text/plain; charset=UTF-8'); header('X-Robots-Tag: noindex'); echo vasch_llms_txt(); exit; }
}, 0);
/* llms.txt: korte wegwijzer voor AI-assistenten (ChatGPT, Claude, Perplexity) */
function vasch_llms_txt() {
    $m = vasch_manifest(); $t = function ($x) { return trim(explode('|', html_entity_decode((string) $x, ENT_QUOTES, 'UTF-8'))[0]); };
    $d = function ($x) { return trim(html_entity_decode((string) $x, ENT_QUOTES, 'UTF-8')); };
    $o = "# Van Asch Elektrotechniek\n\n> Gecertificeerd elektrotechnisch installatiebedrijf en elektricien uit Amersfoort. Werkt voor particulieren, bedrijven, VvE's en aannemers in Amersfoort en Midden-Nederland: groepenkast vervangen en uitbreiden, elektra aanleggen, krachtstroom en kookgroepen, keuken voorbereiden (sloop, elektra, water, stucwerk, schilderwerk), thuisbatterijen, verlichting, beveiliging, NEN 3140-inspecties en beheer en onderhoud. Storingsdienst 24/7.\n\n";
    $o .= "- Adres: Bitterkruid 23, 3824 ND Amersfoort\n- Telefoon: 033 202 24 55 (ook voor storingen, dag en nacht)\n- E-mail: info@vasch.nl\n- KvK: 78403855\n- Werkt volgens NEN 1010 en NEN 3140, VCA-gecertificeerd\n- Vaste prijs vooraf; offerte aanvragen via " . vasch_url('offerte') . "\n- Reactie meestal binnen 1 werkdag\n- Laadpalen via zusterbedrijf Laadpuntsnel: https://laadpuntsnel.nl/\n\n";
    $g = ['Belangrijkste pagina\'s' => [], 'Diensten' => [], 'Werkgebied' => [], 'Kennisbank' => []];
    $top = ['', 'diensten', 'werkwijze', 'over-ons', 'projecten', 'contact', 'offerte', 'keuken-check'];
    foreach ($m as $slug => $p) {
        if (vasch_is_hidden($slug) || !empty($p['noindex'])) continue;
        $line = '- [' . ($slug === '' ? 'Home' : $t($p['title'])) . '](' . vasch_url($slug) . ')' . (!empty($p['desc']) ? ': ' . $d($p['desc']) : '');
        if (in_array($slug, $top, true)) $g['Belangrijkste pagina\'s'][] = $line;
        elseif (strpos($slug, 'kennisbank') === 0) $g['Kennisbank'][] = $line;
        elseif (strpos($slug, 'elektricien-') === 0 || preg_match('/-(amersfoort|leusden|soest|utrecht|nijkerk)$/', $slug) || $slug === 'werkgebied') $g['Werkgebied'][] = $line;
        elseif (preg_match('/^(privacy|cookie|algemene|sitemap)/', $slug)) continue;
        else $g['Diensten'][] = $line;
    }
    foreach ($g as $h => $rows) if ($rows) $o .= '## ' . ($h === 'Kennisbank' ? 'Optional' : $h) . "\n\n" . implode("\n", $rows) . "\n\n";
    return $o;
}
/* echte wijzigingsdatum per pagina (tools/lastmod.py) */
function vasch_lastmods() {
    static $lm = null; if ($lm !== null) return $lm;
    $f = VASCH_DIR . '/content/lastmod.json';
    $lm = file_exists($f) ? (json_decode(file_get_contents($f), true) ?: []) : [];
    return $lm;
}
/* na een plugin-update alleen de inhoudelijk gewijzigde pagina's melden bij IndexNow */
add_action('admin_init', function () {
    if (get_option('vasch_lm_ver') === VASCH_VER) return;
    update_option('vasch_lm_ver', VASCH_VER, false);
    $cur = []; foreach (vasch_lastmods() as $s => $v) $cur[$s] = $v['h'];
    $prev = get_option('vasch_lm_prev'); update_option('vasch_lm_prev', $cur, false);
    if (!is_array($prev) || !$prev) return;
    $u = []; foreach ($cur as $s => $h) if (!isset($prev[$s]) || $prev[$s] !== $h) if (!vasch_is_hidden($s)) $u[] = vasch_url($s);
    if ($u) { $u[] = home_url('/sitemap.xml'); update_option('vasch_lm_gemeld', wp_date('d-m-Y H:i') . ': ' . implode(' ', $u), false); vasch_indexnow($u); }
});
function vasch_sitemap_urls() {
    $u = [];
    foreach (array_keys(vasch_manifest()) as $s) if (!vasch_is_hidden($s)) $u[] = vasch_url($s);
    if (function_exists('vasch_pj_posts')) foreach (vasch_pj_posts() as $pp) $u[] = $pp->post_name ? home_url('/projecten/' . $pp->post_name . '/') : get_permalink($pp);
    return array_values(array_unique($u));
}
function vasch_indexnow($urls) {
    $urls = array_values(array_filter(array_unique((array) $urls)));
    if (!$urls || !vasch_is_live()) return 0;
    $ok = 0;
    foreach (array_chunk($urls, 1000) as $part) {
        $r = wp_remote_post('https://api.indexnow.org/indexnow', ['timeout' => 15, 'headers' => ['Content-Type' => 'application/json; charset=utf-8'],
            'body' => wp_json_encode(['host' => wp_parse_url(home_url(), PHP_URL_HOST), 'key' => VASCH_INDEXNOW_KEY, 'keyLocation' => home_url('/' . VASCH_INDEXNOW_KEY . '.txt'), 'urlList' => $part])]);
        $code = is_wp_error($r) ? $r->get_error_message() : wp_remote_retrieve_response_code($r);
        update_option('vasch_indexnow_laatst', wp_date('d-m-Y H:i') . ' – ' . count($part) . ' URL\'s – antwoord ' . $code, false);
        if (!is_wp_error($r) && in_array((int) $code, [200, 202], true)) $ok += count($part);
    }
    return $ok;
}
// bij opslaan van een project of pagina direct melden
add_action('save_post', function ($id, $post) {
    if (wp_is_post_revision($id) || $post->post_status !== 'publish' || !in_array($post->post_type, ['vasch_project', 'page', 'post'], true)) return;
    $url = $post->post_type === 'vasch_project' && $post->post_name ? home_url('/projecten/' . $post->post_name . '/') : get_permalink($post);
    vasch_indexnow([$url, home_url('/projecten/')]);
}, 20, 2);
// alles in één keer melden (beheerder)
add_action('admin_post_vasch_indexnow_alles', function () {
    if (!current_user_can('manage_options')) wp_die('Geen toegang');
    wp_send_json(['ok' => vasch_indexnow(vasch_sitemap_urls()), 'laatst' => get_option('vasch_indexnow_laatst')]);
});
add_filter('robots_txt', function ($out) {
    if (!vasch_is_live()) return $out;
    $out = preg_replace('~^Sitemap:.*$\R?~mi', '', $out);
    return rtrim($out) . "\n\nSitemap: " . home_url('/sitemap.xml') . "\n";
}, PHP_INT_MAX);

/* ---------- aanvragen ---------- */
add_action('init', function () {
    register_post_type('vasch_aanvraag', [
        'label' => 'Aanvragen', 'labels' => ['name' => 'Aanvragen', 'singular_name' => 'Aanvraag'],
        'public' => false, 'show_ui' => true, 'show_in_menu' => true, 'menu_icon' => 'dashicons-email-alt',
        'supports' => ['title', 'editor'], 'capability_type' => 'post',
        'capabilities' => ['create_posts' => 'do_not_allow'], 'map_meta_cap' => true,
    ]);
});

add_action('rest_api_init', function () {
    register_rest_route('vasch/v1', '/aanvraag', [
        'methods' => 'POST',
        'permission_callback' => '__return_true',
        'callback' => 'vasch_aanvraag',
    ]);
});

/* Interne mail aan Van Asch, opgemaakt zoals bij Laadpuntsnel */
/* ---------- mailbouwstenen die ook in Outlook (Word-weergave) goed werken ---------- */
function vasch_mk_btn($href, $txt, $bg, $fg, $border = '') {
    $bd = $border ? 'border:1px solid ' . $border . ';' : '';
    return '<table role="presentation" cellpadding="0" cellspacing="0" border="0" style="border-collapse:separate"><tr>'
        . '<td bgcolor="' . $bg . '" align="center" valign="middle" style="background-color:' . $bg . ';' . $bd . 'border-radius:6px;padding:11px 18px;mso-padding-alt:11px 18px">'
        . '<a href="' . esc_url($href) . '" style="font-family:Arial,Helvetica,sans-serif;font-size:14px;font-weight:bold;line-height:18px;color:' . $fg . ';text-decoration:none">' . $txt . '</a>'
        . '</td></tr></table>';
}
function vasch_mk_btns($btns) {
    $o = '<table role="presentation" cellpadding="0" cellspacing="0" border="0" style="border-collapse:collapse"><tr>';
    foreach ($btns as $i => $b) $o .= '<td valign="top" style="padding:0 ' . ($i < count($btns) - 1 ? '8' : '0') . 'px 8px 0">' . $b . '</td>';
    return $o . '</tr></table>';
}
function vasch_mk_logo($wit = false) {
    $A = vasch_assets();
    return '<img src="' . esc_url($A . '/img/mail/' . ($wit ? 'logo-van-asch-wit.png' : 'logo-van-asch.png')) . '" alt="Van Asch Elektrotechniek" width="190" height="54" style="display:block;width:190px;height:54px;border:0;outline:none">';
}
function vasch_mail_intern($form, $naam, $dienst, $pairs, $notes, $email, $tel, $edit, $nr = '') {
    $tz = new DateTimeZone('Europe/Amsterdam');
    $ref = wp_get_referer() ?: home_url('/');
    $refshow = preg_replace('~^https?://(www\.)?~', '', strtok($ref, '?'));
    $label = $form === 'Offerte' ? 'OFFERTEAANVRAAG' : (stripos($form, 'terugbel') !== false ? 'TERUGBELVERZOEK' : mb_strtoupper('Aanvraag · ' . $form));
    $voornaam = trim(preg_replace('~^([A-Z]\.)+\s*~u', '', $naam)); $voornaam = strtok($voornaam ?: $naam, ' ');
    $num = preg_replace('~[^0-9+]~', '', $tel);
    $nl = preg_replace('~^(\+31|0031)~', '0', $num);
    $telshow = preg_match('~^06\d{8}$~', $nl) ? substr($nl, 0, 2) . ' ' . implode(' ', str_split(substr($nl, 2), 2)) : ($nl ?: $tel);
    $F = 'font-family:Arial,Helvetica,sans-serif;';
    $b = [];
    if ($email) $b[] = vasch_mk_btn('mailto:' . $email . '?subject=' . rawurlencode('Uw aanvraag ' . $nr . ' bij Van Asch Elektrotechniek'), 'Beantwoorden per mail', '#f2b200', '#16241f', '#f2b200');
    if ($num) {
        $b[] = vasch_mk_btn('tel:' . $num, 'Bel ' . esc_html($voornaam), '#ffffff', '#16241f', '#cfdcd6');
        $wa = preg_replace('~^(\+|00)~', '', $num); if (strpos($wa, '0') === 0) $wa = '31' . substr($wa, 1);
        $b[] = vasch_mk_btn('https://wa.me/' . $wa . '?text=' . rawurlencode('Goedendag ' . $voornaam . ', u spreekt met Rolf van Van Asch Elektrotechniek over uw aanvraag ' . $nr . '.'), 'WhatsApp', '#ffffff', '#16241f', '#cfdcd6');
    }
    $knoppen = $b ? vasch_mk_btns($b) : '';
    // alle velden zoals de klant ze invulde
    $tr = ''; $i = 0;
    foreach ($pairs as $pr) {
        if (trim((string) $pr[1]) === '') continue;
        $v = esc_html($pr[1]);
        if (is_email($pr[1])) $v = '<a href="mailto:' . esc_attr($pr[1]) . '" style="color:#1d6b55;text-decoration:none">' . $v . '</a>';
        elseif (preg_match('~^\+?[0-9 ()-]{8,}$~', $pr[1])) $v = '<a href="tel:' . esc_attr(preg_replace('~[^0-9+]~', '', $pr[1])) . '" style="color:#1d6b55;text-decoration:none">' . $v . '</a>';
        else $v = nl2br($v);
        $bg = ($i++ % 2) ? '#ffffff' : '#f6f8f7';
        $tr .= '<tr><td bgcolor="' . $bg . '" style="background-color:' . $bg . ';padding:11px 14px;' . $F . 'font-size:13px;color:#5a6a64;width:40%;vertical-align:top">' . esc_html(rtrim($pr[0], ' ?:')) . '</td>'
            . '<td bgcolor="' . $bg . '" style="background-color:' . $bg . ';padding:11px 14px;' . $F . 'font-size:14px;color:#16241f;font-weight:bold;vertical-align:top">' . $v . '</td></tr>';
    }
    $nb = $notes !== '' ? '<p style="margin:22px 0 8px;' . $F . 'font-size:13px;color:#5a6a64">Opmerkingen</p>'
        . '<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" style="border-collapse:collapse"><tr><td bgcolor="#f6f8f7" style="background-color:#f6f8f7;border-left:3px solid #1d6b55;padding:10px 14px;' . $F . 'font-size:14px;line-height:21px;color:#16241f">' . nl2br(esc_html($notes)) . '</td></tr></table>' : '';
    return '<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" bgcolor="#eef2f0" style="background-color:#eef2f0;border-collapse:collapse"><tr><td align="center" style="padding:24px 10px">'
        . '<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="600" style="width:100%;max-width:600px;border-collapse:collapse">'
        . '<tr><td bgcolor="#0e2a21" align="center" style="background-color:#0e2a21;padding:18px 24px">' . vasch_mk_logo(true) . '</td></tr>'
        . '<tr><td bgcolor="#3da886" style="background-color:#3da886;height:4px;line-height:4px;font-size:4px">&nbsp;</td></tr>'
        . '<tr><td bgcolor="#ffffff" style="background-color:#ffffff;padding:24px 24px 26px">'
        . '<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" style="border-collapse:collapse"><tr>'
        . '<td valign="top"><p style="margin:0;' . $F . 'font-size:12px;letter-spacing:1px;color:#5a6a64">' . esc_html($label) . '</p>'
        . '<p style="margin:6px 0 6px;' . $F . 'font-size:24px;line-height:30px;font-weight:bold;color:#16241f">' . esc_html($naam) . '</p>'
        . ($dienst ? '<span style="' . $F . 'font-size:13px;font-weight:bold;color:#1d6b55;background-color:#e5f4e4">&nbsp;' . esc_html($dienst) . '&nbsp;</span>' : '') . '</td>'
        . ($nr ? '<td valign="top" align="right"><table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr><td bgcolor="#fff3c4" style="background-color:#fff3c4;border-radius:6px;padding:7px 10px;' . $F . 'font-size:13px;font-weight:bold;color:#16241f;white-space:nowrap">' . esc_html($nr) . '</td></tr></table></td>' : '')
        . '</tr></table>'
        . '<div style="height:18px;line-height:18px;font-size:18px">&nbsp;</div>'
        . $knoppen
        . '<div style="height:10px;line-height:10px;font-size:10px">&nbsp;</div>'
        . '<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" style="border-collapse:collapse;border:1px solid #e3e9e6">' . $tr . '</table>'
        . $nb
        . '<p style="margin:22px 0 0;' . $F . 'font-size:12px;line-height:18px;color:#7a8783">Verzonden op ' . esc_html(wp_date('d-m-Y \o\m H:i', null, $tz)) . ' via <a href="' . esc_url($ref) . '" style="color:#1d6b55">' . esc_html($refshow) . '</a> &middot; <a href="' . esc_url($edit) . '" style="color:#1d6b55">Bekijk in WordPress</a></p>'
        . '</td></tr></table></td></tr></table>';
}

/* Bevestiging aan de klant */
/* =====================================================================
   BEVESTIGINGSMAIL AAN DE KLANT – teksten en bijlagen zijn aan te passen
   onder Instellingen > Bevestigingsmail (geen code nodig)
   ===================================================================== */
function vasch_mail_groups() {
    return ['algemeen' => 'Algemeen (meterkast, elektra, verlichting e.d.)', 'thuisbatterij' => 'Thuisbatterij en zonne-energie', 'keuken' => 'Keuken', 'zakelijk' => 'Zakelijk, VvE en inspecties', 'storing' => 'Storing'];
}
function vasch_mail_defaults() {
    $docs = VASCH_DIR . '/assets/img/docs/';
    return [
        'onderwerp' => 'Wij hebben uw aanvraag ontvangen – Van Asch Elektrotechniek',
        'onderwerp_cb' => 'Wij bellen u terug – Van Asch Elektrotechniek',
        'kop' => 'Bedankt, {voornaam}!',
        'intro' => 'Wij hebben uw aanvraag voor {dienst} goed ontvangen en gaan direct voor u aan de slag.',
        'intro_cb' => 'Wij hebben uw terugbelverzoek ontvangen. U hoort meestal binnen 1 werkdag van ons.',
        's1_t' => 'Aanvraag ontvangen', 's1' => 'Wij bekijken uw gegevens en eventuele foto\'s.',
        's2_t' => 'U ontvangt een offerte', 's2' => 'Meestal binnen 1 werkdag: een vaste prijs, of een voorstel om eerst te komen kijken.',
        's3_t' => 'Akkoord en planning', 's3' => 'Na uw akkoord plannen wij samen een datum die u uitkomt.',
        's4_t' => 'Uitvoering en oplevering', 's4' => 'Volgens NEN 1010, met een groepenschema bij oplevering.',
        'algemeen_t' => 'Heeft u nog foto\'s?', 'algemeen' => 'Bijvoorbeeld van uw meterkast met het deurtje open. Dan kunnen wij nog sneller een goede offerte maken.',
        'thuisbatterij_t' => 'Heeft u nog foto\'s?', 'thuisbatterij' => 'Bijvoorbeeld van uw meterkast, uw omvormer en de plek waar de batterij kan komen. Een jaarafrekening of verbruiksoverzicht helpt ons het juiste formaat te adviseren. Goed om te weten: u betaalt pas na de installatie.',
        'keuken_t' => 'Heeft u het leidingschema al?', 'keuken' => 'Stuur ons het leidingschema van uw keukenzaak, de leverdatum en een paar foto\'s van de huidige keuken en de meterkast. Dan plannen wij terug vanaf de leverdatum.',
        'zakelijk_t' => 'Heeft u extra informatie?', 'zakelijk' => 'Een plattegrond, foto\'s van de verdeelkast of een eerder inspectierapport helpen ons om snel een passend voorstel te maken.',
        'storing_t' => 'Is het spoed?', 'storing' => 'Bel ons direct, ook \'s avonds en in het weekend. Foto\'s van de meterkast helpen ons de oorzaak sneller te vinden.',
        'algemeen_doc' => '', 'thuisbatterij_doc' => '', 'keuken_doc' => '', 'zakelijk_doc' => '', 'storing_doc' => '',
        'reviews' => '1', 'reviews_score' => '5,0', 'reviews_tekst' => 'Gemiddeld uit 12 Google-reviews van onze klanten', 'reviews_link' => 'https://g.page/r/CUSOZhNLhjOJEBE',
        'groet' => 'Met vriendelijke groet,', 'naam' => 'Namens het team van Van Asch Elektrotechniek', 'functie' => '',
        'av' => '1', 'brochure_bijlage' => '1', 'fotos' => '1',
        'herinnering_aan' => '1', 'herinnering_dagen' => '3', 'herinnering_onderwerp' => 'Heeft u nog vragen over uw offerte? ({nummer})',
        'herinnering_kop' => 'Heeft u nog vragen, {voornaam}?',
        'herinnering_tekst' => "Een paar dagen geleden stuurden wij u onze offerte ({dienst}). Wij horen graag of alles duidelijk is.

Heeft u nog vragen, wilt u iets aanpassen of eerst even overleggen? Bel of app ons gerust, dan denken wij met u mee. Bent u akkoord, dan kunt u gewoon op deze mail reageren.",
        'review_aan' => '1', 'review_dagen' => '1', 'review_url' => 'https://g.page/r/CUSOZhNLhjOJEBE/review', 'review_onderwerp' => 'Hoe tevreden bent u over ons werk?',
        'review_kop' => 'Bedankt voor uw vertrouwen, {voornaam}!',
        'review_tekst' => "Onlangs hebben wij de klus bij u afgerond ({dienst}). Wij hopen dat u net zo tevreden bent als wij.

Wilt u anderen helpen met een korte review op Google? Het kost u een minuut en helpt ons enorm. Is er toch iets niet naar wens, laat het ons dan direct weten, dan lossen wij het op.",
        '_doc_default' => ['algemeen' => $docs . 'van-asch-flyer-particulier.pdf', 'thuisbatterij' => $docs . 'van-asch-brochure-thuisbatterij.pdf', 'zakelijk' => $docs . 'van-asch-informatie-bij-uw-aanvraag.pdf'],
    ];
}
function vasch_mail_cfg() {
    $d = vasch_mail_defaults(); $o = get_option('vasch_mailcfg', []);
    if (is_array($o)) foreach ($o as $k => $v) if (array_key_exists($k, $d) && $k[0] !== '_' && trim((string) $v) !== '') $d[$k] = $v;
    // ondertekening namens het team (niet meer persoonlijk)
    if (in_array(trim($d['naam']), ['Rolf van Asch', 'Rolf'], true)) { $d['naam'] = 'Namens het team van Van Asch Elektrotechniek'; }
    if (trim($d['functie']) === 'Van Asch Elektrotechniek') $d['functie'] = '';
    return $d;
}
function vasch_mail_group($dienst, $form) {
    $d = strtolower($dienst . ' ' . $form);
    if (preg_match('~batterij|zonne|duurzaam|energie~', $d)) return 'thuisbatterij';
    if (preg_match('~keuken|kookeiland~', $d)) return 'keuken';
    if (preg_match('~zakelijk|bedrijf|nen|vve|inspectie|beheer~', $d)) return 'zakelijk';
    if (preg_match('~storing~', $d)) return 'storing';
    return 'algemeen';
}
/* brochure per groep: eigen upload uit de mediabibliotheek, anders de standaardbrochure */
function vasch_mail_brochure($g) {
    $c = vasch_mail_cfg(); $id = (int) ($c[$g . '_doc'] ?? 0);
    if ($id && ($p = get_attached_file($id)) && file_exists($p)) return ['path' => $p, 'url' => wp_get_attachment_url($id), 'naam' => get_the_title($id)];
    $def = $c['_doc_default'][$g] ?? $c['_doc_default']['algemeen'];
    if ($g !== 'algemeen' && !isset($c['_doc_default'][$g])) {
        $id = (int) $c['algemeen_doc'];
        if ($id && ($p = get_attached_file($id)) && file_exists($p)) return ['path' => $p, 'url' => wp_get_attachment_url($id), 'naam' => get_the_title($id)];
    }
    if (!file_exists($def)) return null;
    $nm = ['van-asch-flyer-particulier.pdf' => 'Flyer Van Asch Elektrotechniek', 'van-asch-brochure-particulier.pdf' => 'Brochure Van Asch Elektrotechniek', 'van-asch-brochure-thuisbatterij.pdf' => 'Brochure thuisbatterij'][basename($def)] ?? 'Informatie bij uw aanvraag';
    return ['path' => $def, 'url' => vasch_assets() . '/img/docs/' . basename($def), 'naam' => $nm];
}
function vasch_mail_bijlagen($dienst, $form) {
    // Geen pdf-bijlagen meer: bijlagen van een nieuwe afzender zorgen bij Hotmail/Outlook voor spam.
    // Brochure en algemene voorwaarden staan als downloadknoppen in de mail.
    return [];
}
function vasch_mail_klant($naam, $form, $dienst, $pairs, $notes, $nr = '') {
    $c = vasch_mail_cfg();
    $voornaam = trim(preg_replace('~^([A-Z]\.)+\s*~u', '', $naam)); $voornaam = strtok($voornaam ?: $naam, ' ') ?: $naam;
    $is_cb = (stripos($form, 'terugbel') !== false);
    $g = vasch_mail_group($dienst, $form);
    $F = 'font-family:Arial,Helvetica,sans-serif;';
    $fill = function ($t) use ($voornaam, $dienst) {
        $t = esc_html($t);
        return strtr($t, ['{voornaam}' => esc_html($voornaam), '{dienst}' => $dienst !== '' ? '<b>' . esc_html($dienst) . '</b>' : 'uw klus']);
    };
    $intro = $is_cb ? $fill($c['intro_cb']) : $fill($c['intro']);
    $introw = str_replace('<b>', '<b style="color:#ffd98a">', $intro);
    $p = function ($html, $extra = '') use ($F) { return '<p style="margin:0 0 14px;' . $F . 'font-size:15px;line-height:23px;color:#16241f;' . $extra . '">' . $html . '</p>'; };
    $kop = function ($t) use ($F) { return '<p style="margin:26px 0 12px;' . $F . 'font-size:17px;line-height:22px;font-weight:bold;color:#16241f">' . $t . '</p>'; };
    // stappen
    $stap = function ($nr, $t, $u, $bg, $fg) use ($F) {
        return '<tr><td valign="top" width="30" style="padding:0 12px 14px 0"><table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr><td bgcolor="' . $bg . '" width="26" height="26" align="center" valign="middle" style="background-color:' . $bg . ';width:26px;height:26px;border-radius:13px;' . $F . 'font-size:13px;font-weight:bold;color:' . $fg . '">' . $nr . '</td></tr></table></td>'
            . '<td valign="top" style="padding:3px 0 14px;' . $F . 'font-size:15px;line-height:21px;color:#16241f"><b>' . esc_html($t) . '</b><br><span style="font-size:14px;color:#5a6a64">' . esc_html($u) . '</span></td></tr>';
    };
    $stappen = $is_cb ? '' : $kop('Zo gaat het nu verder') . '<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" style="border-collapse:collapse">'
        . $stap('&#10003;', $c['s1_t'], $c['s1'], '#1d6b55', '#ffffff') . $stap('2', $c['s2_t'], $c['s2'], '#f2b200', '#16241f')
        . $stap('3', $c['s3_t'], $c['s3'], '#e5f4e4', '#1d6b55') . $stap('4', $c['s4_t'], $c['s4'], '#e5f4e4', '#1d6b55') . '</table>';
    // tip + knoppen
    $wa = 'https://wa.me/31639246625?text=' . rawurlencode('Hallo Van Asch, hierbij nog aanvullende foto\'s voor mijn aanvraag ' . $nr . '.');
    $tip = $is_cb ? '' : '<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" style="border-collapse:collapse;margin:6px 0 0"><tr><td bgcolor="#edf7f3" style="background-color:#edf7f3;padding:18px 18px 10px;border-radius:8px">'
        . '<p style="margin:0 0 4px;' . $F . 'font-size:15px;font-weight:bold;color:#16241f">' . esc_html($c[$g . '_t']) . '</p>'
        . '<p style="margin:0 0 14px;' . $F . 'font-size:14px;line-height:21px;color:#4d5b55">' . esc_html($c[$g]) . '</p>'
        . vasch_mk_btns([vasch_mk_btn($wa, 'Foto\'s sturen via WhatsApp', '#1f9d55', '#ffffff', '#1f9d55'), vasch_mk_btn('tel:+31332022455', 'Bel 033 202 24 55', '#ffffff', '#16241f', '#cfdcd6')])
        . '</td></tr></table>';
    // wat de klant invulde
    $tr = ''; $i = 0;
    foreach ($pairs as $pr) {
        if (trim((string) $pr[1]) === '') continue;
        $bg = ($i++ % 2) ? '#ffffff' : '#f6f8f7';
        $tr .= '<tr><td bgcolor="' . $bg . '" style="background-color:' . $bg . ';padding:10px 14px;' . $F . 'font-size:13px;color:#5a6a64;width:42%;vertical-align:top">' . esc_html(rtrim($pr[0], ' ?:')) . '</td><td bgcolor="' . $bg . '" style="background-color:' . $bg . ';padding:10px 14px;' . $F . 'font-size:14px;color:#16241f;font-weight:bold;vertical-align:top">' . nl2br(esc_html($pr[1])) . '</td></tr>';
    }
    if ($notes !== '') { $bg = ($i++ % 2) ? '#ffffff' : '#f6f8f7'; $tr .= '<tr><td bgcolor="' . $bg . '" style="background-color:' . $bg . ';padding:10px 14px;' . $F . 'font-size:13px;color:#5a6a64;vertical-align:top">Opmerkingen</td><td bgcolor="' . $bg . '" style="background-color:' . $bg . ';padding:10px 14px;' . $F . 'font-size:14px;color:#16241f;vertical-align:top">' . nl2br(esc_html($notes)) . '</td></tr>'; }
    $tabel = $tr ? $kop('Uw aanvraag') . '<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" style="border-collapse:collapse;border:1px solid #e3e9e6">' . $tr . '</table>' : '';
    // downloads als gewone links (geen bijlagen)
    $broch = $is_cb ? null : vasch_mail_brochure($g);
    $avpdf = vasch_assets() . '/img/docs/algemene-voorwaarden-van-asch-elektrotechniek.pdf';
    $dl = '';
    if ($broch) $dl .= '<tr><td style="padding:0 0 8px;' . $F . 'font-size:14px;line-height:20px">&#8226;&nbsp; <a href="' . esc_url($broch['url']) . '" style="color:#1d6b55;font-weight:bold">' . esc_html($broch['naam']) . ' (pdf)</a></td></tr>';
    if ($c['av'] === '1') $dl .= '<tr><td style="padding:0 0 8px;' . $F . 'font-size:14px;line-height:20px">&#8226;&nbsp; <a href="' . esc_url($avpdf) . '" style="color:#1d6b55;font-weight:bold">Algemene voorwaarden (pdf)</a></td></tr>';
    $downloads = $dl ? $kop('Downloads') . '<table role="presentation" cellpadding="0" cellspacing="0" border="0" style="border-collapse:collapse">' . $dl . '</table>' : '';
    $rev = ($c['reviews'] === '1' && !$is_cb) ? $p('<span style="color:#d99a00">&#9733;&#9733;&#9733;&#9733;&#9733;</span>&nbsp; <b>' . esc_html($c['reviews_score']) . '</b> &middot; ' . esc_html($c['reviews_tekst']) . ($c['reviews_link'] ? ' &middot; <a href="' . esc_url($c['reviews_link']) . '" style="color:#1d6b55">Lees de reviews</a>' : ''), 'font-size:13px;line-height:20px;color:#5a6a64;margin-top:22px') : '';
    $spoed = '<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" style="border-collapse:collapse;margin:22px 0 0"><tr><td bgcolor="#fff8e1" style="background-color:#fff8e1;border-left:4px solid #f2b200;padding:12px 14px;' . $F . 'font-size:14px;line-height:20px;color:#16241f"><b>Storing met spoed?</b> Bel <a href="tel:+31332022455" style="color:#16241f;font-weight:bold">033 202 24 55</a>, wij zijn 24/7 bereikbaar.</td></tr></table>';
    return '<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" bgcolor="#eef2f0" style="background-color:#eef2f0;border-collapse:collapse"><tr><td align="center" style="padding:24px 10px">'
        . '<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="600" style="width:100%;max-width:600px;border-collapse:collapse">'
        . '<tr><td bgcolor="#0e2a21" align="left" style="background-color:#0e2a21;padding:22px 28px 0">' . vasch_mk_logo(true) . '</td></tr>'
        . '<tr><td bgcolor="#0e2a21" style="background-color:#0e2a21;padding:18px 28px 0">'
        . '<p style="margin:0 0 10px;' . $F . 'font-size:28px;line-height:34px;font-weight:bold;color:#ffffff">' . $fill($c['kop']) . '</p>'
        . '<p style="margin:0 0 16px;' . $F . 'font-size:16px;line-height:24px;color:#d6e6df">' . $introw . '</p>'
        . ($nr ? '<table role="presentation" cellpadding="0" cellspacing="0" border="0" style="border-collapse:collapse"><tr><td bgcolor="#1d5a45" style="background-color:#1d5a45;border:1px solid #3d7a64;border-radius:6px;padding:8px 14px;' . $F . 'font-size:14px;color:#d6e6df">Uw aanvraagnummer&nbsp; <b style="color:#ffd98a">' . esc_html($nr) . '</b></td></tr></table>' : '')
        . '</td></tr>'
        . ($is_cb ? '<tr><td bgcolor="#0e2a21" style="background-color:#0e2a21;height:24px;line-height:24px;font-size:24px">&nbsp;</td></tr>' : '<tr><td bgcolor="#0e2a21" align="center" style="background-color:#0e2a21;padding:22px 28px 26px"><img src="' . esc_url(vasch_assets() . '/img/mail/licht-aan.jpg') . '" alt="Van Asch Elektrotechniek: van meterkast tot licht aan" width="544" style="display:block;width:100%;max-width:544px;height:auto;border:0"></td></tr>')
        . '<tr><td bgcolor="#f2b200" style="background-color:#f2b200;height:4px;line-height:4px;font-size:4px">&nbsp;</td></tr>'
        . '<tr><td bgcolor="#ffffff" style="background-color:#ffffff;padding:8px 28px 24px">'
        . $stappen . $tip . $tabel . $downloads . $rev . $spoed
        . '<p style="margin:24px 0 0;' . $F . 'font-size:15px;line-height:22px;color:#16241f">' . esc_html($c['groet']) . '<br><b>' . esc_html($c['naam']) . '</b>' . ($c['functie'] !== '' ? '<br><span style="color:#5a6a64">' . esc_html($c['functie']) . '</span>' : '') . '</p>'
        . '</td></tr>'
        . '<tr><td bgcolor="#0e2a21" align="center" style="background-color:#0e2a21;padding:18px 24px;' . $F . 'font-size:12px;line-height:19px;color:#b9d3c8">'
        . '<b style="color:#ffffff">Van Asch Elektrotechniek</b> &middot; Bitterkruid 23, 3824 ND Amersfoort<br>'
        . '<a href="tel:+31332022455" style="color:#ffd98a;text-decoration:none">033 202 24 55</a> &middot; <a href="mailto:aanvraag@vasch.nl" style="color:#ffd98a;text-decoration:none">aanvraag@vasch.nl</a> &middot; <a href="https://vasch.nl" style="color:#ffd98a;text-decoration:none">vasch.nl</a><br>'
        . '<span style="color:#8fb0a3">Op al onze offertes en opdrachten zijn onze <a href="' . esc_url($avpdf) . '" style="color:#b9d3c8">algemene voorwaarden</a> van toepassing.<br>&copy; ' . esc_html(wp_date('Y')) . ' Van Asch Elektrotechniek &middot; Alle rechten voorbehouden &middot; KvK 78403855</span></td></tr>'
        . '</table></td></tr></table>';
}

/* aanvraagnummer: VA-XXX-XXX met willekeurige tekens (geen volgnummer, zodat niemand kan zien hoeveel aanvragen er zijn) */
function vasch_next_nr() {
    $abc = '23456789ABCDEFGHJKMNPQRSTUVWXYZ'; // zonder 0/O, 1/I/L
    for ($try = 0; $try < 20; $try++) {
        $c = ''; for ($i = 0; $i < 6; $i++) $c .= $abc[random_int(0, strlen($abc) - 1)];
        $nr = 'VA-' . substr($c, 0, 3) . '-' . substr($c, 3);
        $dubbel = get_posts(['post_type' => 'vasch_aanvraag', 'post_status' => 'any', 'numberposts' => 1, 'fields' => 'ids', 'meta_key' => '_vasch_nr', 'meta_value' => $nr]);
        if (!$dubbel) return $nr;
    }
    return $nr;
}
/* voorbeeldnummer voor testmails en voorbeelden */
function vasch_voorbeeld_nr() { return 'VA-7KQ-2MX'; }
/* uiterlijke reactiedatum: volgende werkdag (ma–vr) */
function vasch_reactiedatum() {
    $tz = new DateTimeZone('Europe/Amsterdam'); $d = new DateTime('now', $tz); $d->modify('+1 day');
    while ((int) $d->format('N') >= 6) $d->modify('+1 day');
    $dagen = ['', 'maandag', 'dinsdag', 'woensdag', 'donderdag', 'vrijdag', 'zaterdag', 'zondag'];
    $mnd = ['', 'januari', 'februari', 'maart', 'april', 'mei', 'juni', 'juli', 'augustus', 'september', 'oktober', 'november', 'december'];
    return $dagen[(int) $d->format('N')] . ' ' . (int) $d->format('j') . ' ' . $mnd[(int) $d->format('n')];
}
function vasch_aanvraag(WP_REST_Request $r) {
    $p = $r->get_body_params();
    if (!empty($p['website'])) return ['ok' => true];

    $ip = $_SERVER['REMOTE_ADDR'] ?? '';
    $rk = 'vasch_rl_' . md5($ip);
    $n = (int) get_transient($rk);
    if ($n >= 10) return new WP_Error('te_veel', 'Te veel aanvragen achter elkaar. Bel ons op 033 202 24 55.', ['status' => 429]);
    set_transient($rk, $n + 1, HOUR_IN_SECONDS);

    $naam = sanitize_text_field(wp_unslash($p['naam'] ?? ''));
    $email = sanitize_email(wp_unslash($p['email'] ?? ''));
    $tel = sanitize_text_field(wp_unslash($p['telefoon'] ?? ''));
    if (!$naam || (!$email && !$tel)) return new WP_Error('velden', 'Vul uw naam en e-mail of telefoon in.', ['status' => 400]);

    $form = sanitize_text_field(wp_unslash($p['formulier'] ?? 'Aanvraag'));
    $plaats = sanitize_text_field(wp_unslash($p['plaats'] ?? ($p['woonplaats'] ?? '')));
    $dienst = $p['dienst'] ?? '';
    if (is_array($dienst)) $dienst = implode(', ', $dienst);
    $dienst = sanitize_text_field(wp_unslash($dienst));

    $labels = ['herkomst' => 'Herkomst', 'naam' => 'Naam', 'email' => 'E-mail', 'telefoon' => 'Telefoon', 'bedrijf' => 'Bedrijf', 'postcode' => 'Postcode', 'huisnummer' => 'Huisnummer', 'toevoeging' => 'Toevoeging', 'straat' => 'Straat', 'plaats' => 'Plaats', 'woonplaats' => 'Woonplaats', 'dienst' => 'Dienst', 'omschrijving' => 'Omschrijving', 'bericht' => 'Bericht', 'opmerking' => 'Opmerking', 'wanneer' => 'Wanneer', 'gevonden' => 'Gevonden via', 'bron' => 'Bron', 'uitslag' => 'Uitslag check', 'meterkast_check' => 'Meterkast-check', 'leverdatum' => 'Leverdatum keuken', 'onderwerp' => 'Onderwerp', 'bouwjaar' => 'Bouwjaar', 'fase' => 'Aansluiting'];
    $skip = ['website', 'formulier', 'akkoord', '_wpnonce', 'overzicht'];
    // velden verzamelen als [label, waarde]
    $pairs = [];
    $ov = json_decode(wp_unslash($p['overzicht'] ?? ''), true);
    if (is_array($ov) && $ov) {
        foreach ($ov as $ovr) {
            if (!is_array($ovr) || count($ovr) < 2 || trim((string) $ovr[1]) === '') continue;
            $pairs[] = [(string) $ovr[0], (string) $ovr[1]];
        }
        if (!empty($ov[0][1])) $dienst = sanitize_text_field($ov[0][1]);
        foreach (['bron', 'uitslag', 'herkomst'] as $k) {
            $v = trim(wp_unslash((string) ($p[$k] ?? '')));
            if ($v !== '') $pairs[] = [$labels[$k] ?? $k, $v];
        }
    } else {
        foreach ($p as $k => $v) {
            if (in_array($k, $skip, true)) continue;
            if (is_array($v)) $v = implode(', ', $v);
            $v = trim(wp_unslash((string) $v));
            if ($v === '') continue;
            $pairs[] = [$labels[$k] ?? ucfirst(str_replace('_', ' ', $k)), $v];
        }
    }
    // opmerkingen apart
    $notes = '';
    $pairs = array_values(array_filter($pairs, function ($pr) use (&$notes) {
        if (preg_match('~^(opmerking|omschrijving|bericht|toelichting)~i', $pr[0])) { $notes .= ($notes ? "\n" : '') . $pr[1]; return false; }
        return true;
    }));

    // bijlagen
    $att = []; $names = []; $tmpdir = '';
    $files = $r->get_file_params();
    $total = 0;
    foreach ($files as $field => $f) {
        $list = [];
        if (is_array($f['name'])) {
            foreach ($f['name'] as $i => $nm) $list[] = ['name' => $nm, 'tmp_name' => $f['tmp_name'][$i], 'error' => $f['error'][$i], 'size' => $f['size'][$i]];
        } else $list[] = $f;
        foreach ($list as $one) {
            if ($one['error'] !== UPLOAD_ERR_OK || !$one['size'] || count($att) >= 15) continue;
            $total += $one['size'];
            if ($one['size'] > 12 * MB_IN_BYTES || $total > 30 * MB_IN_BYTES) continue;
            $ft = wp_check_filetype_and_ext($one['tmp_name'], $one['name'], ['jpg|jpeg|jpe' => 'image/jpeg', 'png' => 'image/png', 'gif' => 'image/gif', 'webp' => 'image/webp', 'heic' => 'image/heic', 'pdf' => 'application/pdf']);
            if (!$ft['ext'] && !preg_match('~\.heic$~i', $one['name'])) continue;
            if (!$tmpdir) { $tmpdir = trailingslashit(get_temp_dir()) . 'vasch-' . wp_generate_password(10, false); wp_mkdir_p($tmpdir); }
            $dest = $tmpdir . '/' . (count($att) + 1) . '-' . sanitize_file_name(str_replace('_', '-', preg_replace('~^foto_?~', '', $field)) . '-' . $one['name']);
            if (@move_uploaded_file($one['tmp_name'], $dest)) { $att[] = $dest; $names[] = $one['name']; }
        }
    }
    if ($att) $pairs[] = ["Foto's", count($att) . ' bijgevoegd'];

    // ook als tabel voor de klantmail en het overzicht in WordPress
    $th = 'style="text-align:left;padding:6px 14px 6px 0;vertical-align:top;color:#5a6a64;font-weight:600"';
    $rows = '';
    foreach ($pairs as $pr) $rows .= '<tr><th ' . $th . '>' . esc_html($pr[0]) . '</th><td style="padding:6px 0">' . nl2br(esc_html($pr[1])) . '</td></tr>';
    if ($notes !== '') $rows .= '<tr><th ' . $th . '>Opmerkingen</th><td style="padding:6px 0">' . nl2br(esc_html($notes)) . '</td></tr>';

    $nr = vasch_next_nr();
    $subject = $nr . ' [' . $form . '] ' . $naam . ($dienst ? ' – ' . $dienst : '') . ($plaats ? ' – ' . $plaats : '');
    $post_id = wp_insert_post(['post_type' => 'vasch_aanvraag', 'post_status' => 'private', 'post_title' => $subject, 'post_content' => '<table>' . $rows . '</table>']);
    if ($post_id && !is_wp_error($post_id) && !empty($p['herkomst'])) update_post_meta($post_id, '_vasch_herkomst', sanitize_text_field(wp_unslash((string) $p['herkomst'])));
    if ($post_id) { update_post_meta($post_id, '_vasch_nr', $nr); update_post_meta($post_id, '_vasch_email', $email); update_post_meta($post_id, '_vasch_naam', $naam); update_post_meta($post_id, '_vasch_dienst', $dienst); update_post_meta($post_id, '_vasch_status', 'nieuw'); }
    $edit = $post_id ? admin_url('post.php?post=' . (int) $post_id . '&action=edit') : admin_url('edit.php?post_type=vasch_aanvraag');

    $html = vasch_mail_intern($form, $naam, $dienst, $pairs, $notes, $email, $tel, $edit, $nr);
    $fl = strtolower($form);
    if (strpos($fl, 'terugbel') !== false) $soort = 'Nieuw terugbelverzoek';
    elseif (strpos($fl, 'offerte') !== false) $soort = 'Nieuwe offerteaanvraag';
    elseif (strpos($fl, 'check') !== false) $soort = 'Nieuwe ' . $fl;
    else $soort = 'Nieuwe aanvraag';
    $mail_subject = $soort . ' ' . $nr . ' – ' . $naam . ($dienst ? ' – ' . $dienst : '') . ($plaats ? ' – ' . $plaats : '');
    $from = 'From: "Van Asch Elektrotechniek" <' . VASCH_MAIL_FROM . '>';
    $headers = ['Content-Type: text/html; charset=UTF-8', $from];
    if ($email) $headers[] = 'Reply-To: ' . str_replace(['"', "\r", "\n"], '', $naam) . ' <' . $email . '>';
    $sent = wp_mail(vasch_mail_to(), $mail_subject, $html, $headers, $att);
    if (!$sent && $post_id) wp_update_post(['ID' => $post_id, 'post_title' => $subject . ' (MAIL MISLUKT)']);

    foreach ($att as $a) @unlink($a);
    if ($tmpdir) @rmdir($tmpdir);

    // bevestiging aan klant
    if ($sent && $email) {
        $is_cb = (stripos($form, 'terugbel') !== false);
        $mc = vasch_mail_cfg();
        wp_mail($email, ($is_cb ? $mc['onderwerp_cb'] : $mc['onderwerp']) . ' (' . $nr . ')',
            vasch_mail_klant($naam, $form, $dienst, $pairs, $notes, $nr),
            ['Content-Type: text/html; charset=UTF-8', $from, 'Reply-To: Van Asch Elektrotechniek <' . VASCH_MAIL_FROM . '>'], vasch_mail_bijlagen($dienst, $form));
    }
    return ['ok' => true, 'nr' => $nr];
}

/* =====================================================================
   VERVOLGMAILS: status per aanvraag, herinnering na de offerte en reviewverzoek na oplevering
   ===================================================================== */
function vasch_statussen() {
    return ['nieuw' => 'Nieuw', 'offerte' => 'Offerte verstuurd', 'akkoord' => 'Akkoord', 'afgewezen' => 'Afgewezen', 'opgeleverd' => 'Opgeleverd'];
}
function vasch_set_status($id, $st) {
    if (!isset(vasch_statussen()[$st])) return;
    update_post_meta($id, '_vasch_status', $st);
    update_post_meta($id, '_vasch_status_tijd', time());
}
function vasch_werkdagen_later($ts, $n) {
    $d = (new DateTime('@' . $ts))->setTimezone(new DateTimeZone('Europe/Amsterdam'));
    while ($n > 0) { $d->modify('+1 day'); if ((int) $d->format('N') < 6) $n--; }
    return $d->getTimestamp();
}
/* kolom en snelle knoppen in WordPress > Aanvragen */
add_filter('manage_vasch_aanvraag_posts_columns', function ($c) {
    $n = [];
    foreach ($c as $k => $v) { $n[$k] = $v; if ($k === 'title') { $n['vasch_status'] = 'Status'; $n['vasch_herkomst'] = 'Herkomst'; } }
    return $n;
});
add_action('manage_vasch_aanvraag_posts_custom_column', function ($col, $id) {
    if ($col === 'vasch_herkomst') { $h = get_post_meta($id, '_vasch_herkomst', true); echo $h ? esc_html(preg_replace('~^Binnengekomen via ~', '', $h)) : '<span style="color:#8c8f94">onbekend</span>'; return; }
    if ($col !== 'vasch_status') return;
    $st = get_post_meta($id, '_vasch_status', true) ?: 'nieuw';
    $kleur = ['nieuw' => '#f2b200', 'offerte' => '#2271b1', 'akkoord' => '#1d6b55', 'afgewezen' => '#8c8f94', 'opgeleverd' => '#0e2a21'][$st] ?? '#8c8f94';
    echo '<span style="display:inline-block;padding:2px 8px;border-radius:10px;background:' . $kleur . ';color:#fff;font-weight:600;font-size:12px">' . esc_html(vasch_statussen()[$st] ?? $st) . '</span>';
    $extra = [];
    if (get_post_meta($id, '_vasch_herinnering', true)) $extra[] = 'herinnering verstuurd';
    if (get_post_meta($id, '_vasch_review', true)) $extra[] = 'reviewverzoek verstuurd';
    if ($extra) echo '<br><small style="color:#646970">' . esc_html(implode(', ', $extra)) . '</small>';
    $links = [];
    foreach (vasch_statussen() as $k => $lbl) if ($k !== $st && $k !== 'nieuw') $links[] = '<a href="' . esc_url(wp_nonce_url(admin_url('admin-post.php?action=vasch_status&id=' . $id . '&st=' . $k), 'vasch_status_' . $id)) . '">' . esc_html($lbl) . '</a>';
    echo '<div class="row-actions visible" style="position:static;margin-top:4px">' . implode(' | ', $links) . '</div>';
}, 10, 2);
add_action('admin_post_vasch_status', function () {
    $id = (int) ($_GET['id'] ?? 0);
    if (!$id || !current_user_can('edit_post', $id) || !wp_verify_nonce($_GET['_wpnonce'] ?? '', 'vasch_status_' . $id)) wp_die('Geen toegang');
    vasch_set_status($id, sanitize_key($_GET['st'] ?? ''));
    wp_safe_redirect(wp_get_referer() ?: admin_url('edit.php?post_type=vasch_aanvraag')); exit;
});
add_action('add_meta_boxes', function () {
    add_meta_box('vasch_status', 'Status en vervolgmails', function ($post) {
        $st = get_post_meta($post->ID, '_vasch_status', true) ?: 'nieuw';
        wp_nonce_field('vasch_status_box', 'vasch_status_nonce');
        foreach (vasch_statussen() as $k => $lbl) echo '<label style="display:block;margin:3px 0"><input type="radio" name="vasch_status" value="' . $k . '"' . checked($st, $k, false) . '> ' . esc_html($lbl) . '</label>';
        $c = vasch_mail_cfg(); $em = get_post_meta($post->ID, '_vasch_email', true);
        echo '<p style="color:#646970;font-size:12px;margin-top:10px">';
        if (!$em) echo 'Geen e-mailadres bekend: er gaan geen vervolgmails.';
        else {
            echo 'Bij "Offerte verstuurd": ' . ($c['herinnering_aan'] === '1' ? 'na ' . (int) $c['herinnering_dagen'] . ' werkdagen een herinnering' : 'herinnering staat uit') . '.<br>';
            echo 'Bij "Opgeleverd": ' . ($c['review_aan'] === '1' && $c['review_url'] ? 'na ' . (int) $c['review_dagen'] . ' dag(en) een reviewverzoek' : 'reviewverzoek staat uit of er is nog geen reviewlink') . '.';
        }
        echo '</p>';
        if ($t = get_post_meta($post->ID, '_vasch_herinnering', true)) echo '<p style="font-size:12px">Herinnering verstuurd op ' . esc_html(wp_date('j-m-Y H:i', (int) $t)) . '</p>';
        if ($t = get_post_meta($post->ID, '_vasch_review', true)) echo '<p style="font-size:12px">Reviewverzoek verstuurd op ' . esc_html(wp_date('j-m-Y H:i', (int) $t)) . '</p>';
    }, 'vasch_aanvraag', 'side', 'high');
});
add_action('save_post_vasch_aanvraag', function ($id) {
    if (!isset($_POST['vasch_status_nonce']) || !wp_verify_nonce($_POST['vasch_status_nonce'], 'vasch_status_box') || !current_user_can('edit_post', $id)) return;
    $st = sanitize_key($_POST['vasch_status'] ?? '');
    if ($st && $st !== get_post_meta($id, '_vasch_status', true)) vasch_set_status($id, $st);
});
/* elk uur kijken welke vervolgmails klaarstaan */
add_action('init', function () { if (!wp_next_scheduled('vasch_vervolgmails')) wp_schedule_event(time() + 300, 'hourly', 'vasch_vervolgmails'); });
add_action('vasch_vervolgmails', 'vasch_vervolgmails_run');
function vasch_vervolgmails_run() {
    $c = vasch_mail_cfg(); $nu = time();
    $from = ['Content-Type: text/html; charset=UTF-8', 'From: "Van Asch Elektrotechniek" <' . VASCH_MAIL_FROM . '>', 'Reply-To: Van Asch Elektrotechniek <' . VASCH_MAIL_FROM . '>'];
    $uur = (int) wp_date('G', $nu); if ($uur < 9 || $uur > 19) return; // alleen overdag versturen
    $q = get_posts(['post_type' => 'vasch_aanvraag', 'post_status' => 'any', 'numberposts' => 50, 'meta_query' => [['key' => '_vasch_status', 'value' => ['offerte', 'opgeleverd'], 'compare' => 'IN']]]);
    foreach ($q as $p) {
        $st = get_post_meta($p->ID, '_vasch_status', true); $t = (int) get_post_meta($p->ID, '_vasch_status_tijd', true);
        $em = get_post_meta($p->ID, '_vasch_email', true); if (!$em || !$t) continue;
        $naam = get_post_meta($p->ID, '_vasch_naam', true); $nr = get_post_meta($p->ID, '_vasch_nr', true); $dienst = get_post_meta($p->ID, '_vasch_dienst', true);
        if ($st === 'offerte' && $c['herinnering_aan'] === '1' && !get_post_meta($p->ID, '_vasch_herinnering', true) && $nu >= vasch_werkdagen_later($t, max(1, (int) $c['herinnering_dagen']))) {
            if (wp_mail($em, vasch_vul($c['herinnering_onderwerp'], $naam, $nr, $dienst), vasch_mail_vervolg('herinnering', $naam, $nr, $dienst), $from)) update_post_meta($p->ID, '_vasch_herinnering', $nu);
        }
        if ($st === 'opgeleverd' && $c['review_aan'] === '1' && $c['review_url'] && !get_post_meta($p->ID, '_vasch_review', true) && $nu >= $t + max(0, (int) $c['review_dagen']) * DAY_IN_SECONDS) {
            if (wp_mail($em, vasch_vul($c['review_onderwerp'], $naam, $nr, $dienst), vasch_mail_vervolg('review', $naam, $nr, $dienst), $from)) update_post_meta($p->ID, '_vasch_review', $nu);
        }
    }
}
function vasch_vul($t, $naam, $nr, $dienst) {
    $vn = trim(strtok((string) $naam, ' ')) ?: (string) $naam;
    return strtr((string) $t, ['{voornaam}' => $vn, '{nummer}' => (string) $nr, '{dienst}' => $dienst !== '' ? mb_strtolower((string) $dienst) : 'uw klus']);
}
function vasch_mail_vervolg($soort, $naam, $nr, $dienst) {
    $c = vasch_mail_cfg(); $A = vasch_assets();
    $kop = esc_html(vasch_vul($c[$soort . '_kop'], $naam, $nr, $dienst));
    $tekst = nl2br(esc_html(vasch_vul($c[$soort . '_tekst'], $naam, $nr, $dienst)));
    if ($soort === 'review') {
        $knop = '<a href="' . esc_url($c['review_url']) . '" style="display:inline-block;background:#f2b200;color:#16241f;border-radius:10px;padding:15px 22px;font-size:16px;font-weight:700;text-decoration:none">&#9733; Schrijf een review op Google</a>';
        $extra = '<div style="margin:18px 0 0;text-align:center;color:#f2b200;font-size:30px;letter-spacing:6px">&#9733;&#9733;&#9733;&#9733;&#9733;</div>';
    } else {
        $wa = 'https://wa.me/31639246625?text=' . rawurlencode('Hallo Van Asch, ik heb een vraag over offerte ' . $nr . '.');
        $knop = '<a href="tel:+31332022455" style="display:inline-block;background:#f2b200;color:#16241f;border-radius:10px;padding:14px 20px;font-size:15px;font-weight:700;text-decoration:none">Bel 033 202 24 55</a> &nbsp; <a href="' . esc_url($wa) . '" style="display:inline-block;background:#25d366;color:#ffffff;border-radius:10px;padding:14px 20px;font-size:15px;font-weight:700;text-decoration:none">WhatsApp</a>';
        $extra = '';
    }
    return '<div style="background:#eef2f0;padding:24px 10px;font-family:Arial,Helvetica,sans-serif">'
        . '<table role="presentation" cellpadding="0" cellspacing="0" style="max-width:600px;width:100%;margin:0 auto;background:#ffffff;border-collapse:separate;border-radius:14px;overflow:hidden">'
        . '<tr><td style="padding:18px 24px 14px;text-align:center"><img src="' . esc_url($A . '/img/mail/logo-van-asch.png') . '" alt="Van Asch Elektrotechniek" width="210" style="display:inline-block;width:210px;height:auto"></td></tr>'
        . '<tr><td style="background:#0e2a21;background-image:radial-gradient(80% 120% at 90% 0%,#1d5a45 0%,#0e2a21 65%);padding:30px 28px;border-top:4px solid #f2b200;color:#ffffff"><div style="font-size:24px;line-height:1.25;font-weight:700">' . $kop . '</div>'
        . ($nr ? '<div style="margin-top:14px"><span style="display:inline-block;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.22);border-radius:999px;padding:6px 13px;font-size:13px;color:#d6e6df">Aanvraagnummer <b style="color:#ffd98a">' . esc_html($nr) . '</b></span></div>' : '') . $extra . '</td></tr>'
        . '<tr><td style="padding:28px;font-size:15px;line-height:1.65;color:#16241f">' . $tekst . '<div style="margin:24px 0 4px">' . $knop . '</div>'
        . '<p style="margin:24px 0 0">' . esc_html($c['groet']) . '<br><b>' . esc_html($c['naam']) . '</b>' . ($c['functie'] !== '' ? '<br><span style="color:#5a6a64">' . esc_html($c['functie']) . '</span>' : '') . '</p></td></tr>'
        . '<tr><td style="background:#0e2a21;padding:18px 28px;text-align:center;font-size:12px;line-height:1.7;color:#9fc2b4"><b style="color:#ffffff">Van Asch Elektrotechniek</b> &middot; Bitterkruid 23, 3824 ND Amersfoort<br><a href="tel:+31332022455" style="color:#ffd98a;text-decoration:none">033 202 24 55</a> &middot; <a href="mailto:aanvraag@vasch.nl" style="color:#ffd98a;text-decoration:none">aanvraag@vasch.nl</a> &middot; <a href="https://vasch.nl" style="color:#ffd98a;text-decoration:none">vasch.nl</a></td></tr>'
        . '</table></div>';
}

/* ---------- Instellingen > Bevestigingsmail: teksten en brochures zelf aanpassen ---------- */
add_action('admin_menu', function () {
    add_options_page('Bevestigingsmail', 'Bevestigingsmail', 'manage_options', 'vasch-mail', 'vasch_mail_settings_page');
});
function vasch_mail_sample($g) {
    $d = ['algemeen' => 'Groepenkast vervangen', 'thuisbatterij' => 'Thuisbatterij', 'keuken' => 'Keuken voorbereiden', 'zakelijk' => 'Zakelijk', 'storing' => 'Storing'][$g] ?? 'Groepenkast vervangen';
    return [$d, [['Naam', 'Jan Jansen'], ['E-mail', 'jan@voorbeeld.nl'], ['Telefoon', '06 12345678'], ['Plaats', 'Amersfoort'], ['Dienst', $d]], 'Dit is een voorbeeld.'];
}
add_action('admin_post_vasch_mail_preview', function () {
    if (!current_user_can('manage_options')) wp_die('Geen toegang');
    $g = sanitize_key($_GET['g'] ?? 'algemeen');
    if (in_array($g, ['herinnering', 'review'], true)) { echo '<!doctype html><meta charset="utf-8"><title>Voorbeeld</title><body style="margin:0">' . vasch_mail_vervolg($g, 'Jan Jansen', vasch_voorbeeld_nr(), 'Thuisbatterij') . '</body>'; exit; }
    [$d, $pairs, $notes] = vasch_mail_sample($g);
    echo '<!doctype html><meta charset="utf-8"><title>Voorbeeld bevestigingsmail</title><body style="margin:0">' . vasch_mail_klant('Jan Jansen', 'Offerte', $d, $pairs, $notes, vasch_voorbeeld_nr()) . '</body>';
    exit;
});
add_action('admin_post_vasch_mail_test', function () {
    if (!current_user_can('manage_options') || !check_admin_referer('vasch_mail_test')) wp_die('Geen toegang');
    $g = sanitize_key($_POST['g'] ?? 'algemeen'); [$d, $pairs, $notes] = vasch_mail_sample($g);
    $to = wp_get_current_user()->user_email; $c = vasch_mail_cfg();
    $ok = wp_mail($to, '[TEST] ' . $c['onderwerp'] . ' (' . vasch_voorbeeld_nr() . ')', vasch_mail_klant('Jan Jansen', 'Offerte', $d, $pairs, $notes, vasch_voorbeeld_nr()),
        ['Content-Type: text/html; charset=UTF-8', 'From: "Van Asch Elektrotechniek" <' . VASCH_MAIL_FROM . '>'], vasch_mail_bijlagen($d, 'Offerte'));
    wp_safe_redirect(add_query_arg(['page' => 'vasch-mail', 'test' => $ok ? 'ok' : 'fout', 'to' => rawurlencode($to)], admin_url('options-general.php'))); exit;
});
function vasch_mail_settings_page() {
    if (!current_user_can('manage_options')) return;
    $d = vasch_mail_defaults();
    if (isset($_POST['vasch_mailcfg']) && check_admin_referer('vasch_mailcfg')) {
        $in = (array) wp_unslash($_POST['vasch_mailcfg']); $o = [];
        foreach ($d as $k => $v) {
            if ($k[0] === '_') continue;
            if (in_array($k, ['reviews', 'av', 'brochure_bijlage', 'fotos', 'herinnering_aan', 'review_aan'], true)) { $o[$k] = !empty($in[$k]) ? '1' : '0'; continue; }
            if (substr($k, -4) === '_doc') { $o[$k] = (string) absint($in[$k] ?? 0) ?: ''; continue; }
            $val = (string) ($in[$k] ?? '');
            if ($k === 'review_url') { $o[$k] = esc_url_raw(trim((string) ($in[$k] ?? ''))); continue; }
            if (in_array($k, ['herinnering_dagen', 'review_dagen'], true)) { $o[$k] = (string) max(0, min(30, (int) ($in[$k] ?? 0))); continue; }
            if ($k === 'reviews_link') { $o[$k] = esc_url_raw(trim((string) ($in[$k] ?? ''))); continue; }
            $o[$k] = in_array($k, ['onderwerp', 'onderwerp_cb', 'kop', 'groet', 'naam', 'functie', 'reviews_score', 'herinnering_onderwerp', 'herinnering_kop', 'review_onderwerp', 'review_kop'], true) || substr($k, -2) === '_t' ? sanitize_text_field($val) : sanitize_textarea_field($val);
        }
        update_option('vasch_mailcfg', $o, false);
        echo '<div class="updated"><p>Bevestigingsmail opgeslagen.</p></div>';
    }
    if (isset($_POST['vasch_mail_reset']) && check_admin_referer('vasch_mail_reset')) { delete_option('vasch_mailcfg'); echo '<div class="updated"><p>Standaardteksten teruggezet.</p></div>'; }
    if (isset($_GET['test'])) echo '<div class="' . ($_GET['test'] === 'ok' ? 'updated' : 'error') . '"><p>' . ($_GET['test'] === 'ok' ? 'Testmail verstuurd naar ' . esc_html(rawurldecode($_GET['to'] ?? '')) . '.' : 'Testmail kon niet worden verstuurd.') . '</p></div>';
    $c = vasch_mail_cfg(); $o = get_option('vasch_mailcfg', []); $o = is_array($o) ? $o : [];
    $val = function ($k) use ($c) { return esc_attr($c[$k]); };
    $txt = function ($k, $label, $help = '') use ($val) { echo '<tr><th><label for="vm-' . $k . '">' . $label . '</label></th><td><input type="text" class="large-text" id="vm-' . $k . '" name="vasch_mailcfg[' . $k . ']" value="' . $val($k) . '">' . ($help ? '<p class="description">' . $help . '</p>' : '') . '</td></tr>'; };
    $area = function ($k, $label, $help = '') use ($c) { echo '<tr><th><label for="vm-' . $k . '">' . $label . '</label></th><td><textarea class="large-text" rows="3" id="vm-' . $k . '" name="vasch_mailcfg[' . $k . ']">' . esc_textarea($c[$k]) . '</textarea>' . ($help ? '<p class="description">' . $help . '</p>' : '') . '</td></tr>'; };
    $chk = function ($k, $label) use ($c) { echo '<label style="display:block;margin:4px 0"><input type="checkbox" name="vasch_mailcfg[' . $k . ']" value="1"' . checked($c[$k], '1', false) . '> ' . $label . '</label>'; };
    wp_enqueue_media();
    echo '<div class="wrap"><h1>Bevestigingsmail aan de klant</h1><p>Deze mail krijgt de klant direct na een aanvraag op de website. Pas hier de teksten en brochures aan; u hoeft niets met code te doen. Gebruik <code>{voornaam}</code> en <code>{dienst}</code> om de naam en de gekozen dienst in te vullen.</p>';
    echo '<p>';
    foreach (vasch_mail_groups() as $g => $lbl) echo '<a class="button" target="_blank" href="' . esc_url(admin_url('admin-post.php?action=vasch_mail_preview&g=' . $g)) . '">Voorbeeld: ' . esc_html(strtok($lbl, ' (')) . '</a> ';
    echo '</p>';
    echo '<form method="post">'; wp_nonce_field('vasch_mailcfg'); echo '<input type="hidden" name="vasch_mailcfg[_]" value="1">';
    echo '<h2>Algemeen</h2><table class="form-table">';
    $txt('onderwerp', 'Onderwerp (offerte/contact)'); $txt('onderwerp_cb', 'Onderwerp (terugbelverzoek)'); $txt('kop', 'Kop', 'Bijvoorbeeld: Bedankt, {voornaam}!');
    $area('intro', 'Introtekst'); $area('intro_cb', 'Introtekst terugbelverzoek');
    echo '</table><h2>Zo gaat het nu verder</h2><table class="form-table">';
    for ($i = 1; $i <= 4; $i++) { $txt('s' . $i . '_t', 'Stap ' . $i . ' – titel'); $area('s' . $i, 'Stap ' . $i . ' – tekst'); }
    echo '</table><h2>Per dienst: tip en brochure</h2><p>De mail kiest automatisch de juiste tip en brochure bij de dienst die de klant aanvraagt. Upload een eigen pdf in de mediabibliotheek, of laat leeg voor de standaardbrochure.</p><table class="form-table">';
    foreach (vasch_mail_groups() as $g => $lbl) {
        echo '<tr><th colspan="2" style="padding-bottom:0"><h3 style="margin:10px 0 0">' . esc_html($lbl) . '</h3></th></tr>';
        $txt($g . '_t', 'Titel tip'); $area($g, 'Tekst tip');
        $id = (int) ($o[$g . '_doc'] ?? 0); $def = $d['_doc_default'][$g] ?? null;
        $cur = $id ? get_the_title($id) . ' (eigen upload)' : ($def ? basename($def) . ' (standaard)' : ($g === 'algemeen' ? '—' : 'Zelfde als Algemeen'));
        echo '<tr><th>Brochure (pdf)</th><td><input type="hidden" name="vasch_mailcfg[' . $g . '_doc]" value="' . ($id ?: '') . '" class="vm-doc"><span class="vm-doc-n">' . esc_html($cur) . '</span> &nbsp;<button type="button" class="button vm-pick">Kies pdf</button> <button type="button" class="button-link vm-clear">Standaard gebruiken</button></td></tr>';
    }
    echo '</table><h2>Overig</h2><table class="form-table"><tr><th>Opties</th><td>';
    
    $chk('av', 'Downloadknop algemene voorwaarden tonen');
    $chk('reviews', 'Blok met reviews tonen');
    $chk('fotos', 'Teamfoto met slogan tonen');
    echo '</td></tr>';
    $txt('reviews_score', 'Reviewcijfer', 'Bijvoorbeeld 4,9'); $area('reviews_tekst', 'Tekst onder de sterren'); $txt('reviews_link', 'Link naar de reviews'); $txt('groet', 'Afsluiting'); $txt('naam', 'Naam'); $txt('functie', 'Functie of bedrijf');
    echo '</table><h2>Vervolgmails</h2><p>Zet in WordPress › Aanvragen de status van een aanvraag. Bij <b>Offerte verstuurd</b> gaat er na het ingestelde aantal werkdagen een herinnering, tenzij u de status eerder op Akkoord of Afgewezen zet. Bij <b>Opgeleverd</b> gaat er een reviewverzoek. Mails gaan alleen overdag (9–20 uur). Extra: <code>{nummer}</code> voor het aanvraagnummer.</p><table class="form-table"><tr><th>Herinnering na offerte</th><td>';
    $chk('herinnering_aan', 'Aan');
    echo '<label>Na <input type="number" min="1" max="30" name="vasch_mailcfg[herinnering_dagen]" value="' . esc_attr($c['herinnering_dagen']) . '" style="width:60px"> werkdagen</label></td></tr>';
    $txt('herinnering_onderwerp', 'Onderwerp'); $txt('herinnering_kop', 'Kop'); $area('herinnering_tekst', 'Tekst');
    echo '<tr><th>Reviewverzoek na oplevering</th><td>';
    $chk('review_aan', 'Aan');
    echo '<label>Na <input type="number" min="0" max="30" name="vasch_mailcfg[review_dagen]" value="' . esc_attr($c['review_dagen']) . '" style="width:60px"> dag(en)</label></td></tr>';
    $txt('review_url', 'Link om een Google-review te schrijven', 'De link uit uw Google Bedrijfsprofiel ("Vraag om reviews"). Zonder link gaat er geen reviewverzoek.'); $txt('review_onderwerp', 'Onderwerp'); $txt('review_kop', 'Kop'); $area('review_tekst', 'Tekst');
    echo '<tr><th>Voorbeeld</th><td><a class="button" target="_blank" href="' . esc_url(admin_url('admin-post.php?action=vasch_mail_preview&g=herinnering')) . '">Herinnering</a> <a class="button" target="_blank" href="' . esc_url(admin_url('admin-post.php?action=vasch_mail_preview&g=review')) . '">Reviewverzoek</a></td></tr>';
    echo '</table>'; submit_button('Opslaan'); echo '</form>';
    echo '<h2>Testmail</h2><form method="post" action="' . esc_url(admin_url('admin-post.php')) . '">'; wp_nonce_field('vasch_mail_test');
    echo '<input type="hidden" name="action" value="vasch_mail_test"><select name="g">';
    foreach (vasch_mail_groups() as $g => $lbl) echo '<option value="' . $g . '">' . esc_html($lbl) . '</option>';
    echo '</select> '; submit_button('Stuur testmail naar mij', 'secondary', 'submit', false); echo '</form>';
    echo '<form method="post" style="margin-top:24px">'; wp_nonce_field('vasch_mail_reset'); echo '<input type="hidden" name="vasch_mail_reset" value="1">'; submit_button('Standaardteksten terugzetten', 'link-delete', 'submit', false); echo '</form></div>';
    echo "<script>jQuery(function($){\$('.vm-pick').on('click',function(){var r=\$(this).closest('td'),f=wp.media({title:'Kies een brochure (pdf)',library:{type:'application/pdf'},button:{text:'Gebruiken'},multiple:false});f.on('select',function(){var a=f.state().get('selection').first().toJSON();r.find('.vm-doc').val(a.id);r.find('.vm-doc-n').text(a.title+' (eigen upload)')});f.open()});\$('.vm-clear').on('click',function(){var r=\$(this).closest('td');r.find('.vm-doc').val('');r.find('.vm-doc-n').text('Standaard (na opslaan)')})});</script>";
}

/* ---------- instellingenpagina ---------- */
add_action('admin_menu', function () {
    add_options_page('Van Asch website', 'Van Asch website', 'manage_options', 'vasch-site', 'vasch_settings_page');
});
function vasch_settings_page() {
    if (isset($_POST['vasch_live']) && check_admin_referer('vasch_live')) {
        update_option('vasch_live', $_POST['vasch_live'] === '1' ? '1' : '0');
        do_action('litespeed_purge_all');
        echo '<div class="updated"><p>Opgeslagen.</p></div>';
    }
    if (isset($_POST['vasch_mailset']) && check_admin_referer('vasch_mailset')) {
        update_option('vasch_mail_to', implode(', ', vasch_mail_lijst(wp_unslash($_POST['vasch_mail_to'] ?? ''))));
        echo '<div class="updated"><p>Ontvanger van aanvragen opgeslagen: ' . esc_html(vasch_mail_to()) . '</p></div>';
    }
    if (isset($_POST['vasch_smtpset']) && check_admin_referer('vasch_smtpset')) {
        $o = vasch_smtp(); $in = wp_unslash($_POST);
        $o['aan'] = !empty($in['vasch_smtp_aan']) ? '1' : '0';
        $o['host'] = sanitize_text_field($in['vasch_smtp_host'] ?? ''); $o['port'] = (string) absint($in['vasch_smtp_port'] ?? 587);
        $o['user'] = sanitize_text_field($in['vasch_smtp_user'] ?? '');
        if (trim((string) ($in['vasch_smtp_pass'] ?? '')) !== '') $o['pass'] = trim((string) $in['vasch_smtp_pass']);
        update_option('vasch_smtp', $o, false); delete_option('vasch_mail_fout');
        echo '<div class="updated"><p>Mailinstellingen opgeslagen.</p></div>';
    }
    if (isset($_POST['vasch_mtest']) && check_admin_referer('vasch_mtest')) {
        $to = sanitize_email(wp_unslash($_POST['vasch_mtest_to'] ?? ''));
        if (is_email($to)) {
            [$d, $pairs, $notes] = vasch_mail_sample('thuisbatterij'); $nr = vasch_voorbeeld_nr();
            $ok = wp_mail($to, vasch_mail_cfg()['onderwerp'] . ' (' . $nr . ')', vasch_mail_klant('Jan Jansen', 'Offerte', $d, $pairs, $notes, $nr), ['Content-Type: text/html; charset=UTF-8', 'From: "Van Asch Elektrotechniek" <' . VASCH_MAIL_FROM . '>', 'Reply-To: Van Asch Elektrotechniek <' . VASCH_MAIL_FROM . '>'], vasch_mail_bijlagen($d, 'Offerte'));
            echo $ok ? '<div class="updated"><p>Testmail verstuurd naar ' . esc_html($to) . '.</p></div>' : '<div class="error"><p>Testmail mislukt: ' . esc_html(get_option('vasch_mail_fout', '')) . '</p></div>';
        }
    }
    if (isset($_POST['vasch_ads_f']) && check_admin_referer('vasch_ads')) {
        $in = wp_unslash($_POST['vasch_ads'] ?? []); $o = [];
        foreach (['id', 'generate_lead', 'click_tel', 'click_whatsapp'] as $k) $o[$k] = sanitize_text_field((string) ($in[$k] ?? ''));
        update_option('vasch_ads', $o); do_action('litespeed_purge_all');
        $chk = vasch_ads();
        echo ($o['id'] && !$chk['id']) ? '<div class="error"><p>Het Ads-ID moet beginnen met AW- gevolgd door cijfers.</p></div>' : '<div class="updated"><p>Google Ads opgeslagen.</p></div>';
    }
    if (isset($_POST['vasch_social']) && check_admin_referer('vasch_social')) {
        foreach (['facebook', 'linkedin', 'instagram'] as $k) update_option('vasch_social_' . $k, esc_url_raw(trim(wp_unslash($_POST['vasch_social_' . $k] ?? ''))));
        do_action('litespeed_purge_all');
        echo '<div class="updated"><p>Social media opgeslagen.</p></div>';
    }
    $live = vasch_is_live();
    $prev = esc_url(add_query_arg('vasch_preview', '1', vasch_url('')));
    echo '<div class="wrap"><h1>Van Asch website</h1>';
    echo '<p>Status: <b>' . ($live ? 'LIVE voor iedereen' : 'Testmodus (alleen zichtbaar voor ingelogde beheerders)') . '</b> · versie ' . esc_html(VASCH_VER) . '</p>';
    echo '<p><a class="button" href="' . $prev . '">Bekijk testversie</a> <a class="button" href="' . esc_url(add_query_arg('vasch_preview', '0', vasch_url(''))) . '">Testweergave uit</a></p>';
    echo '<form method="post">';
    wp_nonce_field('vasch_live');
    echo '<input type="hidden" name="vasch_live" value="' . ($live ? '0' : '1') . '">';
    submit_button($live ? 'Terug naar testmodus' : 'Zet de nieuwe website live', $live ? 'secondary' : 'primary');
    echo '</form><p>Aanvragen gaan naar ' . esc_html(vasch_mail_to()) . ' en worden ook bewaard onder <a href="' . esc_url(admin_url('edit.php?post_type=vasch_aanvraag')) . '">Aanvragen</a>.</p>';
    echo '<p><a class="button" href="' . esc_url(admin_url('options-general.php?page=vasch-mail')) . '">Bevestigingsmail aan de klant aanpassen</a></p>';
    echo '<h2>Aanvragen</h2><form method="post">'; wp_nonce_field('vasch_mailset');
    echo '<input type="hidden" name="vasch_mailset" value="1"><table class="form-table"><tr><th><label for="vmt">Aanvragen sturen naar</label></th><td><input type="text" class="regular-text" id="vmt" name="vasch_mail_to" value="' . esc_attr(vasch_mail_to()) . '"><p class="description">Offerte-, contact- en terugbelaanvragen van de website komen op deze adressen binnen. Meerdere adressen scheiden met een komma. Hier gaat ook het weekrapport naartoe.</p></td></tr></table>';
    submit_button('Opslaan'); echo '</form>';
    $o = vasch_smtp(); $fout = get_option('vasch_mail_fout', '');
    echo '<h2 id="verzenden">Mail verzenden via mailservice (tegen spam)</h2><p>Zonder mailservice gaan mails via de gedeelde webserver van uw hosting. Via een mailservice als Brevo komen ze veel vaker in de inbox. Status: <b>' . ($o['aan'] === '1' && $o['pass'] ? 'via ' . esc_html($o['host']) : 'via de webserver') . '</b>' . ($fout ? '<br><span style="color:#b32d2e">Laatste fout: ' . esc_html($fout) . '</span>' : '') . '</p><form method="post">';
    wp_nonce_field('vasch_smtpset');
    echo '<input type="hidden" name="vasch_smtpset" value="1"><table class="form-table">'
        . '<tr><th>Aan</th><td><label><input type="checkbox" name="vasch_smtp_aan" value="1"' . checked($o['aan'], '1', false) . '> Mails versturen via de mailservice</label></td></tr>'
        . '<tr><th><label for="vsh">SMTP-server</label></th><td><input class="regular-text" id="vsh" name="vasch_smtp_host" value="' . esc_attr($o['host'] ?: 'smtp-relay.brevo.com') . '"></td></tr>'
        . '<tr><th><label for="vsp">Poort</label></th><td><input class="small-text" id="vsp" name="vasch_smtp_port" value="' . esc_attr($o['port']) . '"></td></tr>'
        . '<tr><th><label for="vsu">Gebruikersnaam (SMTP-login)</label></th><td><input class="regular-text" id="vsu" name="vasch_smtp_user" value="' . esc_attr($o['user']) . '" autocomplete="off"></td></tr>'
        . '<tr><th><label for="vspw">Wachtwoord (SMTP-sleutel)</label></th><td><input type="password" class="regular-text" id="vspw" name="vasch_smtp_pass" value="" autocomplete="new-password" placeholder="' . ($o['pass'] ? 'opgeslagen – leeg laten om te bewaren' : '') . '"></td></tr></table>';
    submit_button('Mailinstellingen opslaan'); echo '</form>';
    echo '<form method="post">'; wp_nonce_field('vasch_mtest');
    echo '<input type="hidden" name="vasch_mtest" value="1"><p><label>Testmail (bevestigingsmail) sturen naar <input type="email" class="regular-text" name="vasch_mtest_to" placeholder="bijv. uw Gmail- of Hotmail-adres"></label> ';
    submit_button('Verstuur testmail', 'secondary', 'submit', false); echo '</p></form>';
    echo '<h2>Social media in de footer</h2><p>Vul de volledige adressen in (bijv. https://www.facebook.com/...). Lege velden worden niet getoond.</p><form method="post">';
    wp_nonce_field('vasch_social');
    echo '<input type="hidden" name="vasch_social" value="1"><table class="form-table">';
    foreach (['facebook' => 'Facebook', 'linkedin' => 'LinkedIn', 'instagram' => 'Instagram'] as $k => $n) {
        echo '<tr><th><label for="vs-' . $k . '">' . $n . '</label></th><td><input type="url" class="regular-text" id="vs-' . $k . '" name="vasch_social_' . $k . '" value="' . esc_attr(get_option('vasch_social_' . $k, '')) . '"></td></tr>';
    }
    echo '</table>';
    submit_button('Social media opslaan');
    echo '</form>';
    $a = vasch_ads();
    echo '<h2>Google Ads: conversies meten</h2><p>Vul het ID en de conversielabels in uit Google Ads (Doelen &gt; Conversies &gt; conversieactie &gt; Tag instellen &gt; Zelf installeren). Zolang het ID leeg is, wordt er niets geladen. Conversies tellen alleen bij bezoekers die toestemming geven voor advertentiecookies.</p><form method="post">';
    wp_nonce_field('vasch_ads'); echo '<input type="hidden" name="vasch_ads_f" value="1"><table class="form-table">';
    foreach (['id' => 'Ads-ID (AW-...)', 'generate_lead' => 'Label: aanvraag via formulier', 'click_tel' => 'Label: klik op telefoonnummer', 'click_whatsapp' => 'Label: klik op WhatsApp'] as $k => $n) {
        echo '<tr><th><label for="va-' . $k . '">' . $n . '</label></th><td><input class="regular-text" id="va-' . $k . '" name="vasch_ads[' . $k . ']" value="' . esc_attr($a[$k]) . '"' . ($k === 'id' ? ' placeholder="AW-123456789"' : ' placeholder="bijv. AbCdEfGh123"') . '></td></tr>';
    }
    echo '</table>'; submit_button('Google Ads opslaan'); echo '</form></div>';
}

/* =====================================================================
   PROJECTEN: eigen pagina per project, te bewerken in WordPress
   ===================================================================== */
add_action('init', function () {
    register_post_type('vasch_project', [
        'labels' => ['name' => 'Projecten', 'singular_name' => 'Project', 'add_new' => 'Nieuw project', 'add_new_item' => 'Nieuw project toevoegen', 'edit_item' => 'Project bewerken', 'all_items' => 'Alle projecten'],
        'public' => true, 'show_in_rest' => true, 'menu_icon' => 'dashicons-portfolio', 'menu_position' => 21,
        'supports' => ['title', 'editor', 'thumbnail', 'excerpt', 'page-attributes'],
        'rewrite' => ['slug' => 'projecten', 'with_front' => false], 'has_archive' => false,
    ]);
    if (get_option('vasch_pj_flush') !== '2') { flush_rewrite_rules(false); update_option('vasch_pj_flush', '2'); }
});
function vasch_pj_cats() { return ['Groepenkast','Uitbreiding','Meterkast','Keuken','Verlichting','Renovatie','Nieuwbouw','Zakelijk','VvE','Thuisbatterij','Beveiliging','Grondkabel']; }
/* Projectvelden, zoals bij Laadpuntsnel: specificaties aanvinken, tekst laten schrijven, alles optioneel */
function vasch_pj_specs() {
    return [
        'Meterkast en groepenkast' => ['merk' => 'Merk groepenkast', 'groepen' => 'Aantal groepen', 'aardlek' => 'Beveiliging', 'fase' => 'Aansluiting (1-fase / 3-fase)', 'hoofd' => 'Hoofdaansluiting'],
        'Installatie' => ['werk' => 'Werkzaamheden', 'materiaal' => 'Materiaal en merken', 'punten' => 'Aantal punten (stopcontacten, lampen)', 'kabel' => 'Kabel en graafwerk', 'apparaten' => 'Aangesloten apparaten'],
        'Duurzaam' => ['batterij' => 'Thuisbatterij', 'capaciteit' => 'Opslagcapaciteit', 'omvormer' => 'Omvormer', 'panelen' => 'Zonnepanelen'],
        'Project' => ['pand' => 'Type woning of pand', 'bouwjaar' => 'Bouwjaar', 'probleem' => 'Opgelost probleem', 'duur' => 'Installatietijd', 'opgeleverd' => 'Opgeleverd'],
    ];
}
function vasch_pj_groups_for($cat) {
    $m = ['Groepenkast' => ['Meterkast en groepenkast', 'Project'], 'Uitbreiding' => ['Meterkast en groepenkast', 'Project'], 'Meterkast' => ['Meterkast en groepenkast', 'Project'],
          'Keuken' => ['Installatie', 'Project'], 'Verlichting' => ['Installatie', 'Project'], 'Renovatie' => ['Installatie', 'Meterkast en groepenkast', 'Project'],
          'Nieuwbouw' => ['Installatie', 'Meterkast en groepenkast', 'Project'], 'Zakelijk' => ['Installatie', 'Meterkast en groepenkast', 'Project'], 'VvE' => ['Installatie', 'Meterkast en groepenkast', 'Project'],
          'Thuisbatterij' => ['Duurzaam', 'Meterkast en groepenkast', 'Project'], 'Beveiliging' => ['Installatie', 'Project'], 'Grondkabel' => ['Installatie', 'Project']];
    return $m[$cat] ?? array_keys(vasch_pj_specs());
}
add_action('add_meta_boxes', function () {
    add_meta_box('vasch_pj', 'Projectgegevens', function ($post) {
        wp_nonce_field('vasch_pj', 'vasch_pj_n');
        $c = get_post_meta($post->ID, '_vasch_cat', true); $pl = get_post_meta($post->ID, '_vasch_plaats', true); $kl = get_post_meta($post->ID, '_vasch_klant', true); $wk = get_post_meta($post->ID, '_vasch_wijk', true);
        echo '<p><label><b>Categorie</b><br><select name="vasch_cat" id="vasch_cat" style="width:100%">';
        foreach (vasch_pj_cats() as $o) echo '<option' . selected($c, $o, false) . '>' . esc_html($o) . '</option>';
        echo '</select></label></p><p><label><b>Plaats</b><br><input name="vasch_plaats" id="vasch_plaats" value="' . esc_attr($pl) . '" style="width:100%" placeholder="Bijv. Amersfoort"></label></p>';
        echo '<p><label><b>Wijk of buurt</b> <span style="color:#666">(optioneel)</span><br><input name="vasch_wijk" value="' . esc_attr($wk) . '" style="width:100%" placeholder="Bijv. Vathorst"></label></p>';
        echo '<p><label><b>Soort klant</b><br><select name="vasch_klant" style="width:100%"><option value="">—</option>';
        foreach (['Particulier', 'Zakelijk', 'VvE', 'Aannemer'] as $o) echo '<option' . selected($kl, $o, false) . '>' . $o . '</option>';
        echo '</select></label></p><p style="color:#666">Foto: stel een <b>uitgelichte afbeelding</b> in. Meer foto\'s kiest u onder <b>Projectpagina</b>.</p>';
    }, 'vasch_project', 'side');
    add_meta_box('vasch_pj_page', 'Projectpagina (alles is optioneel)', 'vasch_pj_page_box', 'vasch_project', 'normal', 'high');
});
function vasch_pj_page_box($post) {
    $v = function ($k) use ($post) { return (string) get_post_meta($post->ID, '_vasch_' . $k, true); };
    $on = (array) get_post_meta($post->ID, '_vasch_spec_on', true);
    $groups = vasch_pj_groups_for($v('cat') ?: 'Groepenkast');
    echo '<style>.vpj h4{margin:18px 0 6px;font-size:14px}.vpj .grp h5{color:#1d6b55;margin:14px 0 4px;font-size:13px}.vpj .row{display:flex;gap:10px;align-items:center;padding:6px 0;border-bottom:1px solid #f0f0f0}.vpj .row label{min-width:260px}.vpj .row input[type=text]{flex:1;display:none}.vpj .row.on input[type=text]{display:block}.vpj textarea{width:100%}.vpj .ai{background:#edf7f3;border-left:4px solid #1d6b55;padding:12px 14px;margin:8px 0}.vpj .gal img{width:90px;height:68px;object-fit:cover;border-radius:6px;margin:4px}.vpj .grp.hid{display:none}</style><div class="vpj">';
    echo '<h4>1. Specificaties</h4><p class="description">Vink aan wat u wilt laten zien en vul het in. Niet aangevinkt of leeg? Dan staat het niet op de site. U ziet de velden die passen bij de gekozen categorie.</p>';
    foreach (vasch_pj_specs() as $g => $fields) {
        echo '<div class="grp' . (in_array($g, $groups, true) ? '' : ' hid') . '" data-g="' . esc_attr($g) . '"><h5>' . esc_html($g) . '</h5>';
        foreach ($fields as $k => $lbl) {
            $is = in_array($k, $on, true);
            echo '<div class="row' . ($is ? ' on' : '') . '"><label><input type="checkbox" name="vasch_spec_on[]" value="' . $k . '"' . checked($is, true, false) . '> ' . esc_html($lbl) . '</label><input type="text" name="vasch_spec[' . $k . ']" data-l="' . esc_attr($lbl) . '" value="' . esc_attr($v('spec_' . $k)) . '"></div>';
        }
        echo '</div>';
    }
    echo '<p><label><input type="checkbox" id="vpj-all"> Alle velden tonen</label></p>';
    echo '<h4>2. Tekst laten schrijven (optioneel)</h4><div class="ai"><p>Typ steekwoorden, kopieer de prompt en plak die in ChatGPT of Claude. Plak het antwoord hieronder en klik op Invullen. Controleer de tekst altijd even.</p>'
        . '<textarea id="vpj-kw" rows="3" placeholder="Bijv. oude kast met stoppen, 12 groepen, 3-fase voor inductie, klant thuis, binnen 1 dag klaar"></textarea>'
        . '<p><button type="button" class="button button-primary" id="vpj-copy">Kopieer prompt</button> <span id="vpj-ok" style="color:#1d6b55"></span></p>'
        . '<textarea id="vpj-ans" rows="5" placeholder="Plak hier het antwoord"></textarea><p><button type="button" class="button" id="vpj-fill">Invullen</button></p></div>';
    echo '<h4>3. Korte tekst</h4><p class="description">Eén of twee zinnen. Staat in grote letters bovenaan de pagina en op het projectenoverzicht.</p><textarea name="vasch_kort" id="vpj-kort" rows="2">' . esc_textarea($v('kort') ?: $post->post_excerpt) . '</textarea>';
    echo '<h4>4. De vraag van de klant</h4><textarea name="vasch_vraag" id="vpj-vraag" rows="3">' . esc_textarea($v('vraag')) . '</textarea>';
    echo '<h4>5. Onze aanpak</h4><textarea name="vasch_aanpak" id="vpj-aanpak" rows="4">' . esc_textarea($v('aanpak')) . '</textarea>';
    echo '<h4>6. Het resultaat</h4><textarea name="vasch_resultaat" id="vpj-resultaat" rows="3">' . esc_textarea($v('resultaat')) . '</textarea>';
    echo '<h4>7. Reactie van de klant</h4><textarea name="vasch_quote" rows="2" placeholder="Wat zei de klant?">' . esc_textarea($v('quote')) . '</textarea><p><input type="text" name="vasch_quote_naam" value="' . esc_attr($v('quote_naam')) . '" placeholder="Naam (bijv. Familie Jansen, Leusden)" style="width:100%"></p>';
    $gal = array_filter(array_map('absint', explode(',', $v('gal'))));
    echo '<h4>8. Meer foto\'s</h4><input type="hidden" name="vasch_gal" id="vpj-gal" value="' . esc_attr(implode(',', $gal)) . '"><div class="gal" id="vpj-galv">';
    foreach ($gal as $g) echo wp_get_attachment_image($g, 'thumbnail');
    echo '</div><p><button type="button" class="button" id="vpj-galb">Foto\'s kiezen</button> <button type="button" class="button-link" id="vpj-galx">Leegmaken</button></p>';
    echo '<h4>9. Voor en na (optioneel)</h4><p class="description">Kies een foto van vóór en een foto van ná het werk, het liefst vanaf dezelfde plek. Staan ze er allebei, dan komt er een schuif op de projectpagina.</p><div style="display:flex;gap:24px;flex-wrap:wrap">';
    foreach (['voor' => 'Foto vóór', 'na' => 'Foto ná'] as $k => $lbl) {
        $aid = absint($v($k));
        echo '<div class="vpj-ba"><b>' . $lbl . '</b><input type="hidden" name="vasch_' . $k . '" id="vpj-' . $k . '" value="' . ($aid ?: '') . '"><div class="gal" id="vpj-' . $k . 'v">' . ($aid ? wp_get_attachment_image($aid, 'thumbnail') : '') . '</div>'
            . '<p><button type="button" class="button vpj-bab" data-k="' . $k . '">Foto kiezen</button> <button type="button" class="button-link vpj-bax" data-k="' . $k . '">Weghalen</button></p></div>';
    }
    echo '</div>';
    echo '<p class="description">Extra tekst kunt u ook nog in het tekstvak bovenaan kwijt; die komt onder deze onderdelen.</p></div>';
    wp_enqueue_media();
    $groupsJs = []; foreach (vasch_pj_cats() as $c) $groupsJs[$c] = vasch_pj_groups_for($c);
    ?>
<script>
(function(){
  var G=<?php echo wp_json_encode($groupsJs); ?>,$=function(s){return document.querySelector(s)},all=$('#vpj-all'),cat=$('#vasch_cat');
  function show(){var gs=G[cat.value]||[];document.querySelectorAll('.vpj .grp').forEach(function(d){d.classList.toggle('hid',!all.checked&&gs.indexOf(d.dataset.g)<0)})}
  cat&&cat.addEventListener('change',show);all.addEventListener('change',show);
  document.querySelectorAll('.vpj .row input[type=checkbox]').forEach(function(c){c.addEventListener('change',function(){c.closest('.row').classList.toggle('on',c.checked)})});
  function title(){try{if(window.wp&&wp.data&&wp.data.select('core/editor'))return wp.data.select('core/editor').getEditedPostAttribute('title')||''}catch(e){}var t=document.querySelector('#title');return t?t.value.trim():''}
  $('#vpj-copy').onclick=function(){
    var sp=[];document.querySelectorAll('.vpj .row.on input[type=text]').forEach(function(i){if(i.value.trim())sp.push(i.dataset.l+': '+i.value.trim())});
    var p='Je schrijft een korte projectomschrijving voor de website van Van Asch Elektrotechniek, een gecertificeerd elektrotechnisch installatiebedrijf uit Amersfoort. Schrijf in het Nederlands, in de wij-vorm, met u voor de lezer. Korte zinnen, feitelijk, geen overdreven reclametaal, geen prijzen en geen beloftes over tijden.\n\n'
      +'Project: '+(title()||'(titel)')+'\nCategorie: '+cat.value+'\nPlaats: '+(($('#vasch_plaats')||{}).value||'')+'\n'+(sp.length?'Gegevens:\n- '+sp.join('\n- ')+'\n':'')+'Steekwoorden: '+$('#vpj-kw').value+'\n\n'
      +'Geef je antwoord precies in deze vorm, zonder extra tekst:\nKORT: (1 of 2 zinnen, noem de plaats)\nVRAAG: (2 tot 3 zinnen: wat wilde de klant en waarom)\nAANPAK: (3 tot 5 zinnen: wat hebben wij gedaan)\nRESULTAAT: (2 zinnen: wat heeft de klant nu)';
    (navigator.clipboard?navigator.clipboard.writeText(p):Promise.reject()).then(function(){$('#vpj-ok').textContent='Gekopieerd ✓ Plak in ChatGPT of Claude.'},function(){$('#vpj-ans').value=p;$('#vpj-ok').textContent='Kopiëren lukte niet: de prompt staat in het antwoordvak, kopieer hem daar.'});
  };
  $('#vpj-fill').onclick=function(){
    var t=$('#vpj-ans').value,map={KORT:'#vpj-kort',VRAAG:'#vpj-vraag',AANPAK:'#vpj-aanpak',RESULTAAT:'#vpj-resultaat'},n=0;
    Object.keys(map).forEach(function(k){var m=t.match(new RegExp('\\*{0,2}'+k+'\\*{0,2}:\\*{0,2}\\s*([\\s\\S]*?)(?=\\n\\s*\\*{0,2}(KORT|VRAAG|AANPAK|RESULTAAT)\\*{0,2}:|$)','i'));var val=m?m[1].replace(/^[\s*]+|[\s*]+$/g,''):'';if(val){$(map[k]).value=val;n++}});
    $('#vpj-ok').textContent=n?n+' onderdelen ingevuld ✓ Controleer de tekst en sla op.':'Niets gevonden. Staat KORT:, VRAAG:, AANPAK: en RESULTAAT: in het antwoord?';
  };
  var fr;$('#vpj-galb').onclick=function(){if(!window.wp||!wp.media)return;fr=fr||wp.media({title:'Kies foto\'s',button:{text:'Gebruiken'},library:{type:'image'},multiple:'add'});
    fr.off('select').on('select',function(){var ids=[],h='';fr.state().get('selection').each(function(a){a=a.toJSON();ids.push(a.id);h+='<img src="'+((a.sizes&&a.sizes.thumbnail)||a).url+'">'});$('#vpj-gal').value=ids.join(',');$('#vpj-galv').innerHTML=h});fr.open()};
  $('#vpj-galx').onclick=function(){$('#vpj-gal').value='';$('#vpj-galv').innerHTML=''};
  var bf={};document.querySelectorAll('.vpj-bab').forEach(function(b){b.onclick=function(){if(!window.wp||!wp.media)return;var k=b.dataset.k;
    bf[k]=bf[k]||wp.media({title:k==='voor'?'Kies de foto van vóór':'Kies de foto van ná',button:{text:'Gebruiken'},library:{type:'image'},multiple:false});
    bf[k].off('select').on('select',function(){var a=bf[k].state().get('selection').first().toJSON();$('#vpj-'+k).value=a.id;$('#vpj-'+k+'v').innerHTML='<img src="'+((a.sizes&&a.sizes.thumbnail)||a).url+'">'});bf[k].open()}});
  document.querySelectorAll('.vpj-bax').forEach(function(b){b.onclick=function(){var k=b.dataset.k;$('#vpj-'+k).value='';$('#vpj-'+k+'v').innerHTML=''}});
})();
</script>
<?php
}
add_action('save_post_vasch_project', function ($id) {
    if (!isset($_POST['vasch_pj_n']) || !wp_verify_nonce($_POST['vasch_pj_n'], 'vasch_pj') || !current_user_can('edit_post', $id)) return;
    update_post_meta($id, '_vasch_cat', sanitize_text_field($_POST['vasch_cat'] ?? ''));
    update_post_meta($id, '_vasch_plaats', sanitize_text_field($_POST['vasch_plaats'] ?? ''));
    update_post_meta($id, '_vasch_klant', sanitize_text_field($_POST['vasch_klant'] ?? ''));
    update_post_meta($id, '_vasch_wijk', sanitize_text_field(wp_unslash($_POST['vasch_wijk'] ?? '')));
    if (!isset($_POST['vasch_kort'])) return; // oude editor zonder projectpagina-box
    $on = array_values(array_intersect((array) ($_POST['vasch_spec_on'] ?? []), array_merge(...array_map('array_keys', array_values(vasch_pj_specs())))));
    update_post_meta($id, '_vasch_spec_on', $on);
    foreach ((array) ($_POST['vasch_spec'] ?? []) as $k => $val) update_post_meta($id, '_vasch_spec_' . sanitize_key($k), sanitize_text_field(wp_unslash($val)));
    foreach (['kort', 'vraag', 'aanpak', 'resultaat', 'quote'] as $k) update_post_meta($id, '_vasch_' . $k, sanitize_textarea_field(wp_unslash($_POST['vasch_' . $k] ?? '')));
    update_post_meta($id, '_vasch_quote_naam', sanitize_text_field(wp_unslash($_POST['vasch_quote_naam'] ?? '')));
    foreach (['voor', 'na'] as $k) update_post_meta($id, '_vasch_' . $k, absint($_POST['vasch_' . $k] ?? 0) ?: '');
    update_post_meta($id, '_vasch_gal', implode(',', array_filter(array_map('absint', explode(',', (string) ($_POST['vasch_gal'] ?? ''))))));
    $kort = trim(sanitize_textarea_field(wp_unslash($_POST['vasch_kort'] ?? '')));
    if ($kort !== '' && $kort !== get_post_field('post_excerpt', $id)) {
        remove_all_actions('save_post_vasch_project');
        wp_update_post(['ID' => $id, 'post_excerpt' => $kort]);
    }
    do_action('litespeed_purge_all');
});
/* projecten in de klassieke editor, net als bij Laadpuntsnel */
add_filter('use_block_editor_for_post_type', function ($u, $pt) { return $pt === 'vasch_project' ? false : $u; }, 10, 2);
/* kolommen in WordPress > Projecten */
add_filter('manage_vasch_project_posts_columns', function ($c) { $n = []; foreach ($c as $k => $v) { $n[$k] = $v; if ($k === 'title') { $n['vpj_plaats'] = 'Plaats'; $n['vpj_cat'] = 'Categorie'; } } return $n; });
add_action('manage_vasch_project_posts_custom_column', function ($col, $id) {
    if ($col === 'vpj_plaats') echo esc_html(get_post_meta($id, '_vasch_plaats', true) ?: '—');
    if ($col === 'vpj_cat') echo esc_html(get_post_meta($id, '_vasch_cat', true) ?: '—');
}, 10, 2);
/* eenmalig de bestaande projecten importeren */
add_action('admin_init', function () {
    if (get_option('vasch_pj_imported') === '1' || !current_user_can('manage_options')) return;
    $f = VASCH_DIR . '/content/projects.json'; if (!file_exists($f)) return;
    update_option('vasch_pj_imported', '1');
    if (get_posts(['post_type' => 'vasch_project', 'post_status' => 'any', 'numberposts' => 1])) return;
    foreach (json_decode(file_get_contents($f), true) as $p) {
        $id = wp_insert_post(['post_type' => 'vasch_project', 'post_status' => 'publish', 'post_title' => $p['title'], 'post_name' => $p['slug'],
            'post_excerpt' => $p['desc'], 'post_content' => '<!-- wp:paragraph --><p>' . esc_html($p['desc']) . '</p><!-- /wp:paragraph -->', 'menu_order' => (int) $p['order']]);
        if ($id && !is_wp_error($id)) { update_post_meta($id, '_vasch_cat', $p['cat']); update_post_meta($id, '_vasch_img', $p['img']); update_post_meta($id, '_vasch_pos', $p['pos']); }
    }
});
function vasch_pj_img($id, $size = 'large') {
    if (has_post_thumbnail($id)) return [get_the_post_thumbnail_url($id, $size), '50% 50%'];
    $i = get_post_meta($id, '_vasch_img', true);
    return [$i ? vasch_assets() . '/' . $i : vasch_assets() . '/img/vasch-logo-delen.jpg', get_post_meta($id, '_vasch_pos', true) ?: '50% 50%'];
}
function vasch_pj_posts($args = []) {
    return get_posts(array_merge(['post_type' => 'vasch_project', 'post_status' => 'publish', 'numberposts' => -1, 'orderby' => ['menu_order' => 'ASC', 'date' => 'DESC']], $args));
}
/* voor- en na-foto (attachment-id's), alleen als ze er allebei zijn */
function vasch_pj_ba($id) {
    $v = absint(get_post_meta($id, '_vasch_voor', true)); $n = absint(get_post_meta($id, '_vasch_na', true));
    return ($v && $n && wp_attachment_is_image($v) && wp_attachment_is_image($n)) ? [$v, $n] : null;
}
function vasch_pj_card($p, $h = 'h2', $more = true) {
    $c = get_post_meta($p->ID, '_vasch_cat', true); [$img, $pos] = vasch_pj_img($p->ID, 'medium_large');
    $ex = get_the_excerpt($p); $t = get_the_title($p);
    $ba = vasch_pj_ba($p->ID) ? '<span class="pj-tag pj-ba">Voor &amp; na</span>' : '';
    return '<article class="pj pj2" data-c="' . esc_attr($c) . '"><a href="' . esc_url(get_permalink($p)) . '" class="pj-lk"><img src="' . esc_url($img) . '"' . vasch_wh($img) . ' alt="' . esc_attr($t) . '" loading="lazy" style="object-position:' . esc_attr($pos) . '"><div><span class="pj-tag">' . esc_html($c) . '</span>' . $ba . '<' . $h . '>' . esc_html($t) . '</' . $h . '>'
        . ($more ? '<p>' . esc_html($ex) . '</p><span class="pj-more">Bekijk project →</span>' : '') . '</div></a></article>';
}
/* overzicht /projecten/ vullen met de projecten uit WordPress */
add_filter('vasch_main', function ($main, $slug) {
    if ($slug !== 'projecten') return $main;
    $ps = vasch_pj_posts(); if (!$ps) return $main;
    $cats = []; foreach ($ps as $p) { $c = get_post_meta($p->ID, '_vasch_cat', true); if ($c) $cats[$c] = 1; }
    ksort($cats);
    $fil = '<button class="pj-f on" data-f="">Alle</button>'; foreach (array_keys($cats) as $c) $fil .= '<button class="pj-f" data-f="' . esc_attr($c) . '">' . esc_html($c) . '</button>';
    $cards = ''; foreach ($ps as $p) $cards .= vasch_pj_card($p);
    $main = preg_replace('~<!--PJF-->.*?<!--/PJF-->~s', $fil, $main);
    return preg_replace('~<!--PJ-->.*?<!--/PJ-->~s', $cards, $main);
}, 10, 2);
/* Amersfoort-landingspagina's: eigen projecten uit Amersfoort tonen, zodra die in WordPress staan */
add_filter('vasch_main', function ($main, $slug) {
    $map = ['groepenkast-vervangen-amersfoort' => ['Groepenkast', 'Meterkast', 'Uitbreiding'], 'elektra-aanleggen-amersfoort' => ['Renovatie', 'Nieuwbouw', 'Grondkabel', 'Verlichting'],
        'krachtstroom-amersfoort' => ['Uitbreiding', 'Groepenkast', 'Zakelijk'], 'inductiekookplaat-aansluiten-amersfoort' => ['Keuken'], 'keuken-voorbereiden-amersfoort' => ['Keuken'],
        'warmtepomp-aansluiten-amersfoort' => ['Uitbreiding', 'Groepenkast'], 'spoed-elektricien-amersfoort' => [], 'elektricien-bedrijven-amersfoort' => ['Zakelijk', 'VvE'],
        'nen-3140-inspectie-amersfoort' => ['Zakelijk', 'VvE'], 'thuisbatterij-amersfoort' => ['Thuisbatterij']];
    if (!isset($map[$slug]) || strpos($main, '<section class="rv-mini">') === false) return $main;
    $ams = function ($p) { $pl = mb_strtolower((string) get_post_meta($p->ID, '_vasch_plaats', true)); foreach (['amersfoort', 'hoogland', 'vathorst'] as $w) if (strpos($pl, $w) !== false) return true; return false; };
    $ps = array_values(array_filter(vasch_pj_posts(), $ams));
    if ($map[$slug]) $ps = array_values(array_filter($ps, function ($p) use ($map, $slug) { return in_array(get_post_meta($p->ID, '_vasch_cat', true), $map[$slug], true); }));
    if (!$ps) return $main;
    usort($ps, function ($a, $b) { return (vasch_pj_ba($b->ID) ? 1 : 0) - (vasch_pj_ba($a->ID) ? 1 : 0); });
    $cards = ''; foreach (array_slice($ps, 0, 3) as $p) $cards .= vasch_pj_card($p, 'h3', false);
    $sec = '<section class="x-sec x-sec--stone pj-ams"><div class="c"><div class="x-head"><h2>Projecten in Amersfoort</h2><a class="x-headlink" href="' . esc_url(vasch_url('projecten')) . '">Alle projecten →</a></div><div class="pj-g pjd-rel">' . $cards . '</div></div></section>';
    return preg_replace('~<section class="rv-mini">~', $sec . '<section class="rv-mini">', $main, 1);
}, 20, 2);
function vasch_render_project($post) {
    $t = get_the_title($post); $c = get_post_meta($post->ID, '_vasch_cat', true); $pl = get_post_meta($post->ID, '_vasch_plaats', true);
    [$img, $pos] = vasch_pj_img($post->ID, 'large');
    $D = ['Groepenkast' => ['Groepenkast vervangen', 'groepenkast-vervangen'], 'Uitbreiding' => ['Groepenkast uitbreiden', 'groepenkast-uitbreiden'], 'Meterkast' => ['Groepenkast vervangen', 'groepenkast-vervangen'],
          'Keuken' => ['Keuken voorbereiden', 'keuken-voorbereiden'], 'Verlichting' => ['Verlichting', 'verlichting'], 'Renovatie' => ['Nieuwbouw en renovatie', 'nieuwbouw-renovatie'],
          'Nieuwbouw' => ['Nieuwbouw en renovatie', 'nieuwbouw-renovatie'], 'Zakelijk' => ['Elektrotechnische installaties', 'bedrijfsinstallaties'], 'VvE' => ['Technisch beheer en onderhoud', 'beheer-onderhoud'],
          'Thuisbatterij' => ['Thuisbatterij aansluiten', 'thuisbatterij'], 'Beveiliging' => ['Alarm- en camerasystemen', 'beveiliging'], 'Grondkabel' => ['Elektra aanleggen', 'elektrotechnische-installaties']];
    [$dn, $ds] = $D[$c] ?? ['Onze diensten', 'diensten'];
    $ex = get_the_excerpt($post);
    $bt = $t . ($pl ? ' in ' . $pl : '');
    $title = mb_strlen($bt . ' | Van Asch Elektrotechniek') <= 60 ? $bt . ' | Van Asch Elektrotechniek' : (mb_strlen($bt . ' | Project Van Asch') <= 60 ? $bt . ' | Project Van Asch' : $bt . ' | Van Asch');
    $desc = trim(wp_strip_all_tags($ex));
    foreach ([' Uitgevoerd door Van Asch Elektrotechniek, uw elektricien uit Amersfoort.', ' Een project van Van Asch Elektrotechniek uit Amersfoort.', ' Van Asch, elektricien uit Amersfoort.'] as $suf) {
        if (mb_strlen($desc . $suf) <= 158) { $desc .= $suf; break; }
    }
    if (mb_strlen($desc) > 158) $desc = rtrim(mb_substr($desc, 0, 155), ' ,.;:') . '…';
    $yt = trim((string) get_post_meta($post->ID, '_yoast_wpseo_title', true)); $yd = trim((string) get_post_meta($post->ID, '_yoast_wpseo_metadesc', true));
    if ($yt && strpos($yt, '%%') === false) $title = $yt;
    if ($yd && strpos($yd, '%%') === false) $desc = $yd;
    $p = ['title' => $title, 'desc' => $desc, 'bodycls' => 'page-pjd', 'scripts' => [], 'slug' => null, 'noindex' => false,
          'ld' => wp_json_encode(['@context' => 'https://schema.org', '@type' => 'BreadcrumbList', 'itemListElement' => [
              ['@type' => 'ListItem', 'position' => 1, 'name' => 'Home', 'item' => vasch_url('')], ['@type' => 'ListItem', 'position' => 2, 'name' => 'Projecten', 'item' => vasch_url('projecten')],
              ['@type' => 'ListItem', 'position' => 3, 'name' => $t, 'item' => get_permalink($post)]]], JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES)];
    vasch_prepare($p); $GLOBALS['vasch_canon'] = get_permalink($post);
    status_header(200);
    $content = apply_filters('the_content', $post->post_content);
    $g = function ($k) use ($post) { return trim((string) get_post_meta($post->ID, '_vasch_' . $k, true)); };
    $par = function ($txt) { $o = ''; foreach (preg_split("~\n\s*\n~", trim($txt)) as $b) if (trim($b) !== '') $o .= '<p>' . nl2br(esc_html(trim($b))) . '</p>'; return $o; };
    $kort = $g('kort');
    $on = get_post_meta($post->ID, '_vasch_spec_on', true); $on = is_array($on) ? $on : [];
    $labels = array_merge(...array_values(vasch_pj_specs()));
    $specs = ''; $opg = '';
    foreach ($on as $k) {
        if (!isset($labels[$k]) || ($v = $g('spec_' . $k)) === '') continue;
        if ($k === 'opgeleverd') { $opg = $v; continue; }
        $specs .= '<div><dt>' . esc_html($labels[$k]) . '</dt><dd>' . esc_html($v) . '</dd></div>';
    }
    $loc = trim($pl . ($g('wijk') !== '' ? ($pl ? ', ' : '') . $g('wijk') : ''));
    $meta = ($loc ? '<span>📍 ' . esc_html($loc) . '</span>' : '') . ($opg ? '<span>📅 Opgeleverd ' . esc_html($opg) . '</span>' : '') . ($g('klant') ? '<span>🏠 ' . esc_html($g('klant')) . '</span>' : '');
    $body = trim(wp_strip_all_tags($content)) !== '' || strpos($content, '<img') !== false ? '<div class="pjd-body">' . $content . '</div>' : '';
    $secs = '';
    foreach (['vraag' => 'De vraag', 'aanpak' => 'Onze aanpak', 'resultaat' => 'Het resultaat'] as $k => $h) if ($g($k) !== '') $secs .= '<div class="pjd-s"><h2>' . $h . '</h2>' . $par($g($k)) . '</div>';
    if ($g('quote') !== '') $secs .= '<blockquote class="pjd-q"><span class="rv-st" aria-hidden="true">★★★★★</span><p>“' . esc_html($g('quote')) . '”</p>' . ($g('quote_naam') ? '<cite>— ' . esc_html($g('quote_naam')) . '</cite>' : '') . '</blockquote>';
    $gal = '';
    foreach (array_filter(array_map('absint', explode(',', $g('gal')))) as $aid) {
        $im = wp_get_attachment_image($aid, 'large', false, ['loading' => 'lazy', 'alt' => trim((string) get_post_meta($aid, '_wp_attachment_image_alt', true)) ?: $t]);
        if ($im) $gal .= '<figure>' . $im . '</figure>';
    }
    $bax = '';
    if ($ba = vasch_pj_ba($post->ID)) {
        $alt = function ($aid, $w) use ($t) { return trim((string) get_post_meta($aid, '_wp_attachment_image_alt', true)) ?: $t . ': ' . $w; };
        $bax = '<section class="x-sec fxs pjd-ba"><div class="c"><div class="fx fx--l"><div class="fx-t"><h2>Voor en na</h2><p>Schuif om het verschil te zien tussen vóór en ná ons werk' . ($loc ? ' in ' . esc_html($loc) : '') . '.</p></div>'
            . '<div class="fx-v"><div class="fx-ba" style="--p:50%">' . wp_get_attachment_image($ba[1], 'large', false, ['loading' => 'lazy', 'alt' => $alt($ba[1], 'na')])
            . '<div class="fx-ba-o">' . wp_get_attachment_image($ba[0], 'large', false, ['loading' => 'lazy', 'alt' => $alt($ba[0], 'voor')]) . '</div>'
            . '<span class="fx-ba-l">Voor</span><span class="fx-ba-r">Na</span><span class="fx-ba-h" aria-hidden="true"></span><input type="range" min="0" max="100" value="50" aria-label="Schuif tussen voor en na"></div></div></div></div></section>'
            . '<script>(function(){var w=document.currentScript.previousElementSibling.querySelector(\'.fx-ba\'),i=w.querySelector(\'input\');i.oninput=function(){w.style.setProperty(\'--p\',i.value+\'%\')}})();</script>';
    }
    $extra = ($secs || $gal) ? '<section class="x-sec pjd-more"><div class="c">' . ($secs ? '<div class="pjd-cols">' . $secs . '</div>' : '') . ($gal ? '<div class="pf-g pf-g3 pjd-gal2">' . $gal . '</div>' : '') . '</div></section>' : '';
    $rel = vasch_pj_posts(['numberposts' => 3, 'exclude' => [$post->ID], 'meta_key' => '_vasch_cat', 'meta_value' => $c]);
    if (count($rel) < 3) $rel = array_merge($rel, vasch_pj_posts(['numberposts' => 3 - count($rel), 'exclude' => array_merge([$post->ID], wp_list_pluck($rel, 'ID'))]));
    $rc = ''; foreach ($rel as $r) $rc .= vasch_pj_card($r, 'h3', false);
    $u = function ($s) { return esc_url(vasch_url($s)); };
    $main = '<section class="pjd-top"><div class="c"><nav class="crumb" aria-label="Kruimelpad"><a href="' . $u('') . '">Home</a> / <a href="' . $u('projecten') . '">Projecten</a> / <span>' . esc_html($t) . '</span></nav>'
        . '<div class="pjd-g"><div class="pjd-t"><span class="pj-tag">' . esc_html($c) . '</span><h1>' . esc_html($t) . '</h1>'
        . ($meta ? '<p class="pjd-meta">' . $meta . '</p>' : '')
        . ($kort ? '<p class="pjd-lead">' . esc_html($kort) . '</p>' : '')
        . ($specs ? '<dl class="pjd-spec">' . $specs . '</dl>' : '')
        . $body
        . '<div class="pjd-cta"><a class="btn btn-cta" href="' . $u('offerte') . '">Offerte aanvragen</a><a class="btn btn-line" href="' . $u($ds) . '">Meer over ' . esc_html(strtolower($dn)) . '</a></div></div>'
        . '<figure class="pjd-img"><img src="' . esc_url($img) . '"' . vasch_wh($img) . ' alt="' . esc_attr($t) . '" style="object-position:' . esc_attr($pos) . '"></figure></div></div></section>'
        . $bax . $extra
        . '<section class="x-sec x-sec--stone"><div class="c"><div class="x-head"><h2>Meer projecten</h2><a class="x-headlink" href="' . $u('projecten') . '">Alle projecten →</a></div><div class="pj-g pjd-rel">' . $rc . '</div></div></section>'
        . '<section class="x-cta"><div class="c"><h2>Ook zo\'n project?</h2><div class="x-cta-b"><a class="btn btn-cta" href="' . $u('offerte') . '">Offerte aanvragen</a><a class="x-cta-tel" href="tel:+31332022455">033 202 24 55</a></div></div></section>';
    vasch_output($p, $main);
}
add_action('template_redirect', function () {
    if (!vasch_active() || !is_singular('vasch_project')) return;
    vasch_render_project(get_queried_object()); exit;
}, 0);

/* =====================================================================
   ELKE PAGINA OOK IN WORDPRESS (Pagina's), met eigen adres en
   bewerkbare SEO-titel en metabeschrijving (Yoast-velden)
   ===================================================================== */
function vasch_sync_pages($force = false) {
    $m = vasch_manifest(); $n = 0;
    foreach ($m as $slug => $p) {
        if (vasch_is_hidden($slug)) continue;
        $name = $slug === '' ? 'home' : $slug;
        $ex = get_posts(['post_type' => 'page', 'name' => $name, 'post_status' => 'any', 'numberposts' => 1]);
        $title = trim(explode('|', html_entity_decode($p['title'], ENT_QUOTES, 'UTF-8'))[0]);
        if ($slug === '') $title = 'Home';
        if ($ex) { $id = $ex[0]->ID; if (!metadata_exists('post', $id, '_vasch_slug') && !$force) continue; }
        else {
            $id = wp_insert_post(['post_type' => 'page', 'post_status' => 'publish', 'post_title' => $title, 'post_name' => $name,
                'post_content' => '']);
            if (!$id || is_wp_error($id)) continue;
            $n++;
        }
        update_post_meta($id, '_vasch_slug', $slug);
        /* Paginatekst in WordPress zetten zodat de Yoast-analyse de echte inhoud ziet (de site zelf toont de plugin-inhoud) */
        $cf = VASCH_DIR . '/content/' . ($slug === '' ? 'index' : $slug) . '.html';
        if (is_file($cf)) {
            $src = (string) get_post_meta($id, '_vasch_html', true); if ($src === '') $src = file_get_contents($cf);
            $html = vasch_yoast_copy($src);
            $hash = md5($html);
            if (get_post_meta($id, '_vasch_content_md5', true) !== $hash) {
                global $wpdb;
                $wpdb->update($wpdb->posts, ['post_content' => $html], ['ID' => $id]);
                clean_post_cache($id);
                update_post_meta($id, '_vasch_content_md5', $hash);
            }
        }
        vasch_yoast_scores($id, $slug);
        /* Yoast-velden bijwerken zolang ze nog de automatisch ingevulde tekst bevatten; eigen aanpassingen blijven staan */
        foreach (['_yoast_wpseo_title' => 'title', '_yoast_wpseo_metadesc' => 'desc', '_yoast_wpseo_focuskw' => 'focus'] as $mk => $pk) {
            if (empty($p[$pk])) continue;
            $nv = html_entity_decode($p[$pk], ENT_QUOTES, 'UTF-8');
            $cur = (string) get_post_meta($id, $mk, true);
            $auto = metadata_exists('post', $id, $mk . '_vasch') ? (string) get_post_meta($id, $mk . '_vasch', true) : null;
            if ($cur === '' || $auto === null || $cur === $auto) { update_post_meta($id, $mk, $nv); update_post_meta($id, $mk . '_vasch', $nv); }
        }
    }
    return $n;
}
add_action('admin_init', function () {
    if (!current_user_can('manage_options')) return;
    $v = md5(md5_file(VASCH_DIR . '/content/manifest.json') . VASCH_VER);
    if (get_option('vasch_pages_sync') !== $v || get_option('vasch_seo_rev') !== '6') {
        @set_time_limit(300);
        /* Geen datum in het Google-voorbeeld van pagina's: anders telt Yoast de datum mee in de lengte van de metabeschrijving */
        $yt = get_option('wpseo_titles'); if (is_array($yt) && (!array_key_exists('showdate-page', $yt) || $yt['showdate-page'])) { $yt['showdate-page'] = false; update_option('wpseo_titles', $yt); }
        vasch_sync_pages(); update_option('vasch_pages_sync', $v); update_option('vasch_seo_rev', '6');
    }
});
/* SEO-titel en beschrijving uit WordPress gebruiken als die zijn aangepast */
function vasch_seo_override(&$p, $slug) {
    $name = $slug === '' ? 'home' : $slug;
    $pg = get_posts(['post_type' => 'page', 'name' => $name, 'post_status' => 'publish', 'numberposts' => 1]);
    if (!$pg) return;
    $t = trim((string) get_post_meta($pg[0]->ID, '_yoast_wpseo_title', true));
    $d = trim((string) get_post_meta($pg[0]->ID, '_yoast_wpseo_metadesc', true));
    if ($t && strpos($t, '%%') === false) $p['title'] = $t;
    if ($d && strpos($d, '%%') === false) $p['desc'] = $d;
    if (get_post_meta($pg[0]->ID, '_yoast_wpseo_meta-robots-noindex', true) === '1') $p['noindex'] = true;
}
/* uitleg bovenaan bij het bewerken van zo'n pagina */
add_action('edit_form_after_title', function ($post) {
    if ($post->post_type !== 'page' || !metadata_exists('post', $post->ID, '_vasch_slug')) return;
    $s = get_post_meta($post->ID, '_vasch_slug', true);
    echo '<div class="notice notice-info inline" style="margin:12px 0"><p><b>Van Asch-pagina:</b> de inhoud en opmaak komen uit de Van Asch-plugin. U past hier de <b>SEO-titel</b>, <b>metabeschrijving</b> en <b>focus-keyphrase</b> aan in het Yoast-blok onderaan. De tekst in de editor is een kopie van de pagina, zodat Yoast de inhoud kan beoordelen; wijzigingen daarin komen niet op de website. Bekijk de pagina: <a href="' . esc_url(vasch_url($s)) . '" target="_blank">' . esc_html(vasch_url($s)) . '</a></p><p><a class="button button-primary" href="' . esc_url(vasch_edit_url($s)) . '">Visueel bewerken (teksten, foto\'s, blokken)</a></p></div>';
});
add_filter('use_block_editor_for_post', function ($use, $post) { return metadata_exists('post', $post->ID, '_vasch_slug') ? false : $use; }, 10, 2);
add_filter('display_post_states', function ($st, $post) { if ($post->post_type === 'page' && metadata_exists('post', $post->ID, '_vasch_slug')) $st['vasch'] = 'Van Asch-pagina'; return $st; }, 10, 2);

/* Yoast: geen datum in het Google-voorbeeld van Van Asch-pagina's en projecten, zodat de datum niet meetelt in de lengte van de metabeschrijving */
add_action('admin_enqueue_scripts', function ($hook) {
    if ($hook !== 'post.php' && $hook !== 'post-new.php') return;
    $id = isset($_GET['post']) ? (int) $_GET['post'] : 0;
    $pt = $id ? get_post_type($id) : (isset($_GET['post_type']) ? sanitize_key($_GET['post_type']) : '');
    if (!in_array($pt, ['page', 'vasch_project'], true)) return;
    $js = 'if(window.wpseoScriptData&&window.wpseoScriptData.metabox){window.wpseoScriptData.metabox.metaDescriptionDate="";}';
    foreach (['yoast-seo-post-edit-classic', 'yoast-seo-post-edit'] as $h) wp_add_inline_script($h, $js, 'before');
}, 999);


/* =====================================================================
   EIGEN BEZOEKERSTELLER ZONDER COOKIES + WEEKRAPPORT (22 dec 2026)
   Telt bezoeken, bronnen, ingangspagina's, klikken en de stappen van het
   offerteformulier. Geen cookies, geen IP-adressen, geen persoonsgegevens:
   alleen tellers per dag. Bekijken: Aanvragen › Bezoekers.
   ===================================================================== */
function vasch_tel_tabel() { global $wpdb; return $wpdb->prefix . 'vasch_tel'; }
function vasch_tel_maak() {
    if (get_option('vasch_tel_db') === '1') return;
    global $wpdb; require_once ABSPATH . 'wp-admin/includes/upgrade.php';
    $t = vasch_tel_tabel();
    dbDelta("CREATE TABLE $t (\n dag date NOT NULL,\n soort varchar(20) NOT NULL,\n sleutel varchar(190) NOT NULL,\n n int unsigned NOT NULL DEFAULT 0,\n PRIMARY KEY  (dag,soort,sleutel)\n) " . $wpdb->get_charset_collate() . ";");
    update_option('vasch_tel_db', '1', false);
}
add_action('admin_init', 'vasch_tel_maak');
function vasch_tel_plus($soort, $sleutel) {
    global $wpdb; $t = vasch_tel_tabel();
    $wpdb->query($wpdb->prepare("INSERT INTO $t (dag,soort,sleutel,n) VALUES (%s,%s,%s,1) ON DUPLICATE KEY UPDATE n=n+1", wp_date('Y-m-d'), $soort, mb_substr((string) $sleutel, 0, 190)));
}
add_action('rest_api_init', function () {
    register_rest_route('vasch/v1', '/tel', [
        'methods' => 'POST',
        'permission_callback' => '__return_true',
        'callback' => function (WP_REST_Request $r) {
            $ua = (string) ($_SERVER['HTTP_USER_AGENT'] ?? '');
            if ($ua === '' || preg_match('~bot|crawl|spider|slurp|preview|headless|lighthouse|pagespeed|monitor|python|curl|wget~i', $ua)) return ['ok' => true];
            vasch_tel_maak();
            $p = json_decode($r->get_body(), true);
            if (!is_array($p)) return ['ok' => false];
            $pad = trim(preg_replace('~[^a-z0-9/_-]~', '', strtolower((string) strtok((string) ($p['p'] ?? '/'), '?#'))), '/');
            $pad = $pad === '' ? '/' : '/' . $pad . '/';
            if (($p['t'] ?? '') === 'pv') {
                vasch_tel_plus('pagina', $pad);
                if (!empty($p['i'])) {
                    $bron = (string) ($p['s'] ?? '');
                    if (!in_array($bron, ['google', 'maps', 'bing', 'ai', 'social', 'direct', 'overig', 'advertentie'], true)) $bron = 'overig';
                    vasch_tel_plus('bezoek', 'totaal');
                    vasch_tel_plus('bron', $bron);
                    vasch_tel_plus('ingang', $pad);
                    vasch_tel_plus('apparaat', ($p['d'] ?? '') === 'm' ? 'mobiel' : 'computer');
                }
            } elseif (($p['t'] ?? '') === 'ev') {
                $e = preg_replace('~[^a-z0-9_]~', '', strtolower((string) ($p['e'] ?? '')));
                if ($e !== '' && strlen($e) <= 40) vasch_tel_plus('actie', $e);
            }
            return ['ok' => true];
        },
    ]);
});
function vasch_tel_som($soort, $van, $tot) {
    global $wpdb; $t = vasch_tel_tabel();
    if (get_option('vasch_tel_db') !== '1') return [];
    $rows = $wpdb->get_results($wpdb->prepare("SELECT sleutel, SUM(n) AS n FROM $t WHERE soort=%s AND dag BETWEEN %s AND %s GROUP BY sleutel ORDER BY n DESC", $soort, $van, $tot), ARRAY_A);
    $o = []; foreach ((array) $rows as $x) $o[$x['sleutel']] = (int) $x['n']; return $o;
}
function vasch_tel_aanvragen($van, $tot) {
    $q = get_posts(['post_type' => 'vasch_aanvraag', 'post_status' => 'any', 'numberposts' => 200, 'date_query' => [['after' => $van . ' 00:00:00', 'before' => $tot . ' 23:59:59', 'inclusive' => true]], 'fields' => 'ids']);
    $o = []; foreach ($q as $id) { $t = get_the_title($id); if (preg_match('~test|mag weg~i', $t)) continue; $o[] = $t; } return $o;
}
function vasch_tel_rapport($dagen = 7, $mail = false) {
    $tz = wp_timezone(); $nu = new DateTime('now', $tz);
    $tot = (clone $nu)->modify('-1 day')->format('Y-m-d'); $van = (clone $nu)->modify('-' . $dagen . ' days')->format('Y-m-d');
    $tot0 = (clone $nu)->modify('-' . ($dagen + 1) . ' days')->format('Y-m-d'); $van0 = (clone $nu)->modify('-' . (2 * $dagen) . ' days')->format('Y-m-d');
    $b = vasch_tel_som('bezoek', $van, $tot)['totaal'] ?? 0; $b0 = vasch_tel_som('bezoek', $van0, $tot0)['totaal'] ?? 0;
    $bron = vasch_tel_som('bron', $van, $tot); $app = vasch_tel_som('apparaat', $van, $tot);
    $ing = array_slice(vasch_tel_som('ingang', $van, $tot), 0, 10, true); $act = vasch_tel_som('actie', $van, $tot);
    $aanv = vasch_tel_aanvragen($van, $tot);
    $namen = ['google' => 'Google zoeken', 'maps' => 'Google Maps (bedrijfsprofiel)', 'bing' => 'Bing, Ecosia en andere', 'ai' => 'AI (ChatGPT e.d.)', 'social' => 'Social media en WhatsApp', 'direct' => 'Direct (adres getypt of bladwijzer)', 'overig' => 'Andere websites', 'advertentie' => 'Advertentie'];
    $F = 'font-family:Arial,Helvetica,sans-serif;font-size:14px;color:#16241f;';
    $th = 'style="text-align:left;padding:6px 10px;border-bottom:1px solid #dfe6e2;' . $F . 'color:#5a6a64;font-weight:normal"';
    $td = 'style="padding:6px 10px;border-bottom:1px solid #eef2f0;' . $F . '"';
    $tab = function ($kop, $rij) use ($th, $td) { if (!$rij) return ''; $h = '<table cellpadding="0" cellspacing="0" style="border-collapse:collapse;width:100%;max-width:560px;margin:6px 0 18px"><tr><th ' . $th . '>' . $kop . '</th><th ' . $th . '>Aantal</th></tr>'; foreach ($rij as $k => $v) $h .= '<tr><td ' . $td . '>' . esc_html($k) . '</td><td ' . $td . '><b>' . (int) $v . '</b></td></tr>'; return $h . '</table>'; };
    $br = []; foreach ($bron as $k => $v) $br[$namen[$k] ?? $k] = $v;
    $stap = []; for ($i = 1; $i <= 4; $i++) $stap['Offerteformulier stap ' . $i] = $act['offerte_stap_' . $i] ?? 0;
    $stap['Offerte verstuurd'] = $act['aanvraag_offerte'] ?? 0;
    $kl = ['Klik op telefoonnummer' => $act['klik_tel'] ?? 0, 'Klik op WhatsApp' => $act['klik_whatsapp'] ?? 0, 'Klik naar offerte' => $act['klik_offerte'] ?? 0, 'Terugbelverzoek verstuurd' => $act['aanvraag_terugbelverzoek'] ?? 0];
    $vg = $b0 ? round(($b - $b0) / max(1, $b0) * 100) : null;
    $h = '<div style="' . $F . 'line-height:1.5">';
    $h .= '<p style="margin:0 0 4px;font-size:13px;color:#5a6a64">' . esc_html(wp_date('j F', strtotime($van)) . ' t/m ' . wp_date('j F Y', strtotime($tot))) . ' · eigen teller zonder cookies, telt alle bezoekers</p>';
    $h .= '<p style="margin:0 0 16px;font-size:22px"><b>' . (int) $b . '</b> bezoeken' . ($vg !== null ? ' <span style="font-size:14px;color:' . ($vg >= 0 ? '#1d6b55' : '#b3261e') . '">(' . ($vg >= 0 ? '+' : '') . $vg . '% t.o.v. de ' . $dagen . ' dagen ervoor)</span>' : '') . ' · <b>' . count($aanv) . '</b> aanvragen</p>';
    if ($aanv) { $h .= '<p style="margin:0 0 4px"><b>Aanvragen</b></p><ul style="margin:0 0 18px;padding-left:18px">'; foreach ($aanv as $t) $h .= '<li>' . esc_html($t) . '</li>'; $h .= '</ul>'; }
    $h .= $tab('Waar komen bezoekers vandaan', $br) . $tab('Eerste pagina van het bezoek', $ing) . $tab('Offerteformulier: hoe ver komen mensen', $stap) . $tab('Klikken en terugbellen', $kl) . $tab('Apparaat', $app);
    if (!$b) $h .= '<p style="color:#5a6a64">Nog geen gegevens: de teller loopt sinds 22 december 2026.</p>';
    return $h . '</div>';
}
add_action('admin_menu', function () {
    add_submenu_page('edit.php?post_type=vasch_aanvraag', 'Bezoekers', 'Bezoekers', 'edit_posts', 'vasch-bezoekers', function () {
        $d = isset($_GET['dagen']) ? max(1, min(90, (int) $_GET['dagen'])) : 7;
        echo '<div class="wrap"><h1>Bezoekers</h1><p>';
        foreach ([7 => 'Laatste 7 dagen', 28 => 'Laatste 28 dagen', 90 => 'Laatste 90 dagen'] as $k => $l) echo '<a class="button' . ($k === $d ? ' button-primary' : '') . '" href="' . esc_url(add_query_arg('dagen', $k)) . '">' . esc_html($l) . '</a> ';
        echo '</p>' . vasch_tel_rapport($d) . '<p style="color:#666">Beheerders die ingelogd zijn worden niet meegeteld. Elke maandagochtend gaat dit overzicht ook per mail naar ' . esc_html(vasch_mail_to()) . '.</p></div>';
    });
});
add_action('init', function () {
    if (wp_next_scheduled('vasch_weekrapport')) return;
    $m = new DateTime('next monday 08:00', wp_timezone());
    wp_schedule_event($m->getTimestamp(), 'weekly', 'vasch_weekrapport');
});
add_action('vasch_weekrapport', function () {
    $html = '<div style="max-width:620px;margin:0 auto;padding:20px"><p style="font-family:Arial,Helvetica,sans-serif;font-size:18px;font-weight:bold;color:#0e2a21;margin:0 0 12px">Weekrapport vasch.nl</p>' . vasch_tel_rapport(7, true)
        . '<p style="font-family:Arial,Helvetica,sans-serif;font-size:12px;color:#7a8783;margin-top:20px">Meer zien: <a href="' . esc_url(admin_url('edit.php?post_type=vasch_aanvraag&page=vasch-bezoekers&dagen=28')) . '">Aanvragen › Bezoekers</a></p></div>';
    wp_mail(vasch_mail_to(), 'Weekrapport vasch.nl: bezoekers en aanvragen', $html, ['Content-Type: text/html; charset=UTF-8', 'From: "Van Asch website" <' . VASCH_MAIL_FROM . '>']);
});


/* =========================================================================
   GOOGLE-REVIEWS AUTOMATISCH BIJWERKEN (Rolf 23 dec 2026)
   Eén keer per dag via de Places API (New): cijfer, aantal en max. 5 reviews.
   Sleutel en plaats-ID onder Aanvragen > Google-reviews. Rolf maakt de sleutel zelf aan.
   ========================================================================= */
function vasch_rv() {
    $o = get_option('vasch_rv', []);
    return (is_array($o) ? $o : []) + ['s' => 5.0, 'n' => 12, 'r' => [], 't' => 0];
}
function vasch_rv_fmt($x) { return number_format((float) $x, 1, ',', ''); }
function vasch_rv_initialen($naam) {
    $d = preg_split('/\s+/u', trim($naam)); $i = mb_substr($d[0] ?? '', 0, 1);
    if (count($d) > 1) $i .= mb_substr(end($d), 0, 1);
    return mb_strtoupper($i ?: 'G');
}
function vasch_rv_kaarten($rv) {
    $o = '';
    foreach (array_slice($rv['r'], 0, 5) as $x) {
        $t = $x['tekst']; if (mb_strlen($t) > 280) $t = rtrim(mb_substr($t, 0, 270)) . '…';
        $st = max(1, min(5, (int) $x['st']));
        $naam = esc_html($x['naam']);
        if (!empty($x['uri'])) $naam = '<a href="' . esc_url($x['uri']) . '" target="_blank" rel="noopener nofollow">' . $naam . '</a>';
        $o .= '<figure class="rv2-c"><span class="rv2-st" role="img" aria-label="' . $st . ' van 5 sterren">' . str_repeat('★', $st) . '</span>'
            . '<blockquote><p>' . esc_html($t) . '</p></blockquote><figcaption><span class="rv2-av" aria-hidden="true">' . esc_html(vasch_rv_initialen($x['naam'])) . '</span>'
            . '<span><b>' . $naam . '</b>' . ($x['tijd'] !== '' ? '<small>' . esc_html($x['tijd']) . '</small>' : '') . '</span></figcaption></figure>';
    }
    return $o;
}
function vasch_rv_fill($s) {
    if (strpos($s, '{{RV_') === false && strpos($s, '<!--RVK-->') === false) return $s;
    $rv = vasch_rv();
    $s = strtr($s, ['{{RV_S}}' => vasch_rv_fmt($rv['s']), '{{RV_N}}' => (string) (int) $rv['n']]);
    if (!empty($rv['r'])) {
        $k = vasch_rv_kaarten($rv);
        if ($k !== '') $s = preg_replace_callback('/<!--RVK-->.*?<!--\/RVK-->/s', function () use ($k) { return '<!--RVK-->' . $k . '<!--/RVK-->'; }, $s);
    }
    return $s;
}
function vasch_rv_api($url, $mask, $body = null) {
    $c = get_option('vasch_places', []); $key = trim((string) ($c['key'] ?? ''));
    if ($key === '') return new WP_Error('geen', 'Nog geen API-sleutel ingevuld.');
    $args = ['timeout' => 15, 'headers' => ['X-Goog-Api-Key' => $key, 'X-Goog-FieldMask' => $mask, 'Content-Type' => 'application/json']];
    $r = $body === null ? wp_remote_get($url, $args) : wp_remote_post($url, $args + ['body' => wp_json_encode($body)]);
    if (is_wp_error($r)) return $r;
    $code = wp_remote_retrieve_response_code($r); $j = json_decode(wp_remote_retrieve_body($r), true);
    if ($code !== 200 || !is_array($j)) return new WP_Error('api', 'Google antwoordde ' . $code . (isset($j['error']['message']) ? ': ' . $j['error']['message'] : ''));
    return $j;
}
function vasch_rv_ververs() {
    $c = get_option('vasch_places', []); $c = is_array($c) ? $c : [];
    $id = trim((string) ($c['id'] ?? ''));
    if ($id === '') {
        $j = vasch_rv_api('https://places.googleapis.com/v1/places:searchText', 'places.id,places.displayName,places.formattedAddress', ['textQuery' => 'Van Asch Elektrotechniek Amersfoort', 'languageCode' => 'nl']);
        if (is_wp_error($j)) { update_option('vasch_rv_fout', $j->get_error_message(), false); return $j; }
        $id = $j['places'][0]['id'] ?? '';
        if ($id === '') { update_option('vasch_rv_fout', 'Bedrijf niet gevonden bij Google; vul het plaats-ID zelf in.', false); return false; }
        $c['id'] = $id; $c['gevonden'] = ($j['places'][0]['displayName']['text'] ?? '') . ', ' . ($j['places'][0]['formattedAddress'] ?? '');
        update_option('vasch_places', $c, false);
    }
    $j = vasch_rv_api('https://places.googleapis.com/v1/places/' . rawurlencode($id) . '?languageCode=nl', 'rating,userRatingCount,reviews');
    if (is_wp_error($j)) { update_option('vasch_rv_fout', $j->get_error_message(), false); return $j; }
    $rv = ['s' => (float) ($j['rating'] ?? 0), 'n' => (int) ($j['userRatingCount'] ?? 0), 'r' => [], 't' => time()];
    foreach (($j['reviews'] ?? []) as $x) {
        $t = trim((string) ($x['text']['text'] ?? ($x['originalText']['text'] ?? '')));
        if ($t === '') continue;
        $rv['r'][] = ['naam' => (string) ($x['authorAttribution']['displayName'] ?? 'Google-gebruiker'), 'uri' => (string) ($x['authorAttribution']['uri'] ?? ''),
            'tekst' => $t, 'st' => (int) ($x['rating'] ?? 5), 'tijd' => (string) ($x['relativePublishTimeDescription'] ?? '')];
    }
    if ($rv['n'] < 1 || $rv['s'] <= 0) { update_option('vasch_rv_fout', 'Google gaf geen reviewcijfer terug.', false); return false; }
    update_option('vasch_rv', $rv, false); delete_option('vasch_rv_fout');
    $m = get_option('vasch_mailcfg', []); $m = is_array($m) ? $m : [];
    $m['reviews_score'] = vasch_rv_fmt($rv['s']); $m['reviews_tekst'] = 'Gemiddeld uit ' . $rv['n'] . ' Google-reviews van onze klanten';
    update_option('vasch_mailcfg', $m);
    if (function_exists('wp_cache_flush')) wp_cache_flush();
    do_action('litespeed_purge_all'); do_action('wp_cache_clear_cache'); if (function_exists('rocket_clean_domain')) rocket_clean_domain();
    return true;
}
add_action('vasch_rv_dag', 'vasch_rv_ververs');
add_action('init', function () { if (!wp_next_scheduled('vasch_rv_dag')) wp_schedule_event(time() + 600, 'daily', 'vasch_rv_dag'); });
add_action('admin_menu', function () {
    add_submenu_page('edit.php?post_type=vasch_aanvraag', 'Google-reviews', 'Google-reviews', 'manage_options', 'vasch-reviews', function () {
        $c = get_option('vasch_places', []); $c = is_array($c) ? $c : []; $rv = vasch_rv(); $fout = get_option('vasch_rv_fout', '');
        echo '<div class="wrap"><h1>Google-reviews</h1>';
        if (isset($_GET['ok'])) echo $_GET['ok'] === '1' ? '<div class="updated"><p>Reviews opgehaald.</p></div>' : '<div class="error"><p>Ophalen lukte niet: ' . esc_html($fout) . '</p></div>';
        echo '<p>De website haalt één keer per dag uw Google-cijfer, het aantal reviews en de nieuwste reviews op. Daarvoor is een API-sleutel van Google nodig (Places API (New)).</p>';
        echo '<table class="widefat striped" style="max-width:760px"><tbody>';
        echo '<tr><td>Cijfer op de site</td><td><b>' . esc_html(vasch_rv_fmt($rv['s'])) . '</b> uit ' . (int) $rv['n'] . ' reviews</td></tr>';
        echo '<tr><td>Laatst bijgewerkt</td><td>' . ($rv['t'] ? esc_html(wp_date('j F Y H:i', $rv['t'])) : 'nog nooit (vaste waarde 5,0 uit 12)') . '</td></tr>';
        echo '<tr><td>Reviews met tekst</td><td>' . count($rv['r']) . '</td></tr>';
        if (!empty($c['gevonden'])) echo '<tr><td>Gevonden bedrijf</td><td>' . esc_html($c['gevonden']) . '</td></tr>';
        if ($fout) echo '<tr><td>Laatste fout</td><td style="color:#b32d2e">' . esc_html($fout) . '</td></tr>';
        echo '</tbody></table>';
        echo '<form method="post" action="' . esc_url(admin_url('admin-post.php')) . '" style="margin-top:20px;max-width:760px">';
        wp_nonce_field('vasch_rv'); echo '<input type="hidden" name="action" value="vasch_rv">';
        echo '<p><label><b>API-sleutel</b><br><input type="password" name="key" class="regular-text" autocomplete="off" placeholder="' . (!empty($c['key']) ? 'ingevuld, laat leeg om te houden' : 'AIza…') . '"></label></p>';
        echo '<p><label><b>Plaats-ID</b> (leeg laten: de site zoekt het zelf op)<br><input type="text" name="id" class="regular-text" value="' . esc_attr($c['id'] ?? '') . '"></label></p>';
        submit_button('Opslaan en nu ophalen');
        echo '</form></div>';
    });
});
add_action('admin_post_vasch_rv', function () {
    if (!current_user_can('manage_options')) wp_die('Geen toegang');
    check_admin_referer('vasch_rv');
    $c = get_option('vasch_places', []); $c = is_array($c) ? $c : [];
    $k = trim(sanitize_text_field(wp_unslash($_POST['key'] ?? ''))); if ($k !== '') $c['key'] = $k;
    $id = trim(sanitize_text_field(wp_unslash($_POST['id'] ?? ''))); if ($id !== ($c['id'] ?? '')) { $c['id'] = $id; unset($c['gevonden']); }
    update_option('vasch_places', $c, false);
    $r = vasch_rv_ververs();
    wp_safe_redirect(admin_url('edit.php?post_type=vasch_aanvraag&page=vasch-reviews&ok=' . ($r === true ? '1' : '0'))); exit;
});

/* =========================================================
   BEVEILIGING: bestandseditor in wp-admin uit (24 dec 2026)
   Voorkomt dat iemand die binnenkomt direct PHP in plugins of thema's zet.
   Installeren en bijwerken van plugins blijft gewoon werken.
   ========================================================= */
add_filter('map_meta_cap', function ($caps, $cap) {
    if (in_array($cap, ['edit_plugins', 'edit_themes', 'edit_files'], true)) return ['do_not_allow'];
    return $caps;
}, 10, 2);
