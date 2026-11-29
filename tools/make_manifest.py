#!/usr/bin/env python3
"""Regenerează game/manifest.json (cale -> sha256). Aplicația Android compară acest
fișier cu versiunea locală la fiecare pornire și descarcă doar fișierele modificate.
Rulează-l înainte de fiecare commit care atinge game/ (workflow-ul manifest.yml o face și el)."""
import hashlib, json, os, sys, time

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'game')
MAN = os.path.join(ROOT, 'manifest.json')


def sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def main():
    files = {}
    for base, _, names in os.walk(ROOT):
        for n in sorted(names):
            p = os.path.join(base, n)
            rel = os.path.relpath(p, ROOT).replace(os.sep, '/')
            if rel == 'manifest.json' or n.startswith('.'):
                continue
            files[rel] = sha256(p)
    files = dict(sorted(files.items()))
    old = {}
    if os.path.exists(MAN):
        with open(MAN, encoding='utf-8') as f:
            old = json.load(f)
    if old.get('files') == files:
        print('manifest neschimbat (versiunea %s, %d fișiere)' % (old.get('version'), len(files)))
        return 0
    man = {'version': int(time.time()), 'files': files}
    with open(MAN, 'w', encoding='utf-8') as f:
        json.dump(man, f, indent=0, separators=(',', ':'))
        f.write('\n')
    print('manifest nou: versiunea %d, %d fișiere' % (man['version'], len(files)))
    return 0


if __name__ == '__main__':
    sys.exit(main())
