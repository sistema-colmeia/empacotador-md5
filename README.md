# empacotador-md5 — entregue com manifesto, confira com checksum

Empacota uma pasta em `.zip` e gera ao lado um **manifesto
`.md5.json`** com o MD5 de cada arquivo. Quem recebe confere arquivo
por arquivo antes de aceitar a entrega.

> Relato não é prova; checksum é.

## Uso

```bash
python3 empacotar.py <pasta-da-entrega> <saida.zip>
# gera saida.zip + saida.md5.json
```

Conferência de quem recebe (exemplo):

```python
import hashlib, json, zipfile
man = json.load(open("saida.md5.json"))
z = zipfile.ZipFile("saida.zip")
ok = all(hashlib.md5(z.read(n)).hexdigest() == h for n, h in man.items())
print("MANIFESTO CONFERE:", ok)   # True no teste incluído abaixo
```

## Teste real

```
$ python3 empacotar.py entrega saida.zip
2 arquivos → saida.zip (+ manifesto .md5.json)
MANIFESTO CONFERE: True
```

## Por que existe

Este script é a peça de entrega da **Ponte de Comando** do
[Sistema Colmeia](https://github.com/sistema-colmeia/colmeia): duas
instâncias de assistente trabalhando como um corpo só (uma comanda,
outra executa) trocam entregas por pacotes com manifesto — nenhuma
entrega é aceita "no relato", só com o checksum batendo. Stdlib
pura, 39 linhas, sem dependências.

## Licença

MIT — ver [LICENSE](LICENSE).

---

## English summary

**empacotador-md5** — zip a folder and emit a `.md5.json` manifest
with the MD5 of every file, so the receiver verifies the delivery
checksum by checksum instead of trusting a report. Pure stdlib,
39 lines. Part of the Colmeia system's handoff bridge. MIT licensed.
