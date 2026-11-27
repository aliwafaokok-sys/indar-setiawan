import webview

APP_URL = "https://script.google.com/macros/s/KODE_DEPLOY_ANDA/exec"
APP_TITLE = "Nama Aplikasi Saya"

webview.create_window(APP_TITLE, APP_URL, width=1200, height=800)
webview.start()
