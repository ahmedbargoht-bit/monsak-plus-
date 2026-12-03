// المساعد الشخصي (3/12/2026) — Service Worker لصفحة va.html بس (scope ./va.html) — مابيأثرش على التطبيقات التانية اللي scope بتاعها ./
// شغلته: يستقبل إشعارات التذكير ويفتح الصفحة لما تضغط عليها. مفيش كاش للصفحة عشان أي تحديث يوصل على طول.
self.addEventListener('install', e => self.skipWaiting());
self.addEventListener('activate', e => e.waitUntil(self.clients.claim()));
self.addEventListener('push', e => {
  let d = {};
  try { d = e.data ? e.data.json() : {}; } catch (_) { d = { title: 'المساعد', body: e.data ? e.data.text() : '' }; }
  e.waitUntil(self.registration.showNotification(d.title || 'المساعد', {
    body: d.body || '', tag: d.tag || 'va', renotify: true, dir: 'rtl', lang: 'ar',
    icon: './icon-192.png', badge: './icon-192.png', data: { id: d.id || null }
  }));
});
self.addEventListener('notificationclick', e => {
  e.notification.close();
  const url = './va.html' + (e.notification.data && e.notification.data.id ? '#t=' + e.notification.data.id : '');
  e.waitUntil(self.clients.matchAll({ type: 'window', includeUncontrolled: true }).then(list => {
    for (const c of list) { if (c.url.includes('va.html')) { c.focus(); c.postMessage({ type: 'va-open', id: e.notification.data && e.notification.data.id }); return; } }
    return self.clients.openWindow(url);
  }));
});
