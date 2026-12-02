"""Build the empty partner copy (pasangan.html) and the standalone page (catatan.html) from index.html."""
import os, sys
here = os.path.dirname(os.path.abspath(__file__))
h = open(os.path.join(here, 'index.html')).read()
def rep(s, a, b):
    assert s.count(a) == 1, a
    return s.replace(a, b)
p = rep(h, '<title>Catatan Keuangan Daffa</title>', '<title>Catatan Keuangan</title>')
p = rep(p, '<div class="hello" id="hello"><small>Catatan Keuangan</small><b>Daffa</b></div>', '<div class="hello" id="hello"><small>Selamat datang di</small><b>Catatan Keuangan</b></div>')
p = rep(p, 'const APP = { nama: "Daffa", pribadi: false };', 'const APP = { nama: "", pribadi: true };')
p = rep(p, '<link rel="artifact-thumbnail" href="thumb.png">\n', '')
open(os.path.join(here, 'pasangan.html'), 'w').write(p)
head = '''<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#183327">
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" type="image/png" href="logo-192.png">
<link rel="apple-touch-icon" href="logo.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Keuangan">
<style>:root{color-scheme:light;padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}body{margin:0;font:14px system-ui,sans-serif}img{max-width:100%}[hidden]{display:none!important}</style>
</head>
<body>
'''
out = sys.argv[1] if len(sys.argv) > 1 else here
open(os.path.join(out, 'catatan.html'), 'w').write(head + p + '\n</body>\n</html>\n')
print('built')
