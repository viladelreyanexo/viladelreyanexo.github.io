# Gera c/index.html (versão para corretores) a partir de index.html.
# Rode depois de qualquer mudança na página principal:  python3 gerar-versao-corretores.py
import re, pathlib
d = pathlib.Path(__file__).parent
s = (d / 'index.html').read_text(encoding='utf-8')
s = s.replace('<!--MODO-->', '<base href="../">\n<meta name="robots" content="noindex">')
s = re.sub(r'<!--PIXEL-->.*?<!--/PIXEL-->\n', '', s, flags=re.S)
s = s.replace('<body data-modo="captador">', '<body data-modo="corretor">')
s = re.sub(r'<!--FOTO-->.*?<!--/FOTO-->\n?', '', s, flags=re.S)
# Remove nome, WhatsApp e CRECI do captador do código-fonte da versão dos corretores
s = re.sub(r"meuWhatsApp: '[^']*'", "meuWhatsApp: ''", s)
s = re.sub(r"meuNome: '[^']*'", "meuNome: ''", s)
s = re.sub(r"meuCreci: '[^']*'", "meuCreci: ''", s)
s = re.sub(r'(<b id="ct-nome">)[^<]*(</b>)', r'\1Corretor parceiro\2', s)
s = re.sub(r'(<span id="ct-info">)[^<]*(</span>)', r'\1Pitchon Imóveis\2', s)
for proibido in ('997379436', 'Rafael', 'Campos', '61538', 'rafael.jpg'):
    assert proibido not in s, 'dado do captador ficou na versão corretores: ' + proibido
(d / 'c' / 'index.html').write_text(s, encoding='utf-8')
print('ok: c/index.html gerado')
