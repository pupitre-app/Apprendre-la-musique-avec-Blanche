// Hors ligne : on garde le jeu et ses sons sur l'appareil.
// Changer VERSION à chaque mise à jour pour que les tablettes récupèrent la nouvelle version.
const VERSION = 'blanche-0.14.0';
const FILES = ['./', './index.html', './studio.html', './jszip.min.js', './voix/phrases.csv', './manifest.webmanifest', './icon-192.png', './icon-512.png', './sons/celesta-C5.mp3', './sons/celesta-C6.mp3', './sons/celesta-E5.mp3', './sons/celesta-E6.mp3', './sons/celesta-G5.mp3', './sons/celesta-G6.mp3', './sons/clarinet-C5.mp3', './sons/clarinet-D4.mp3', './sons/clarinet-E4.mp3', './sons/clarinet-G4.mp3', './sons/flute-A4.mp3', './sons/flute-C4.mp3', './sons/flute-F4.mp3', './sons/flute-C5.mp3', './sons/flute-D4.mp3', './sons/flute-E4.mp3', './sons/flute-E5.mp3', './sons/flute-G4.mp3', './sons/flute-G5.mp3', './sons/glockenspiel-C6.mp3', './sons/glockenspiel-C7.mp3', './sons/glockenspiel-E6.mp3', './sons/glockenspiel-G6.mp3', './sons/marimba-C5.mp3', './sons/marimba-D4.mp3', './sons/marimba-E4.mp3', './sons/marimba-E5.mp3', './sons/marimba-G4.mp3', './sons/marimba-G5.mp3', './sons/orchestral_harp-C3.mp3', './sons/orchestral_harp-C4.mp3', './sons/orchestral_harp-C5.mp3', './sons/orchestral_harp-D4.mp3', './sons/orchestral_harp-E3.mp3', './sons/orchestral_harp-E4.mp3', './sons/orchestral_harp-G4.mp3', './sons/violin-C5.mp3', './sons/violin-D4.mp3', './sons/violin-E4.mp3', './sons/violin-E5.mp3', './sons/violin-G4.mp3'];
self.addEventListener('install', e => {
  e.waitUntil(caches.open(VERSION).then(c => c.addAll(FILES)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== VERSION).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET') return;
  const url = new URL(e.request.url);
  // la page : réseau d'abord (pour avoir la dernière version), le cache si on est hors ligne
  if (e.request.mode === 'navigate') {
    e.respondWith(fetch(e.request).then(r => { const c = r.clone(); caches.open(VERSION).then(x => x.put('./index.html', c)); return r; })
      .catch(() => caches.match('./index.html')));
    return;
  }
  // sons, icônes, police : le cache d'abord, sinon le réseau (et on garde une copie)
  e.respondWith(caches.match(e.request).then(hit => hit || fetch(e.request).then(r => {
    if (r.ok && (url.origin === location.origin || url.host.endsWith('gstatic.com') || url.host.endsWith('googleapis.com'))) {
      const c = r.clone(); caches.open(VERSION).then(x => x.put(e.request, c));
    }
    return r;
  })));
});
