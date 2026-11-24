#!/usr/bin/env python3
"""Gera Musicas/musicas.json com as faixas de Menu/ e Jogo/. Rode dentro da pasta Musicas."""
import json, os
EXT = ('.mp3', '.ogg', '.oga', '.opus', '.wav', '.m4a', '.aac', '.flac', '.weba', '.webm')
base = os.path.dirname(os.path.abspath(__file__))
out = {}
for pasta in ('Menu', 'Jogo'):
    d = os.path.join(base, pasta)
    out[pasta] = sorted(f for f in os.listdir(d) if f.lower().endswith(EXT)) if os.path.isdir(d) else []
with open(os.path.join(base, 'musicas.json'), 'w', encoding='utf-8') as f:
    json.dump(out, f, ensure_ascii=False, indent=2)
print('musicas.json gerado:', {k: len(v) for k, v in out.items()})
