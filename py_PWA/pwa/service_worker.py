class ServiceWorker:
    def __init__(self, cache_name: str = "pwa-cache-v1"):
        self.cache_name = cache_name
        self.files = []

    def add_file(self, path: str):
        self.files.append(path)

    def generate(self) -> str:
        files = ",\n  ".join(f'"{f}"' for f in self.files)

        return f"""
const CACHE_NAME = "{self.cache_name}";
const FILES_TO_CACHE = [
  {files}
];

self.addEventListener("install", event => {{
  event.waitUntil(
    caches.open(CACHE_NAME)
      .then(cache => cache.addAll(FILES_TO_CACHE))
  );
}});

self.addEventListener("fetch", event => {{
  event.respondWith(
    caches.match(event.request)
      .then(response => response || fetch(event.request))
  );
}});
""".strip()

    def save(self, filename: str = "service-worker.js"):
        with open(filename, "w", encoding="utf-8") as f:
            f.write(self.generate())