// Eigener Einstieg nur für Globus-Vorschauen (lädt keine Web-Schriften → rendert auch offline).
// npx remotion still src/globe-preview/index.ts Globe3DTest out.png --frame=60 --gl=angle
import {registerRoot} from 'remotion';
import {GlobePreviewRoot} from './Root';
registerRoot(GlobePreviewRoot);
