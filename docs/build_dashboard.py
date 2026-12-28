"""Build the dashboard (docs/index.html) from the result tables of this repository.

Run from anywhere: python docs/build_dashboard.py
The site assets (docs/assets) are made by build_assets.py.
Also reads 1_input_data/field_data_per_quadrat.csv, which is on Zenodo and not in git.
"""
import csv
import json
import os

docs = os.path.dirname(os.path.abspath(__file__))
repo = os.path.dirname(docs)
results = os.path.join(repo, '6_results_data')
out_path = os.path.join(docs, 'index.html')


def read_table(name):
    """Rows of a csv in 6_results_data, as a list of dicts."""
    with open(os.path.join(results, name), encoding='utf-8') as file:
        rows = list(csv.DictReader(file))
    return rows


def number(value, digits=4):
    """A csv value as a rounded float, or None if empty."""
    result = round(float(value), digits) if value != '' else None
    return result


def accuracy_rows():
    """Map accuracy and seagrass area per site, for the full and LOO models (mosaic) and the 500 m2 region."""
    columns = ['n_points', 'total_area_m2', 'mapped_posidonia_area_m2',
               'adjusted_posidonia_area_m2', 'adjusted_posidonia_area_m2_lower', 'adjusted_posidonia_area_m2_upper',
               'adjusted_posidonia_proportion', 'adjusted_posidonia_proportion_lower', 'adjusted_posidonia_proportion_upper',
               'oa', 'oa_lower', 'oa_upper', 'ua_posidonia', 'ua_posidonia_lower', 'ua_posidonia_upper',
               'pa_posidonia', 'pa_posidonia_lower', 'pa_posidonia_upper']
    kept = {('full', 'mosaic'), ('loo', 'mosaic'), ('full', 'landscape500')}
    acc = []
    for row in read_table('map_accuracy_area.csv'):
        if (row['model_type'], row['domain']) in kept:
            entry = {'site_id': row['site_id'], 'model_type': row['model_type'], 'domain': row['domain']}
            entry.update({column: number(row[column]) for column in columns})
            acc.append(entry)
    return acc


def transect_rows():
    """Map cover (error-adjusted) and diver cover per transect."""
    transects = []
    for row in read_table('map_diver_auv_cover.csv'):
        transects.append({'site_id': row['site_id'], 't': row['transect'],
                          'map': number(row['adjusted_posidonia_proportion']),
                          'map_se': number(row['adjusted_posidonia_proportion_se']),
                          'div': number(row['diver_posidonia_proportion']),
                          'div_se': number(row['diver_posidonia_proportion_se'])})
    return transects


def curve_rows(step=4):
    """Saturating curve (model with site effect), every step-th point."""
    rows = [row for row in read_table('map_diver_auv_bayes_curve.csv') if row['model'] == 'site_effect']
    curve = []
    for row in rows[::step]:
        curve.append({'x': number(row['diver_posidonia_proportion']), 'in': row['within_observed_range'] == 'True',
                      'm': number(row['curve_median']), 'lo': number(row['curve_lower_95']),
                      'hi': number(row['curve_upper_95'])})
    return curve


def cumulative_rows():
    """Cumulative percent of seagrass area by patch rank, per site."""
    cum = {}
    for row in read_table('landscape_patch_cumulative.csv'):
        cum.setdefault(row['site_id'], []).append([int(row['rank']), number(row['cumulative_percent'], 2)])
    return cum


def habitat_rows():
    """PCA scores, loadings, variance and habitat-level metric values."""
    pca = [{'site_id': row['site_id'], 'limit': row['limit'], 'impact_control': row['impact_control'],
            'PC1': number(row['PC1']), 'PC2': number(row['PC2'])}
           for row in read_table('landscape_habitat_pca_scores.csv')]
    load = [{'metric': row['metric'], 'PC1': number(row['PC1']), 'PC2': number(row['PC2'])}
            for row in read_table('landscape_habitat_pca_loadings.csv')]
    var = {row['component']: number(row['explained_percent'], 1)
           for row in read_table('landscape_habitat_pca_variance.csv')}
    metrics = ['area_md', 'shape_index_md', 'euclidean_nearest_neighbor_md',
               'proportion_of_landscape', 'largest_patch_index', 'number_of_patches']
    hab = []
    for row in read_table('landscape_habitat_values.csv'):
        entry = {'site_id': row['site_id'], 'limit': row['limit'], 'impact_control': row['impact_control'], 'depth': row['depth']}
        entry.update({metric: number(row[metric]) for metric in metrics})
        hab.append(entry)
    return pca, load, var, hab


data = {'acc': accuracy_rows(), 'transects': transect_rows(), 'curve': curve_rows(), 'cum': cumulative_rows()}
data['pca'], data['load'], data['var'], data['hab'] = habitat_rows()
patches = {}
with open(os.path.join(results, 'landscape_patch_metrics.csv'), encoding='utf-8') as file:
    for row in csv.DictReader(file):
        patch = patches.setdefault(row['site_id'], {'area': [], 'shape': [], 'enn': []})
        patch['area'].append(round(float(row['area']), 5))
        patch['shape'].append(round(float(row['shape_index']), 4))
        patch['enn'].append(round(float(row['euclidean_nearest_neighbor']), 4))
data['patches'] = patches
site_codes = {'20231031_VIRGEN_AUV': 'VI_SHARP_C', '20230329_FRAILE_AUV': 'FR_SHARP_I', '20231017_TABARCA_AUV': 'TA_SHADED_C', '20231018_ALICANTE_AUV': 'AL_SHADED_I'}
quadrats = []
with open(os.path.join(repo, '1_input_data', 'field_data_per_quadrat.csv'), encoding='utf-8-sig') as file:
    for row in csv.DictReader(file):
        quadrats.append({'site_id': site_codes[row['site']], 't': row['transect'], 'q': row['quadrat'].replace('QUADRAT_', ''), 'div': round(float(row['cover']) / 100, 5)})
