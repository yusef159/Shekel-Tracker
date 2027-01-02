// Keep receipt pages and purchase data out of offline caches.
self.addEventListener("install", () => self.skipWaiting());
self.addEventListener("activate", (event) => event.waitUntil(self.clients.claim()));
self.addEventListener("fetch", (event) => {
  if (event.request.mode !== "navigate" || event.request.method !== "GET") return;
  event.respondWith(fetch(event.request, {cache: "no-store"}).catch(() => new Response(
    "<!doctype html><html><meta charset=utf-8><meta name=viewport content='width=device-width,initial-scale=1'><title>Shekel Tracker</title><body style='padding:2rem;font:1rem system-ui'><h1>Shekel Tracker</h1><p>Reconnect to your Shekel Tracker server to continue.</p><p dir=rtl lang=he>יש להתחבר מחדש לשרת כדי להמשיך.</p></body></html>",
    {headers: {"Content-Type": "text/html; charset=utf-8", "Cache-Control": "no-store"}, status: 503}
  )));
});
