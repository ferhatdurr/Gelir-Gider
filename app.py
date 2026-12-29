import os
import sys
import webview


def kaynak_yolu(dosya_adi):
    if hasattr(sys, "_MEIPASS"):
        return os.path.join(sys._MEIPASS, dosya_adi)
    return os.path.join(os.path.abspath("."), dosya_adi)


html_yolu = kaynak_yolu("gelir_gider_takip_uygulamas.html")

webview.create_window(
    title="Gelir & Gider Takip",
    url=f"file:///{html_yolu.replace(os.sep, '/')}",
    width=1100,
    height=750,
    resizable=True,
)
webview.start()
