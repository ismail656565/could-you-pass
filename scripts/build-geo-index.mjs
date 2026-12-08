// Baut src/data/geoIndex.json: ISO-Alpha-2 (wie public/flags) → world-atlas-50m-Feature-ID + Mittelpunkt (lon/lat).
// Aufruf: node scripts/build-geo-index.mjs
import {readdirSync, writeFileSync, readFileSync} from 'node:fs';
import {feature} from 'topojson-client';
import {geoCentroid, geoArea} from 'd3-geo';
const w = JSON.parse(readFileSync('node_modules/world-atlas/countries-50m.json', 'utf8'));
const feats = feature(w, w.objects.countries).features;
const norm = (s) => s.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase().replace(/&/g, 'and').replace(/[^a-z]/g, '');
const byName = new Map(feats.map((f) => [norm(f.properties.name), f]));
const dn = new Intl.DisplayNames(['en'], {type: 'region'});
const ALIAS = {us: 'United States of America', cd: 'Dem. Rep. Congo', cg: 'Congo', cf: 'Central African Rep.', do: 'Dominican Rep.', gq: 'Eq. Guinea', ss: 'S. Sudan', ba: 'Bosnia and Herz.', mk: 'Macedonia', sb: 'Solomon Is.', mh: 'Marshall Is.', kn: 'St. Kitts and Nevis', vc: 'St. Vin. and Gren.', ag: 'Antigua and Barb.', st: 'São Tomé and Principe', sz: 'eSwatini', cz: 'Czechia', ci: "Côte d'Ivoire", tl: 'Timor-Leste', va: 'Vatican', fm: 'Micronesia', ps: 'Palestine', kr: 'South Korea', kp: 'North Korea', la: 'Laos', mm: 'Myanmar', cv: 'Cabo Verde', bs: 'Bahamas', gm: 'Gambia', ae: 'United Arab Emirates', gb: 'United Kingdom', ru: 'Russia', vn: 'Vietnam', bn: 'Brunei', sy: 'Syria', ir: 'Iran', md: 'Moldova', tz: 'Tanzania', bo: 'Bolivia', ve: 'Venezuela', tw: 'Taiwan', xk: 'Kosovo', tr: 'Turkey', fk: 'Falkland Is.', fo: 'Faeroe Is.', pf: 'Fr. Polynesia', nc: 'New Caledonia', pr: 'Puerto Rico', gl: 'Greenland', hk: 'Hong Kong', mo: 'Macao', eh: 'W. Sahara', bl: 'St-Barthélemy', mf: 'St-Martin', pm: 'St. Pierre and Miquelon', wf: 'Wallis and Futuna Is.', ky: 'Cayman Is.', tc: 'Turks and Caicos Is.', vg: 'British Virgin Is.', vi: 'U.S. Virgin Is.', mp: 'N. Mariana Is.', cw: 'Curaçao', sx: 'Sint Maarten', ax: 'Åland', hm: 'Heard I. and McDonald Is.', io: 'Br. Indian Ocean Ter.', tf: 'Fr. S. Antarctic Lands', gs: 'S. Geo. and the Is.', ck: 'Cook Is.', pn: 'Pitcairn Is.', sh: 'Saint Helena', lc: 'Saint Lucia'};
const out = {};
const miss = [];
for (const file of readdirSync('public/flags')) {
  const m = file.match(/^([a-z]{2})\.svg$/);
  if (!m) continue;
  const a2 = m[1];
  let name = ALIAS[a2];
  if (!name) { try { name = dn.of(a2.toUpperCase()); } catch { name = undefined; } }
  const f = name ? byName.get(norm(name)) : undefined;
  if (!f) { miss.push(`${a2}:${name}`); continue; }
  const [lon, lat] = geoCentroid(f);
  out[a2] = {id: String(f.id ?? f.properties.name), name: f.properties.name, lon: +lon.toFixed(2), lat: +lat.toFixed(2), area: +geoArea(f).toExponential(3)};
}
// Hand-Korrekturen: Mittelpunkt auf das Kernland (Übersee-Gebiete ziehen den Schwerpunkt weg)
const FIX = {fr: [2.4, 46.6], us: [-98.5, 39.8], nl: [5.3, 52.2], no: [9.0, 61.5], ru: [96, 61], nz: [172.5, -41.5], dk: [9.5, 56.0], gb: [-2.5, 54.0], pt: [-8.2, 39.6], es: [-3.7, 40.2], cl: [-71.5, -35.7], ec: [-78.5, -1.5], ki: [-157.4, 1.9], fj: [178.0, -17.8]};
for (const [k, [lon, lat]] of Object.entries(FIX)) if (out[k]) Object.assign(out[k], {lon, lat});
// Nicht in world-atlas 50m (zu klein): nur Punkt + Markierung
for (const [k, name, lon, lat] of [['tv', 'Tuvalu', 179.2, -8.5]]) out[k] = {id: '', name, lon, lat, area: 0};
writeFileSync('src/data/geoIndex.json', JSON.stringify(out));
console.log(Object.keys(out).length, 'Länder;', 'nicht gefunden:', miss.join(' '));
