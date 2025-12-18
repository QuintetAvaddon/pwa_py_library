# PWA Python Library

Данная библиотека предназначена для генерации файлов Progressive Web App:
- Web App Manifest
- Service Worker

Библиотека написана на языке Python и не требует развёртывания сервера.

## Возможности
- Генерация manifest.webmanifest
- Настройка иконок
- Генерация service-worker.js с кешированием ресурсов

## Пример использования
```python
from pwa import WebAppManifest, ServiceWorker