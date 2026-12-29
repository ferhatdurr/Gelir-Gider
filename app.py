import os
import webview

html_yolu = os.path.abspath("gelir_gider_takip.html")

webview.create_window(
    title="Gelir & Gider Takip",
    url=f"file://{html_yolu}",
    width=1100,
    height=750,
    resizable=True,
)
webview.start()
