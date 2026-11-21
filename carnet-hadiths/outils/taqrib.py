#!/usr/bin/env python3
"""Chercher un transmetteur dans le Taqrîb at-Tahdhîb d'Ibn Hajar (texte OpenITI).

Usage :
  python3 taqrib.py "الأزرق" "قيس"      # toutes les entrées qui contiennent tous ces mots
Chaque entrée donne : le nom complet, le jugement d'Ibn Hajar (ثقة، صدوق، ضعيف…),
la génération (طبقة), parfois l'année de la mort, et les sigles des recueils (خ م د ت س ق ع…).
"""
import os, re, sys, urllib.request
CACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '.cache')
URL = ('https://raw.githubusercontent.com/OpenITI/0875AH/master/data/0852IbnHajarCasqalani/'
       '0852IbnHajarCasqalani.TaqribTahdhib/0852IbnHajarCasqalani.TaqribTahdhib.Shamela0008609-ara1')

def norm(s):
    s = re.sub(r'[ً-ْٰـ]', '', s)
    s = s.replace('أ', 'ا').replace('إ', 'ا').replace('آ', 'ا').replace('ى', 'ي').replace('ة', 'ه')
    return re.sub(r'\bبن\b', 'ابن', s)

def load():
    os.makedirs(CACHE, exist_ok=True)
    p = os.path.join(CACHE, 'taqrib.txt')
    if not os.path.exists(p):
        urllib.request.urlretrieve(URL, p)
    txt = open(p, encoding='utf-8').read()
    parts = re.split(r'### \| (\d+)-', txt)
    out = []
    for i in range(1, len(parts), 2):
        body = re.sub(r'PageV\d+P\d+|ms\d+', '', parts[i + 1]).replace('~~', ' ').replace('#', ' ')
        body = re.sub(r'\s+', ' ', body).strip()
        out.append((int(parts[i]), body, norm(body)))
    return out

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print(__doc__); sys.exit()
    terms = [norm(t) for t in sys.argv[1:]]
    for n, b, nb in load():
        if all(t in nb for t in terms):
            print(n, '|', b[:500]); print()
