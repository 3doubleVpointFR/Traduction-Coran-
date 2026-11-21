#!/usr/bin/env python3
"""Compter les passages d'un transmetteur dans les six grands recueils (+ le Muwatta').

Usage :
  python3 compter_passages.py "الأزرق بن قيس"                 # nombre de passages par recueil
  python3 compter_passages.py "الأزرق بن قيس" --montrer       # + la liste des passages (numéro et extrait)
  python3 compter_passages.py "الأزرق بن قيس" --meme "عنان"   # signale les passages qui contiennent aussi un mot
                                                              # du hadith de la fiche (à retirer du décompte)

Règle de Clara : on compte les AUTRES passages, sans le hadith de la fiche.
Toujours relire la liste : un nom peut appartenir à deux hommes (homonymes) ; un passage peut
seulement citer l'homme pour le même hadith (« تابعه … ») : il ne compte pas comme un autre hadith.
Textes : jeu de données fawazahmed0/hadith-api (arabe). ATTENTION : Muslim n'y a pas la
numérotation de Fu'âd 'Abd al-Bâqî (celle du carnet) ; les autres recueils, si.
"""
import json, os, re, sys, urllib.request
CACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '.cache')
BOOKS = ['bukhari', 'muslim', 'abudawud', 'tirmidhi', 'nasai', 'ibnmajah', 'malik']
URL = 'https://raw.githubusercontent.com/fawazahmed0/hadith-api/1/editions/ara-{}.min.json'

def norm(s):
    s = re.sub(r'[ً-ْٰـ]', '', s)          # voyelles et tatwîl
    s = re.sub(r'[إأآ]', 'ا', s).replace('ى', 'ي').replace('ة', 'ه')
    return re.sub(r'\s+', ' ', s)

def load():
    os.makedirs(CACHE, exist_ok=True)
    data = {}
    for b in BOOKS:
        p = os.path.join(CACHE, b + '.json')
        if not os.path.exists(p):
            urllib.request.urlretrieve(URL.format(b), p)
        d = json.load(open(p, encoding='utf-8'))
        data[b] = [(h.get('hadithnumber'), h.get('text', ''), norm(h.get('text', ''))) for h in d['hadiths']]
    return data

def main():
    args = sys.argv[1:]
    if not args:
        print(__doc__); return
    nom = args[0]; montrer = '--montrer' in args
    meme = args[args.index('--meme') + 1] if '--meme' in args else None
    rx = re.compile(norm(nom)); rm = re.compile(norm(meme)) if meme else None
    data = load(); total = 0
    for b, items in data.items():
        hits = [(n, t, nt) for n, t, nt in items if rx.search(nt)]
        total += len(hits)
        if hits: print(f'{b}: {len(hits)}')
        if montrer:
            for n, t, nt in hits:
                i = rx.search(nt).start()
                flag = '  ← même hadith ?' if rm and rm.search(nt) else ''
                print(f'   {b} {n} | {nt[max(0, i-40):i+90]}{flag}')
    print('TOTAL', total)

if __name__ == '__main__':
    main()
