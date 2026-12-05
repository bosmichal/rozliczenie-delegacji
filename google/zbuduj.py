"""Tworzy google/Index.html (wersję dla Google Apps Script) z ../index.html.

Apps Script nie udostępnia osobnych plików .js, więc biblioteki PDF ładują się z CDN
(cdnjs, a w razie problemu jsDelivr). Uruchom ponownie po każdej zmianie index.html:
    python3 google/zbuduj.py
"""
import pathlib, re
root = pathlib.Path(__file__).resolve().parent.parent
src = (root / 'index.html').read_text(encoding='utf-8')
out, n = re.subn(r"\['lib/[^']+', ", "[", src)
assert n == 3, f'oczekiwano 3 bibliotek, znaleziono {n}'
(root / 'google' / 'Index.html').write_text(out, encoding='utf-8')
print('google/Index.html gotowy:', len(out.encode('utf-8')) // 1024, 'KB')
