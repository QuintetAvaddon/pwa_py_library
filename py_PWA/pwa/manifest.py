import json


class WebAppManifest:
    def __init__(
        self,
        name: str,
        short_name: str,
        start_url: str = "/",
        theme_color: str = "#ffffff",
        background_color: str = "#ffffff",
    ):
        self.name = name
        self.short_name = short_name
        self.start_url = start_url
        self.theme_color = theme_color
        self.background_color = background_color
        self.icons = []

    def add_icon(self, src: str, size: str, icon_type: str = "image/png"):
        self.icons.append({
            "src": src,
            "sizes": size,
            "type": icon_type
        })

    def to_dict(self) -> dict:
        return {
            "name": self.name,
            "short_name": self.short_name,
            "start_url": self.start_url,
            "display": "standalone",
            "theme_color": self.theme_color,
            "background_color": self.background_color,
            "icons": self.icons,
        }

    def save(self, filename: str = "manifest.webmanifest"):
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(self.to_dict(), f, ensure_ascii=False, indent=2)