from pwa import WebAppManifest, ServiceWorker

# Генерация manifest
manifest = WebAppManifest(
    name="Coursework PWA",
    short_name="PWA"
)

manifest.add_icon("/icon-192.png", "192x192")
manifest.add_icon("/icon-512.png", "512x512")
manifest.save()

# Генерация service worker
sw = ServiceWorker()
sw.add_file("/")
sw.add_file("/index.html")
sw.add_file("/style.css")
sw.save()

print("PWA-файлы успешно сгенерированы.")