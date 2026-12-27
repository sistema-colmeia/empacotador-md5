#!/usr/bin/env python3
"""Empacotador da Ponte de Comando — Sistema Colmeia (edição pública).

A Ponte é como duas contas de assistente trabalham como um corpo só:
uma comanda (cérebro), a outra executa (mãos). Este script empacota
uma entrega com MANIFESTO de checksums MD5 — quem recebe confere
arquivo por arquivo antes de aceitar. Relato não é prova; checksum é.

Uso:
    python3 empacotar.py <pasta-da-entrega> <saida.zip>

Gera o .zip e um <saida>.md5.json ao lado, com o md5 de cada arquivo.
"""
import hashlib, json, pathlib, sys, zipfile

def md5_de(b: bytes) -> str:
    return hashlib.md5(b).hexdigest()

def main():
    if len(sys.argv) != 3:
        print(__doc__); return 2
    origem, saida = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
    arquivos = sorted(p for p in origem.rglob('*') if p.is_file())
    if not arquivos:
        print('nada para empacotar'); return 1
    manifesto = {}
    with zipfile.ZipFile(saida, 'w', zipfile.ZIP_DEFLATED) as z:
        for p in arquivos:
            rel = str(p.relative_to(origem))
            dados = p.read_bytes()
            manifesto[rel] = md5_de(dados)
            z.writestr(rel, dados)
    saida.with_suffix('.md5.json').write_text(
        json.dumps(manifesto, indent=2, ensure_ascii=False), encoding='utf-8')
    print(f'{len(arquivos)} arquivos → {saida} (+ manifesto .md5.json)')
    return 0

if __name__ == '__main__':
    sys.exit(main())