data['quadrats'] = quadrats
pairwise = []
with open(os.path.join(results, 'landscape_patch_pairwise.csv'), encoding='utf-8') as file:
    for row in csv.DictReader(file):
        if row['group'].startswith('Same limit type'):
            pairwise.append({'metric': row['metric'], 'reference': row['reference'], 'compared': row['compared'],
                             'r': round(float(row['r']), 2), 'lo': round(float(row['r_lower']), 2), 'hi': round(float(row['r_upper']), 2)})
data['pairwise'] = pairwise
site_ids = ['VI_SHARP_C', 'FR_SHARP_I', 'TA_SHADED_C', 'AL_SHADED_I']
sites = {}
for site_id in site_ids:
    with open(os.path.join(docs, 'assets', f'{site_id}.json'), encoding='utf-8') as file:
        sites[site_id] = json.load(file)

template = r'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Fine-scale mapping of Posidonia oceanica deep limits: results explorer</title>
<script src="https://cdn.jsdelivr.net/npm/plotly.js-dist-min@2.35.2/plotly.min.js"></script>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/leaflet@1.9.4/dist/leaflet.css">
<script src="https://cdn.jsdelivr.net/npm/leaflet@1.9.4/dist/leaflet.js"></script>
<script src="https://cdn.jsdelivr.net/npm/pmtiles@4.5.0/dist/pmtiles.js"></script>
<style>
  :root { --surface:#ffffff; --surface-2:#f6f7f8; --text:#191919; --text-2:#666666; --rule:#e3e5e8;
          --control:#00b894; --impacted:#f47230; --neutral:#9aa0a6; }
  * { box-sizing:border-box; }
  body { margin:0; font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif; color:var(--text); background:var(--surface); }
  header { padding:32px 24px 8px; max-width:1180px; margin:0 auto; }
  h1 { font-size:24px; margin:0 0 6px; font-weight:650; }
  h1 em { font-weight:650; }
  .sub { color:var(--text-2); font-size:14px; margin:0; }
  main { max-width:1180px; margin:0 auto; padding:0 24px 48px; }
  .tiles { display:grid; grid-template-columns:repeat(4,1fr); gap:12px; margin:20px 0 8px; }
  .tile { background:var(--surface-2); border-radius:10px; padding:14px 16px; }
  .tile .v { font-size:26px; font-weight:650; }
  .tile .l { font-size:13px; color:var(--text-2); margin-top:2px; }
  section { margin-top:34px; }
  h2 { font-size:18px; margin:0 0 4px; font-weight:600; }
  .lead { color:var(--text-2); font-size:14px; margin:0 0 12px; max-width:820px; }
  .grid2 { display:grid; grid-template-columns:1fr 1fr; gap:20px; }
  .card { border:1px solid var(--rule); border-radius:10px; padding:10px 12px; }
  .chart { width:100%; height:360px; }
  .controls { display:flex; gap:6px; margin:0 0 10px; flex-wrap:wrap; }
  .controls button { border:1px solid var(--rule); background:var(--surface); color:var(--text); border-radius:999px;
                     padding:5px 12px; font-size:13px; cursor:pointer; }
  .controls button[aria-pressed="true"] { background:var(--text); color:var(--surface); border-color:var(--text); }
  .legend { display:flex; gap:16px; font-size:13px; color:var(--text-2); margin:4px 0 0; flex-wrap:wrap; }
  .sw { display:inline-block; width:10px; height:10px; border-radius:50%; margin-right:6px; vertical-align:-1px; }
  .sq { border-radius:2px; }
  table { border-collapse:collapse; font-size:13px; width:100%; }
  th, td { text-align:right; padding:5px 8px; border-bottom:1px solid var(--rule); }
  th:first-child, td:first-child { text-align:left; }
  th { color:var(--text-2); font-weight:600; }
  details { margin-top:10px; font-size:13px; }
  img.fig { width:100%; border-radius:8px; }
  #map { width:100%; height:560px; border-radius:10px; border:1px solid var(--rule); }
  .site-label { background:rgba(255,255,255,0.92); border:none; box-shadow:0 1px 3px rgba(0,0,0,0.25); font-size:12px; font-weight:600; padding:2px 6px; }
  .maplegend { background:rgba(255,255,255,0.94); padding:8px 10px; border-radius:8px; font-size:12px; line-height:1.6; box-shadow:0 1px 4px rgba(0,0,0,0.2); }
  .maplegend i { display:inline-block; width:12px; height:12px; margin-right:6px; vertical-align:-2px; border-radius:2px; }
  .grid4 { display:grid; grid-template-columns:repeat(4,1fr); gap:12px; margin-top:16px; }
  .minimap { width:100%; height:300px; border-radius:8px; }
  .card h3 { font-size:13px; font-weight:600; margin:2px 2px 8px; }
  @media (max-width:980px) { .grid4 { grid-template-columns:1fr 1fr; } }
  footer { color:var(--text-2); font-size:12px; margin-top:40px; border-top:1px solid var(--rule); padding-top:14px; }
  a { color:inherit; }
  @media (max-width:820px) { .grid2 { grid-template-columns:1fr; } .tiles { grid-template-columns:1fr 1fr; } }
</style>
</head>
<body>
<header>
  <h1>Fine-scale mapping of <em>Posidonia oceanica</em> deep limits</h1>
  <p class="sub">AUV photogrammetry + SDL-CNN classification at four deep-limit sites in the southeast of Spain</p>
</header>
<main>
  <div class="tiles" id="tiles"></div>

  <section>
    <h2>Study sites</h2>
  <div class="legend" style="margin:2px 0 10px">
    <span><span class="sw" style="background:var(--control)"></span>Control site</span>
    <span><span class="sw" style="background:var(--impacted)"></span>Impacted site</span>
    <span>&#9679; shaded limit &nbsp; &#9670; sharp limit</span>
  </div>
    <div class="controls" id="siteControls"></div>
    <div id="map"></div>
  </section>

  <section>
    <h2>Map accuracy</h2>
    <p class="lead">Design-based overall, user's and producer's accuracy for <em>P. oceanica</em> (95% intervals), from 400 reference points per site.</p>
    <div class="controls" id="accControls"></div>
    <div class="card"><div id="accChart" class="chart"></div></div>
  </section>

  <section>
    <h2>Seagrass area</h2>
    <p class="lead">Pixel-count area versus error-adjusted area (95% interval). Where the map misses seagrass (low producer's accuracy), the pixel count underestimates the area.</p>
    <div class="card"><div id="areaChart" class="chart"></div></div>
    <details><summary>Table</summary><div id="areaTable"></div></details>
  </section>

  <section>
    <h2>Map cover against diver cover</h2>
    <p class="lead">Large symbols: the 12 transects (diver mean &plusmn; SE against map cover of the 50 m² transect region &plusmn; SE). Faint symbols: the 120 quadrats, each at the map cover of its transect. The line is the Bayesian Michaelis&ndash;Menten curve with a site effect (median and 95% interval), dashed beyond the densest transect.</p>
    <div class="card"><div id="coverChart" class="chart" style="height:400px"></div></div>
  </section>

  <section>
    <h2>Patch level spatial configuration</h2>
    <p class="lead">Left: cumulative share of seagrass area against patches ranked by size, in the 500 m² limit region; sharp limits are dominated by one large patch, shaded limits spread their area over many. Right: distribution of the patch metrics at each site (log scale). Below: the 500 m² limit regions, with the orthomosaic, the habitat map and each patch in its own colour (layers at the top right of each map; click a map to zoom with the scroll wheel).</p>
    <div class="grid2">
      <div class="card"><div id="cumChart" class="chart"></div></div>
      <div class="card"><div class="controls" id="patchControls"></div><div id="rainChart" class="chart" style="height:360px"></div></div>
    </div>
    <div class="grid4" id="limitMaps"></div>
  </section>

  <section>
    <h2>Habitat level spatial configuration</h2>
    <p class="lead">PCA of six habitat-level metrics. PC1 separates sharp from shaded limits; PC2 separates control from impacted sites within each limit type.</p>
    <div class="grid2">
      <div class="card"><div id="pcaChart" class="chart" style="height:400px"></div></div>
      <div class="card"><div class="controls" id="metricControls"></div><div id="metricChart" class="chart" style="height:340px"></div></div>
    </div>
  </section>

  <footer>
    Data and code: Zenodo, DOI <a href="https://doi.org/10.5281/zenodo.25699919">10.5281/zenodo.25699919</a> &middot;
    Code: <a href="https://github.com/coastal-AI/deep_limit_seascape_code">github.com/coastal-AI/deep_limit_seascape_code</a> &middot;
    Dashboard: made with &#129293; by <a href="https://fer-at-sea.github.io">fer_at_sea</a> using Claude Opus 5.5.
  </footer>
</main>

<script>
const D = __DATA__;
const SITES = __SITES__;
const css = n => getComputedStyle(document.documentElement).getPropertyValue(n).trim();
const C = {C: css('--control'), I: css('--impacted')};
const ORDER = ['VI_SHARP_C','FR_SHARP_I','TA_SHADED_C','AL_SHADED_I'];
const status = s => s.endsWith('_C') ? 'C' : 'I';
const symbol = s => s.includes('SHARP') ? 'diamond' : 'circle';
const font = {family: 'system-ui,-apple-system,Segoe UI,Roboto,sans-serif', size: 12, color: css('--text')};
const base = {font, margin: {l: 60, r: 16, t: 10, b: 50}, paper_bgcolor: 'rgba(0,0,0,0)', plot_bgcolor: 'rgba(0,0,0,0)',
              hoverlabel: {font: {family: font.family}}, showlegend: false};
const axis = (title, extra={}) => Object.assign({title: {text: title}, gridcolor: css('--rule'), zeroline: false, linecolor: css('--rule')}, extra);
const cfg = {displaylogo: false, responsive: true, modeBarButtonsToRemove: ['lasso2d','select2d','autoScale2d']};
const pct = v => v == null ? '–' : (100 * v).toFixed(0) + '%';

// tiles
const full = D.acc.filter(r => r.model_type === 'full' && r.domain === 'mosaic');
const mapped = full.reduce((a, r) => a + r.total_area_m2, 0);
const oas = full.map(r => r.oa);
document.getElementById('tiles').innerHTML = [
  [Math.round(mapped).toLocaleString('en') + ' m²', 'mapped at 1.625 cm/pixel'],
  [Math.round(100 * Math.min(...oas)) + '–' + Math.round(100 * Math.max(...oas)) + '%', 'overall map accuracy'],
  ['4', 'deep-limit sites (2 sharp, 2 shaded)'],
  ['12', 'diver transects, 120 quadrats'],
].map(([v, l]) => `<div class="tile"><div class="v">${v}</div><div class="l">${l}</div></div>`).join('');

// accuracy chart with model/region toggle
const views = {full: ['full','mosaic','Full model, whole map'], loo: ['loo','mosaic','Leave-one-site-out, whole map'],
               limit: ['full','landscape500','Full model, 500 m² limit region']};
let view = 'full';
function accRows() { const [m, d] = views[view]; return ORDER.map(s => D.acc.find(r => r.site_id === s && r.model_type === m && r.domain === d)); }
function drawAcc() {
  const rows = accRows(), metrics = [['oa','OA'],['ua_posidonia','UA (P. oceanica)'],['pa_posidonia','PA (P. oceanica)']];
  const traces = [];
  rows.forEach((r, i) => {
    metrics.forEach(([k, label], j) => {
      const v = r[k], lo = r[k + '_lower'], hi = r[k + '_upper'];
      traces.push({x: [label], y: [v], type: 'scatter', mode: 'markers', offsetgroup: r.site_id,
        marker: {color: C[status(r.site_id)], symbol: symbol(r.site_id), size: 10, line: {color: '#fff', width: 2}},
        error_y: lo == null ? {visible: false} : {type: 'data', symmetric: false, array: [hi - v], arrayminus: [v - lo], color: C[status(r.site_id)], thickness: 1.5, width: 0},
        xaxis: 'x', name: r.site_id, legendgroup: r.site_id, showlegend: j === 0,
        hovertemplate: `<b>${r.site_id}</b><br>${label}: ${pct(v)}` + (lo == null ? ' (no interval, SE 0)' : ` (${pct(lo)}–${pct(hi)})`) + '<extra></extra>'});
    });
  });
  // dodge sites horizontally within each metric
  const layout = Object.assign({}, base, {scattermode: 'group', scattergap: 0.5, showlegend: true,
    legend: {orientation: 'h', y: 1.1, x: 0, itemclick: false, itemdoubleclick: false},
    yaxis: axis('Accuracy', {tickformat: '.0%', range: [0.4, 1.03]}), xaxis: axis('')});
  Plotly.react('accChart', traces, layout, cfg);
}
const accControls = document.getElementById('accControls');
accControls.innerHTML = Object.entries(views).map(([k, v]) => `<button data-v="${k}" aria-pressed="${k === view}">${v[2]}</button>`).join('');
accControls.addEventListener('click', e => { const b = e.target.closest('button'); if (!b) return;
  view = b.dataset.v; accControls.querySelectorAll('button').forEach(x => x.setAttribute('aria-pressed', x === b)); drawAcc(); drawArea(); });

// area chart (same view)
function drawArea() {
  const rows = accRows();
  const pix = {x: rows.map(r => r.site_id), y: rows.map(r => r.mapped_posidonia_area_m2), type: 'scatter', mode: 'markers', name: 'Pixel-count',
    marker: {symbol: 'line-ew-open', size: 22, color: css('--text-2'), line: {width: 2}},
    hovertemplate: '<b>%{x}</b><br>Pixel-count area: %{y:.0f} m²<extra></extra>'};
  const adj = {x: rows.map(r => r.site_id), y: rows.map(r => r.adjusted_posidonia_area_m2), type: 'scatter', mode: 'markers', name: 'Error-adjusted',
    marker: {color: rows.map(r => C[status(r.site_id)]), symbol: rows.map(r => symbol(r.site_id)), size: 11, line: {color: '#fff', width: 2}},
    error_y: {type: 'data', symmetric: false, array: rows.map(r => r.adjusted_posidonia_area_m2_upper - r.adjusted_posidonia_area_m2),
              arrayminus: rows.map(r => r.adjusted_posidonia_area_m2 - r.adjusted_posidonia_area_m2_lower), color: css('--text-2'), thickness: 1.5, width: 0},
    customdata: rows.map(r => [r.adjusted_posidonia_area_m2_lower, r.adjusted_posidonia_area_m2_upper]),
    hovertemplate: '<b>%{x}</b><br>Error-adjusted area: %{y:.0f} m² (%{customdata[0]:.0f}–%{customdata[1]:.0f})<extra></extra>'};
  const layout = Object.assign({}, base, {showlegend: true, legend: {orientation: 'h', y: 1.08, x: 0},
    yaxis: axis('Seagrass area (m²)', {rangemode: 'tozero'}), xaxis: axis('')});
  Plotly.react('areaChart', [pix, adj], layout, cfg);
  document.getElementById('areaTable').innerHTML = '<table><tr><th>Site</th><th>Region (m²)</th><th>Pixel-count (m²)</th><th>Error-adjusted (m²)</th><th>95% interval</th><th>OA</th><th>UA</th><th>PA</th></tr>' +
    rows.map(r => `<tr><td>${r.site_id}</td><td>${r.total_area_m2.toFixed(0)}</td><td>${r.mapped_posidonia_area_m2.toFixed(0)}</td><td>${r.adjusted_posidonia_area_m2.toFixed(0)}</td><td>${r.adjusted_posidonia_area_m2_lower.toFixed(0)}–${r.adjusted_posidonia_area_m2_upper.toFixed(0)}</td><td>${pct(r.oa)}</td><td>${pct(r.ua_posidonia)}</td><td>${pct(r.pa_posidonia)}</td></tr>`).join('') + '</table>';
}

// cover chart
(function () {
  const inside = D.curve.filter(p => p.in), outside = D.curve.filter((p, i, a) => !p.in || (a[i + 1] && !a[i + 1].in));
  const band = pts => ({x: pts.map(p => p.x).concat(pts.map(p => p.x).reverse()), y: pts.map(p => p.hi).concat(pts.map(p => p.lo).reverse()),
    fill: 'toself', fillcolor: 'rgba(120,120,120,0.13)', line: {width: 0}, hoverinfo: 'skip', type: 'scatter'});
  const traces = [band(inside), band(outside),
    {x: inside.map(p => p.x), y: inside.map(p => p.m), mode: 'lines', line: {color: css('--text'), width: 2}, type: 'scatter',
     hovertemplate: 'Diver cover %{x:.0%} → curve %{y:.0%}<extra></extra>'},
    {x: outside.map(p => p.x), y: outside.map(p => p.m), mode: 'lines', line: {color: css('--text-2'), width: 2, dash: 'dash'}, type: 'scatter',
     hovertemplate: 'Extrapolated: diver cover %{x:.0%} → curve %{y:.0%}<extra></extra>'}];
  ORDER.forEach(s => {
    const q = D.quadrats.filter(r => r.site_id === s).map(r => Object.assign({}, r, {map: D.transects.find(t => t.site_id === s && t.t === r.t).map}));
    traces.push({x: q.map(r => r.div), y: q.map(r => r.map), type: 'scatter', mode: 'markers', name: s + ' quadrats',
      marker: {color: C[status(s)], symbol: symbol(s), size: 6, opacity: 0.35},
      text: q.map(r => `${r.t} Q${r.q}`),
      hovertemplate: `<b>${s} %{text}</b><br>Quadrat diver cover: %{x:.1%}<br>Transect map cover: %{y:.0%}<extra></extra>`});
  });
  ORDER.forEach(s => {
    const t = D.transects.filter(r => r.site_id === s);
    traces.push({x: t.map(r => r.div), y: t.map(r => r.map), type: 'scatter', mode: 'markers', name: s,
      marker: {color: C[status(s)], symbol: symbol(s), size: 10, line: {color: '#fff', width: 2}},
      error_x: {type: 'data', array: t.map(r => r.div_se), color: C[status(s)], thickness: 1.2, width: 0},
      error_y: {type: 'data', array: t.map(r => r.map_se), color: C[status(s)], thickness: 1.2, width: 0},
      text: t.map(r => r.t),
      hovertemplate: `<b>${s} %{text}</b><br>Diver cover: %{x:.1%}<br>Map cover: %{y:.0%}<extra></extra>`});
  });
  const layout = Object.assign({}, base, {xaxis: axis('Diver cover (shoot cover in quadrats)', {tickformat: '.0%', range: [0, 0.5]}),
    yaxis: axis('Map cover (error-adjusted)', {tickformat: '.0%', range: [0, 1]}),
    annotations: [['VI_SHARP_C', 0.205, 0.76], ['FR_SHARP_I', 0.085, 0.50], ['AL_SHADED_I', 0.035, 0.66], ['TA_SHADED_C', 0.07, 0.26]].map(([s, x, y]) =>
      ({x, y, text: s, showarrow: false, xanchor: 'left', font: {size: 11, color: C[status(s)]}}))});
  Plotly.newPlot('coverChart', traces, layout, cfg);
})();

// cumulative chart
(function () {
  const traces = ORDER.map(s => ({x: D.cum[s].map(p => p[0]), y: D.cum[s].map(p => p[1] / 100), type: 'scatter', mode: 'lines', name: s,
    line: {color: C[status(s)], width: 2, dash: s.includes('SHARP') ? 'solid' : 'dot'},
    hovertemplate: `<b>${s}</b><br>%{x} largest patches hold %{y:.0%} of the seagrass area<extra></extra>`}));
  const layout = Object.assign({}, base, {xaxis: axis('Patches ranked by area', {rangemode: 'tozero'}),
    yaxis: axis('Cumulative seagrass area', {tickformat: '.0%', range: [0, 1.02]}),
    showlegend: true, legend: {orientation: 'h', y: -0.28, x: 0, itemclick: false, itemdoubleclick: false}, margin: {l: 60, r: 16, t: 10, b: 90},
    shapes: [{type: 'line', xref: 'paper', x0: 0, x1: 1, y0: 0.9, y1: 0.9, line: {color: css('--neutral'), width: 1, dash: 'dot'}}],
    annotations: [{xref: 'paper', x: 0.01, y: 0.9, text: '90% of the area', showarrow: false, yshift: 9, xanchor: 'left', font: {size: 11, color: css('--text-2')}}]});
  Plotly.newPlot('cumChart', traces, layout, cfg);
})();

// PCA biplot
(function () {
  const scale = 1.9, traces = [];
  D.load.forEach(l => traces.push({x: [0, scale * l.PC1], y: [0, scale * l.PC2], mode: 'lines+text', type: 'scatter',
    line: {color: css('--neutral'), width: 1.5}, text: ['', l.metric], textposition: 'top center', textfont: {size: 11, color: css('--text-2')},
    hovertemplate: `<b>${l.metric}</b><br>loading PC1 ${l.PC1.toFixed(2)}, PC2 ${l.PC2.toFixed(2)}<extra></extra>`}));
  D.pca.forEach(p => traces.push({x: [p.PC1], y: [p.PC2], type: 'scatter', mode: 'markers+text', text: [p.site_id], textposition: 'bottom center',
    textfont: {size: 11}, marker: {color: C[p.impact_control], symbol: symbol(p.site_id), size: 13, line: {color: '#fff', width: 2}},
    hovertemplate: `<b>${p.site_id}</b><br>PC1 %{x:.2f}, PC2 %{y:.2f}<extra></extra>`}));
  const layout = Object.assign({}, base, {xaxis: axis(`PC1 (${D.var.PC1}%)`, {range: [-3, 3.6]}), yaxis: axis(`PC2 (${D.var.PC2}%)`, {range: [-2.6, 2.8], scaleanchor: 'x'})});
  Plotly.newPlot('pcaChart', traces, layout, cfg);
})();

// habitat metric bars with selector
const metrics = {number_of_patches: ['NP', 'Number of patches', v => v.toFixed(0)], area_md: ['AREA_MD', 'Median patch area (m²)', v => v.toFixed(3)],
  shape_index_md: ['SHAPE_MD', 'Median shape index', v => v.toFixed(2)], euclidean_nearest_neighbor_md: ['ENN_MD', 'Median nearest-neighbour distance (m)', v => v.toFixed(2)],
  proportion_of_landscape: ['PLAND', 'Seagrass cover, pixel count (%)', v => v.toFixed(1)], largest_patch_index: ['LPI', 'Largest patch index (%)', v => v.toFixed(1)]};
let metric = 'number_of_patches';
function drawMetric() {
  const rows = ORDER.map(s => D.hab.find(h => h.site_id === s)), [code, label, fmt] = metrics[metric];
  const trace = {x: rows.map(r => r.site_id), y: rows.map(r => r[metric]), type: 'bar', width: 0.55,
    marker: {color: rows.map(r => C[r.impact_control]), line: {color: '#fff', width: 2}},
    text: rows.map(r => fmt(r[metric])), textposition: 'outside', cliponaxis: false, textfont: {color: css('--text')},
    hovertemplate: `<b>%{x}</b><br>${code}: %{text}<extra></extra>`};
  const layout = Object.assign({}, base, {bargap: 0.4, yaxis: axis(label, {rangemode: 'tozero'}), xaxis: axis(''), margin: {l: 78, r: 16, t: 24, b: 50}});
  Plotly.react('metricChart', [trace], layout, cfg);
}
const mc = document.getElementById('metricControls');
mc.innerHTML = Object.entries(metrics).map(([k, v]) => `<button data-m="${k}" aria-pressed="${k === metric}">${v[0]}</button>`).join('');
mc.addEventListener('click', e => { const b = e.target.closest('button'); if (!b) return;
  metric = b.dataset.m; mc.querySelectorAll('button').forEach(x => x.setAttribute('aria-pressed', x === b)); drawMetric(); });

// patch-level rainclouds (half-violin + box + points)
const patchMetrics = {area: ['AREA', 'Patch area (m²)'], shape: ['SHAPE', 'Shape index'], enn: ['ENN', 'Nearest-neighbour distance (m)']};
let patchMetric = 'area';
function drawRain() {
  // as in the paper: half-violin (density in log space) on the left, box at its edge, jittered points on the right
  const [code, label] = patchMetrics[patchMetric];
  const sitesX = {TA_SHADED_C: 0, AL_SHADED_I: 1, VI_SHARP_C: 2.5, FR_SHARP_I: 3.5};
  const signed = v => (v > 0 ? '+' : v < 0 ? '−' : '') + Math.abs(v).toFixed(2);
  const plain = v => (v < 0 ? '−' : '') + Math.abs(v).toFixed(2);
  const traces = [], boxes = [];
  const quantile = (sorted, q) => { const pos = (sorted.length - 1) * q, base = Math.floor(pos);
    return sorted[base] + (sorted[Math.min(base + 1, sorted.length - 1)] - sorted[base]) * (pos - base); };
  Object.entries(sitesX).forEach(([s, x0], i) => {
    const values = D.patches[s][patchMetric].filter(v => v > 0), logs = values.map(Math.log10), color = C[status(s)];
    const n = logs.length, mean = logs.reduce((a, b) => a + b, 0) / n;
    const sd = Math.sqrt(logs.reduce((a, b) => a + (b - mean) ** 2, 0) / (n - 1));
    const bw = 1.06 * sd * Math.pow(n, -0.2), lo = Math.min(...logs), hi = Math.max(...logs);
    const grid = Array.from({length: 120}, (_, k) => lo + (hi - lo) * k / 119);
    const dens = grid.map(g => logs.reduce((a, v) => a + Math.exp(-0.5 * ((g - v) / bw) ** 2), 0));
    const dmax = Math.max(...dens);
    traces.push({type: 'scatter', mode: 'lines', x: grid.map((g, k) => x0 - 0.42 * dens[k] / dmax).concat([x0, x0]),
      y: grid.map(g => 10 ** g).concat([10 ** hi, 10 ** lo]), fill: 'toself', fillcolor: color, line: {color, width: 0.5},
      hoverinfo: 'skip'});
    const sorted = values.slice().sort((a, b) => a - b), q1 = quantile(sorted, 0.25), q2 = quantile(sorted, 0.5), q3 = quantile(sorted, 0.75);
    const lw = Math.log10(q1) - 1.5 * (Math.log10(q3) - Math.log10(q1)), uw = Math.log10(q3) + 1.5 * (Math.log10(q3) - Math.log10(q1));
    const wlo = sorted.find(v => Math.log10(v) >= lw), whi = sorted.slice().reverse().find(v => Math.log10(v) <= uw);
    const ink = {color: '#191919', width: 1.2};
    boxes.push({type: 'line', x0, x1: x0, y0: wlo, y1: q1, line: ink, layer: 'above'},
               {type: 'line', x0, x1: x0, y0: q3, y1: whi, line: ink, layer: 'above'},
               {type: 'rect', x0: x0 - 0.05, x1: x0 + 0.05, y0: q1, y1: q3, fillcolor: '#ffffff', line: ink, layer: 'above'},
               {type: 'line', x0: x0 - 0.05, x1: x0 + 0.05, y0: q2, y1: q2, line: {color: '#191919', width: 2}, layer: 'above'});
    traces.push({type: 'scatter', mode: 'markers', x: [x0], y: [q2], marker: {size: 14, opacity: 0}, hoverlabel: {bgcolor: '#fff'},
      hovertemplate: `<b>${s}</b><br>median ${code}: ${q2.toPrecision(3)}<br>quartiles: ${q1.toPrecision(3)}–${q3.toPrecision(3)}<extra></extra>`});
    const rng = (k => () => { k = (k * 9301 + 49297) % 233280; return k / 233280; })(i + 11);
    traces.push({type: 'scatter', mode: 'markers', x: values.map(() => x0 + 0.08 + 0.32 * rng()), y: values,
      marker: {size: 3.5, color, opacity: 0.55, symbol: symbol(s)},
      hovertemplate: `<b>${s}</b><br>${code}: %{y:.3g}<extra></extra>`});
  });
  const pairs = [['TA_SHADED_C', 'AL_SHADED_I', 0.5], ['VI_SHARP_C', 'FR_SHARP_I', 3.0]];
  const annotations = pairs.map(([ref, cmp, x]) => { const p = D.pairwise.find(q => q.metric === code && q.reference === ref);
      return {x, y: 1.0, yref: 'paper', text: `r = ${signed(p.r)}<br>(${plain(p.lo)}, ${plain(p.hi)})`, showarrow: false,
              font: {size: 11, color: css('--text')}, yanchor: 'bottom'}; })
    .concat([['SHADED', 0.5], ['SHARP', 3.0]].map(([t, x]) => ({x, y: -0.2, yref: 'paper', text: t, showarrow: false, font: {size: 12, color: css('--text-2')}})));
  const layout = Object.assign({}, base, {yaxis: axis(label, {type: 'log', dtick: 1}),
    xaxis: axis('', {tickvals: Object.values(sitesX), ticktext: Object.keys(sitesX), range: [-0.6, 4.05], showgrid: false}),
    shapes: [{type: 'line', x0: 1.75, x1: 1.75, yref: 'paper', y0: 0, y1: 1, line: {color: css('--neutral'), width: 1, dash: 'dot'}}].concat(boxes),
    annotations, margin: {l: 64, r: 16, t: 44, b: 70}});
  Plotly.react('rainChart', traces, layout, cfg);
}
const pc = document.getElementById('patchControls');
pc.innerHTML = Object.entries(patchMetrics).map(([k, v]) => `<button data-p="${k}" aria-pressed="${k === patchMetric}">${v[0]}</button>`).join('');
pc.addEventListener('click', e => { const b = e.target.closest('button'); if (!b) return;
  patchMetric = b.dataset.p; pc.querySelectorAll('button').forEach(x => x.setAttribute('aria-pressed', x === b)); drawRain(); });

drawAcc(); drawArea(); drawMetric(); drawRain();

// orthomosaic tiles (one PMTiles file per site, zoom 16-25, 3.7 mm per pixel at zoom 25), shared by all maps
const ARCHIVES = {};
function orthoLayer(siteId) {
  ARCHIVES[siteId] = ARCHIVES[siteId] || new pmtiles.PMTiles(`assets/${siteId}_mosaic.pmtiles`);
  const layer = pmtiles.leafletRasterLayer(ARCHIVES[siteId], {minNativeZoom: 16, maxNativeZoom: 25, maxZoom: 27, zIndex: 2,
                                                           bounds: L.latLngBounds(SITES[siteId].mosaic_bounds)});
  return layer;
}

// one small map per 500 m2 limit region: orthomosaic, habitat map and patches, each toggleable
(function () {
  const holder = document.getElementById('limitMaps');
  ORDER.forEach(s => {
    const card = document.createElement('div'); card.className = 'card';
    const mark = s.includes('SHARP') ? '&#9670;' : '&#9679;';
    card.innerHTML = `<h3><span style="color:${C[status(s)]}">${mark}</span> ${s}</h3><div class="minimap" id="mini_${s}"></div>`;
    holder.appendChild(card);
    const site = SITES[s];
    const m = L.map(`mini_${s}`, {zoomSnap: 0.25, maxZoom: 27, attributionControl: false, scrollWheelZoom: false});
    const ortho = orthoLayer(s).addTo(m);
    const habitat = L.imageOverlay(`assets/${s}_map.png`, site.map_bounds);
    const patchLayer = L.imageOverlay(`assets/${s}_patches.png`, site.patch_bounds).addTo(m);
    const outline = L.geoJSON(site.limit500, {style: {color: '#ffffff', weight: 2, fill: false, dashArray: '5 4'}}).addTo(m);
    L.control.layers(null, {'Orthomosaic': ortho, 'Habitat map': habitat, 'Patches': patchLayer, 'Limit region': outline}, {collapsed: true}).addTo(m);
    L.control.scale({imperial: false, maxWidth: 80}).addTo(m);
    m.fitBounds(outline.getBounds(), {padding: [8, 8]});
    m.on('click', () => m.scrollWheelZoom.enable());
    m.on('mouseout', () => m.scrollWheelZoom.disable());
  });
})();

// study-site map
(function () {
  const map = L.map('map', {zoomSnap: 0.25, maxZoom: 27});
  // open basemaps: PNOA aerial orthophotos (IGN, CC BY 4.0), Sentinel-2 cloudless (EOX, CC BY-NC-SA 4.0) and OpenStreetMap (ODbL)
  const pnoa = L.tileLayer('https://www.ign.es/wmts/pnoa-ma?request=GetTile&service=WMTS&version=1.0.0&layer=OI.OrthoimageCoverage&style=default&format=image/jpeg&tilematrixset=GoogleMapsCompatible&tilematrix={z}&tilerow={y}&tilecol={x}',
    {maxNativeZoom: 19, maxZoom: 27, attribution: 'PNOA CC BY 4.0 <a href="https://www.scne.es">scne.es</a>'});
  const eox = L.tileLayer('https://tiles.maps.eox.at/wmts/1.0.0/s2cloudless-2024_3857/default/g/{z}/{y}/{x}.jpg',
    {maxNativeZoom: 17, maxZoom: 27, attribution: '<a href="https://cloudless.eox.at">EOxCloudless</a> by EOX IT Services GmbH (contains modified Copernicus Sentinel data 2024)'}).addTo(map);
  const osm = L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png',
    {maxNativeZoom: 19, maxZoom: 27, attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'});
  const groups = {mosaic: L.layerGroup(), habitat: L.layerGroup(), patches: L.layerGroup(), limit: L.layerGroup(), regions: L.layerGroup(), transects: L.layerGroup(), markers: L.layerGroup()};
  const siteMarkers = L.layerGroup().addTo(map);
  const all = [];
  Object.values(SITES).forEach(s => {
    const color = C[status(s.site_id)];
    orthoLayer(s.site_id).addTo(groups.mosaic);
    L.imageOverlay(`assets/${s.site_id}_map.png`, s.map_bounds).addTo(groups.habitat);
    L.imageOverlay(`assets/${s.site_id}_patches.png`, s.patch_bounds).addTo(groups.patches);
    L.geoJSON(s.limit500, {style: {color: '#ffffff', weight: 2.5, fill: false, dashArray: '6 4'}}).bindTooltip(`${s.site_id}: 500 m² limit region`).addTo(groups.limit);
    L.geoJSON(s.regions50, {style: {color: '#5ec8ff', weight: 1.5, fillOpacity: 0}, onEachFeature: (f, l) => l.bindTooltip(`${s.site_id} ${f.properties.transect || ''}: 50 m² transect region`)}).addTo(groups.regions);
    L.geoJSON(s.transects, {style: {color: '#ff3b6b', weight: 2}}).bindTooltip(`${s.site_id}: diver transect`).addTo(groups.transects);
    L.geoJSON(s.markers, {style: {color: '#ffd400', weight: 2, fillColor: '#ffd400', fillOpacity: 0.9},
      pointToLayer: (f, ll) => L.circleMarker(ll, {radius: 4, color: '#fff', weight: 1.5, fillColor: '#ffd400', fillOpacity: 1})}).bindTooltip('Deep-limit marker').addTo(groups.markers);
    const b = L.latLngBounds(s.mosaic_bounds); all.push(b);
    const shape = s.site_id.includes('SHARP')
      ? `<div style="width:13px;height:13px;background:${color};border:2px solid #fff;transform:rotate(45deg);box-shadow:0 0 2px rgba(0,0,0,.4)"></div>`
      : `<div style="width:16px;height:16px;background:${color};border:2px solid #fff;border-radius:50%;box-shadow:0 0 2px rgba(0,0,0,.4)"></div>`;
    L.marker(b.getCenter(), {icon: L.divIcon({html: shape, className: '', iconSize: [18, 18], iconAnchor: [9, 9]})})
      .bindTooltip(s.site_id, {permanent: true, direction: s.site_id === 'VI_SHARP_C' ? 'left' : 'right', className: 'site-label', offset: [s.site_id === 'VI_SHARP_C' ? -8 : 8, 0]})
      .on('click', () => map.fitBounds(b, {padding: [20, 20]})).addTo(siteMarkers);
  });
  Object.entries(groups).forEach(([k, g]) => { if (k !== 'habitat' && k !== 'patches') g.addTo(map); });   // habitat map off at start, so the orthomosaic shows first
  const overview = all.reduce((a, b) => a.extend(b), L.latLngBounds(all[0].getSouthWest(), all[0].getNorthEast()));
  map.fitBounds(overview, {padding: [40, 40]});
  map.on('zoomend', () => { const z = map.getZoom(); if (z >= 19) map.removeLayer(siteMarkers); else siteMarkers.addTo(map); });
  L.control.layers({'Satellite (Sentinel-2 cloudless, EOX)': eox, 'Aerial orthophoto (PNOA, IGN)': pnoa, 'OpenStreetMap': osm}, {'Orthomosaic': groups.mosaic, 'Habitat map': groups.habitat, 'Patches in the 500 m² limit region': groups.patches, '500 m² limit region': groups.limit,
    '50 m² transect regions': groups.regions, 'Diver transects': groups.transects, 'Deep-limit markers': groups.markers}, {collapsed: false}).addTo(map);
  L.control.scale({imperial: false}).addTo(map);
  const legend = L.control({position: 'bottomright'});
  legend.onAdd = () => { const d = L.DomUtil.create('div', 'maplegend');
    d.innerHTML = '<i style="background:rgba(0,122,77,0.8)"></i><em>P. oceanica</em><br><i style="background:rgba(240,200,60,0.5)"></i>Other substrate'; return d; };
  legend.addTo(map);
  const sc = document.getElementById('siteControls');
  sc.innerHTML = '<button data-s="all" aria-pressed="true">All sites</button>' + ORDER.map(s => `<button data-s="${s}" aria-pressed="false">${s}</button>`).join('');
  sc.addEventListener('click', e => { const btn = e.target.closest('button'); if (!btn) return;
    sc.querySelectorAll('button').forEach(x => x.setAttribute('aria-pressed', x === btn));
    if (btn.dataset.s === 'all') map.fitBounds(overview, {padding: [40, 40]});
    else map.fitBounds(L.latLngBounds(SITES[btn.dataset.s].mosaic_bounds), {padding: [20, 20]}); });
})();
</script>
</body>
</html>
'''

page = (template.replace('__DATA__', json.dumps(data, separators=(',', ':')))
        .replace('__SITES__', json.dumps(sites, separators=(',', ':'))))
with open(out_path, 'w', encoding='utf-8') as file:
    file.write(page)
print(out_path, round(os.path.getsize(out_path) / 1e3), 'kB')
