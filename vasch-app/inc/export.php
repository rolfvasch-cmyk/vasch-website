<?php
if (!defined('ABSPATH')) exit;

/* Tekst die met = + - @ begint zou Excel als formule uitvoeren */
function vapp_csv_cel($x) {
    if (is_float($x)) return number_format($x, 2, ',', '');
    $x = str_replace(["\r", "\n"], ' ', (string) $x);
    return preg_match('/^[=+\-@\t]/', $x) ? "'" . $x : $x;
}
function vapp_csv($rijen) {
    $h = fopen('php://temp', 'r+');
    fwrite($h, "\xEF\xBB\xBF");
    foreach ($rijen as $r) fputcsv($h, array_map('vapp_csv_cel', $r), ';', '"', '');
    rewind($h); $t = stream_get_contents($h); fclose($h);
    return $t;
}
function vapp_export() {
    if (!class_exists('ZipArchive')) { vapp_fout('Op deze server ontbreekt de zip-module van PHP. Vraag je hostingpartij om die aan te zetten.'); return; }
    $p = vapp_in('periode'); $kw = vapp_kwartalen(); $f = []; $naam = 'alles';
    if (isset($kw[$p])) { $f = ['van' => $kw[$p][1], 'tot' => $kw[$p][2]]; $naam = str_replace('-', '-kwartaal-', $p); }
    elseif ($p !== 'alles') { vapp_fout('Kies een periode.'); return; }
    if (function_exists('set_time_limit')) @set_time_limit(300);

    $tmp = tempnam(get_temp_dir(), 'vapp');
    $zip = new ZipArchive();
    if (!$tmp || $zip->open($tmp, ZipArchive::OVERWRITE) !== true) { vapp_fout('De zip kon niet worden gemaakt.'); return; }
    $mist = [];
    foreach (vapp_soorten() as $soort => $def) {
        $rs = vapp_regels($f + ['soort' => $soort], 0);
        if (!$rs) continue;
        $kop = ['Nummer', 'Datum', 'Door', 'Klus'];
        foreach ($def['velden'] as $v) $kop[] = $v[0];
        if ($soort === 'materiaal') $kop[] = 'Totaal excl. btw';
        if (isset($def['bestand'])) $kop[] = 'Bestanden';
        $rijen = [$kop];
        foreach (array_reverse($rs) as $r) {
            $rij = [(int) $r->id, $r->datum, vapp_naam($r->user_id), $r->klus];
            foreach ($def['velden'] as $k => $v) {
                $w = in_array($k, ['titel', 'aantal', 'bedrag', 'btw'], true) ? $r->$k : ($r->velden[$k] ?? '');
                $rij[] = $v[1] === 'getal' ? ($w === null || $w === '' ? '' : (float) $w) : ($v[1] === 'keuze' ? ($v['opties'][$w] ?? '') : $w);
            }
            if ($soort === 'materiaal') $rij[] = $r->bedrag === null ? '' : (float) $r->bedrag;
            if (isset($def['bestand'])) {
                $namen = [];
                foreach (vapp_bestanden($r->id) as $i => $b) {
                    $n = vapp_bestandsnaam($def['meer']) . '/' . $r->datum . '_' . vapp_bestandsnaam($r->titel ?: $soort) . '_' . $r->id . ($i ? '-' . ($i + 1) : '') . '.' . vapp_mimes()[$b->mime];
                    $pad = vapp_opslag() . '/' . $b->pad;
                    if (is_file($pad) && $zip->addFile($pad, $n)) $namen[] = $n; else $mist[] = "$soort $r->id: $b->naam";
                }
                $rij[] = implode(', ', $namen);
            }
            $rijen[] = $rij;
        }
        $zip->addFromString(vapp_bestandsnaam($def['meer']) . '.csv', vapp_csv($rijen));
    }
    if ($mist) $zip->addFromString('LET OP ontbrekende bestanden.txt', implode("\r\n", $mist));
    if (!$zip->numFiles) { $zip->close(); @unlink($tmp); vapp_fout('Er staat niets in deze periode.'); return; }
    if (!$zip->close()) { @unlink($tmp); vapp_fout('De zip kon niet worden gemaakt.'); return; }
    while (ob_get_level()) ob_end_clean();
    header('Content-Type: application/zip');
    header('Content-Length: ' . filesize($tmp));
    header('Content-Disposition: attachment; filename="van-asch-' . $naam . '.zip"');
    readfile($tmp);
    @unlink($tmp);
}
