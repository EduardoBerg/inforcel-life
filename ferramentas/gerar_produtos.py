import json, re, unicodedata

SAIDA = r"D:\PROJETOS CLAUDE\SiteCelulares\produtos.json"
# data do ENVIO das tabelas pelo usuário (não a data escrita nelas)
DATA = "28/11/2026"
# tablets: a última tabela é de 04/11/2026 (não veio tabela nova em 28/11)
DATA_TABLETS = "04/11/2026"
# acréscimo sobre o preço do fornecedor, pedido pelo usuário em 28/11/2026
# (os preços abaixo são os da tabela; o site mostra preço + acréscimo)
MARGEM_IPHONE = 380
MARGEM_ANDROID = 220
MARGEM_TABLET = 0  # tablets ficaram de fora do pedido de acréscimo
produtos = []


def slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def g(cond, modelo, mem, variantes, notas=(), bateria="", eua=False,
      marca="Apple", ram="", nfc=False, tabela=DATA, tipo="celular",
      tela="", descricao="", acessorio=False, margem=0):
    """variantes: lista de (preco, [cores]) ou (preco, [cores], destaque)"""
    for v in variantes:
        preco, cores = round(v[0] + margem, 2), v[1]
        destaque = len(v) > 2 and v[2]
        base = f"{marca}-{modelo}-{mem}-{ram}-{'nfc' if nfc else ''}-{cond}-{'-'.join(cores)}"
        extra = []
        if marca == "Apple" and cond == "Novo":
            extra.append("Lacrado")
        p = {
            "id": slug(base),
            "marca": marca,
            "modelo": modelo,
            "memoria": mem,
            "ram": ram,
            "nfc": nfc,
            "cores": cores,
            "condicao": cond,
            "bateria": bateria,
            "preco": preco,
            "foto": "",
            "disponivel": True,
            "destaque": bool(destaque),
            "tabela": tabela,
            "notas": extra + (["Versão EUA"] if eua else []) + list(notas),
        }
        # tablets e acessórios ficam numa categoria só deles (config.json → filtro.tipo)
        if tipo != "celular":
            p["tipo"] = tipo
        if tela:
            p["tela"] = tela
        if descricao:
            p["descricao"] = descricao
        if acessorio:
            p["acessorio"] = True
        produtos.append(p)


CPO = "CPO"
CAIXA = "Não ativado / caixa aberta"
ANATEL = "Anatel"
GA = "Garantia Apple"


def lac(modelo, mem, variantes, notas=()):
    """iPhone lacrado: todos com garantia Apple."""
    g("Novo", modelo, mem, variantes, [GA] + list(notas), margem=MARGEM_IPHONE)


def semi(modelo, mem, variantes, bateria="a consultar"):
    """iPhone seminovo versão EUA; a tabela de 27/11 manda consultar a bateria."""
    g("Seminovo", modelo, mem, variantes, [], bateria, True, margem=MARGEM_IPHONE)


def an(marca, modelo, mem, ram, nfc, variantes, notas=()):
    """Android. Condição não informada na tabela: Novo."""
    g("Novo", modelo, mem, variantes, notas, marca=marca, ram=ram, nfc=nfc, margem=MARGEM_ANDROID)


def tab(marca, modelo, tela, mem, ram, variantes, notas=()):
    """Tablet. Condição não informada na tabela: Novo."""
    g("Novo", modelo, mem, variantes, notas, marca=marca, ram=ram, tipo="tablet", tela=tela,
      tabela=DATA_TABLETS, margem=MARGEM_TABLET)


# ----------------------------- LACRADOS (tabela de 27/11, todos com garantia Apple) -----------------------------
lac("iPhone Duo", "512 GB", [(16199.99, ["Branco", "Preto"])])
lac("iPhone Duo", "256 GB", [(14999.99, ["Preto"]), (15099.99, ["Branco"])])
lac("iPhone 18 Pro Max", "1 TB", [(13499.99, ["Bordô"])])
lac("iPhone 18 Pro Max", "512 GB", [(10599.99, ["Bordô", "Preto", "Azul"])])
lac("iPhone 18 Pro Max", "256 GB", [(8899.99, ["Silver", "Preto"]), (8999.99, ["Azul"]), (9099.99, ["Bordô"])])
lac("iPhone 18 Pro", "256 GB", [(8349.99, ["Azul", "Bordô", "Preto", "Silver"])])
lac("iPhone 17 Pro Max", "512 GB", [(8749.99, ["Laranja", "Azul"]), (9299.99, ["Silver"])])
lac("iPhone 17 Pro Max", "256 GB", [(7699.99, ["Laranja"]), (7749.99, ["Azul"]), (8099.99, ["Silver"])])
lac("iPhone 17 Pro", "512 GB", [(8699.99, ["Silver"])])
lac("iPhone 17", "256 GB", [(5599.99, ["Branco", "Lavanda", "Preto", "Azul"])])
lac("iPhone 17e", "256 GB", [(3999.99, ["Preto"])])
lac("iPhone 17 Air", "256 GB", [(5549.99, ["Gold"])])
lac("iPhone 16 Pro Max", "256 GB", [(6749.99, ["Desert"]), (6649.99, ["Preto"])])
lac("iPhone 16", "128 GB", [(4699.99, ["Azul", "Branco", "Preto", "Rosa"])])
lac("iPhone 16e", "256 GB", [(3399.99, ["Branco"])])
lac("iPhone 15 Pro Max", "512 GB", [(6199.99, ["Natural"])])
lac("iPhone 15 Pro Max", "256 GB", [(5649.99, ["Natural", "Preto"])], [CPO])
lac("iPhone 15 Pro", "1 TB", [(6299.99, ["Preto"])], [CAIXA, ANATEL])
lac("iPhone 15", "128 GB", [(3899.99, ["Preto"]), (3949.99, ["Azul"])])
lac("iPhone 15", "128 GB", [(3699.99, ["Preto"])], [CAIXA, ANATEL])
lac("iPhone 14", "128 GB", [(3549.99, ["Preto"])])
lac("iPhone 14", "128 GB", [(3449.99, ["Branco"])], [CPO])
lac("iPhone 13", "256 GB", [(3199.99, ["Preto"])], [CPO])

# ----------------------------- SEMINOVOS (tabela de 27/11, versão EUA) -----------------------------
semi("iPhone 17 Pro Max", "256 GB", [(7249.99, ["Azul", "Laranja"]), (7449.99, ["Silver"])])
semi("iPhone 17", "256 GB", [(5299.99, ["Preto", "Branco"])])
semi("iPhone 17 Air", "256 GB", [(4399.99, ["Branco"])])
semi("iPhone 16 Pro Max", "1 TB", [(5999.99, ["Desert"])])
semi("iPhone 16 Pro Max", "512 GB", [(5899.99, ["Desert", "Natural"])])
semi("iPhone 16 Pro Max", "256 GB", [(5099.99, ["Desert", "Natural", "Preto"])])
semi("iPhone 16 Pro", "128 GB", [(4349.99, ["Desert"])])
semi("iPhone 16 Plus", "128 GB", [(4249.99, ["Branco", "Preto"])])
semi("iPhone 16", "128 GB", [(3749.99, ["Preto", "Azul"]), (3949.99, ["Rosa", "Branco"])])
semi("iPhone 15 Pro Max", "1 TB", [(4499.99, ["Azul"])])
semi("iPhone 15 Pro Max", "512 GB", [(4399.99, ["Natural"])])
semi("iPhone 15 Pro Max", "256 GB", [(4299.99, ["Natural", "Branco", "Azul", "Preto"])])
semi("iPhone 15 Pro", "256 GB", [(3649.99, ["Azul", "Natural", "Branco"])])
semi("iPhone 15 Pro", "128 GB", [(3499.99, ["Natural", "Branco", "Preto", "Azul"])])
semi("iPhone 15 Plus", "128 GB", [(2999.99, ["Rosa", "Azul"])])
semi("iPhone 15", "256 GB", [(3099.99, ["Rosa"])])
semi("iPhone 15", "128 GB", [(2699.99, ["Rosa", "Azul", "Preto"])])
semi("iPhone 14 Pro Max", "256 GB", [(3649.99, ["Roxo", "Preto", "Gold", "Branco"])])
semi("iPhone 14 Pro Max", "128 GB", [(3299.99, ["Roxo", "Preto"]), (3349.99, ["Gold"])])
semi("iPhone 14 Pro", "256 GB", [(3099.99, ["Roxo"])])
semi("iPhone 14 Pro", "128 GB", [(2999.99, ["Roxo", "Preto", "Gold", "Branco"])])
semi("iPhone 14 Plus", "128 GB", [(2399.99, ["Azul", "Preto", "Branco", "Lilás"])])
semi("iPhone 14", "256 GB", [(2449.99, ["Azul", "Lilás"])])
semi("iPhone 14", "128 GB", [(2149.99, ["Branco", "Preto", "Azul", "Lilás"])])
semi("iPhone 13 Pro Max", "128 GB", [(2799.99, ["Azul"])])
semi("iPhone 13 Pro", "256 GB", [(2649.99, ["Gold", "Azul"])])
semi("iPhone 13 Pro", "128 GB", [(2499.99, ["Azul", "Gold", "Branco", "Preto"])])
semi("iPhone 13", "256 GB", [(2249.99, ["Branco", "Rosa", "Preto"])])
semi("iPhone 13", "128 GB", [(1949.99, ["Branco", "Rosa"]), (1899.99, ["Preto"])])
semi("iPhone 12 Pro Max", "128 GB", [(2299.99, ["Azul"])])
semi("iPhone 12 Pro", "256 GB", [(2049.99, ["Gold", "Preto"])])
semi("iPhone 12 Pro", "128 GB", [(1949.99, ["Gold", "Azul"])])
semi("iPhone 12", "128 GB", [(1599.99, ["Lilás", "Azul", "Preto"])])

# ----------------------------- ANDROID (tabelas de 24/11) -----------------------------
H = True  # destaque (⭐ na tabela de 24/11; antes era 🔥). O ⬆️ (preço subiu) não vai para o site.
# Honor / Hotwav / Poco
an("Honor", "Honor X5c Plus", "256 GB", "4 GB", True, [(980, ["Preto"])])
an("Hotwav", "Hotwav A17 Pro Max", "128 GB", "4 GB", False, [(890, ["Laranja", "Prata", "Preto"])])
an("Hotwav", "Hotwav A18 Pro Max", "128 GB", "6 GB", True,
   [(1180, ["Laranja", "Cinza"]), (1180, ["Branco"], H), (1220, ["Bordô"], H)])
an("Poco", "Poco C71", "64 GB", "3 GB", False, [(910, ["Preto"])])
an("Poco", "Poco C71", "128 GB", "4 GB", False, [(1080, ["Azul", "Dourado", "Preto"])])
an("Poco", "Poco C81 Pro", "128 GB", "4 GB", False, [(1115, ["Dourado", "Preto", "Verde"])])
an("Poco", "Poco C81 Pro", "256 GB", "4 GB", False, [(1310, ["Dourado", "Preto", "Verde"])])
an("Poco", "Poco C85", "128 GB", "6 GB", True, [(1255, ["Preto", "Roxo", "Verde"])])
an("Poco", "Poco C85", "256 GB", "8 GB", True, [(1490, ["Preto", "Roxo"]), (1490, ["Verde"], H)])
an("Poco", "Poco M8 5G", "256 GB", "8 GB", True, [(1900, ["Prata"], H)])
an("Poco", "Poco M8 5G", "512 GB", "12 GB", False, [(1990, ["Preto", "Prata"], H), (1990, ["Verde"])])
an("Poco", "Poco M8 Pro 5G", "512 GB", "12 GB", False, [(2550, ["Preto"])])
an("Poco", "Poco X8 5G", "256 GB", "8 GB", True, [(2390, ["Branco", "Preto"], H), (2390, ["Laranja"])])
an("Poco", "Poco X8 5G", "256 GB", "12 GB", True, [(2550, ["Branco", "Preto"])])
an("Poco", "Poco X8 Pro 5G", "256 GB", "8 GB", True, [(3190, ["Verde", "Branco", "Preto", "Amarelo"])])
an("Poco", "Poco X8 Pro 5G", "512 GB", "8 GB", True, [(3360, ["Branco", "Verde", "Preto"])])
an("Poco", "Poco X8 Pro 5G", "512 GB", "12 GB", True, [(3600, ["Amarelo", "Verde", "Branco", "Preto"])])
an("Poco", "Poco X8 Pro Max 5G", "256 GB", "12 GB", True, [(3770, ["Azul", "Preto"])])
an("Poco", "Poco X8 Pro Max 5G", "512 GB", "12 GB", True, [(4240, ["Laranja", "Preto"])])

# Realme
R = "Realme"
an(R, "Realme Note 60x", "128 GB", "4 GB", False, [(1075, ["Preto", "Verde"])])
an(R, "Realme Note 70", "128 GB", "4 GB", False, [(1140, ["Dourado", "Preto"])])
an(R, "Realme Note 70", "256 GB", "4 GB", False, [(1350, ["Dourado"])])
an(R, "Realme Note 70", "256 GB", "8 GB", False, [(1420, ["Dourado", "Preto"])])
an(R, "Realme Note 80", "128 GB", "4 GB", False, [(1190, ["Azul", "Preto"])])
an(R, "Realme C100i", "128 GB", "4 GB", False, [(1280, ["Cinza", "Roxo"])])
an(R, "Realme C100i", "256 GB", "4 GB", False, [(1430, ["Cinza", "Roxo"])])
an(R, "Realme C100x", "128 GB", "4 GB", False, [(1380, ["Azul", "Dourado"])])
an(R, "Realme C100x", "256 GB", "8 GB", False, [(1750, ["Azul", "Dourado"])])
an(R, "Realme C71", "128 GB", "4 GB", True, [(1250, ["Branco", "Verde"])])
an(R, "Realme C71 5G", "128 GB", "6 GB", True, [(1350, ["Verde", "Preto"])])
an(R, "Realme C71 5G", "256 GB", "8 GB", True, [(1430, ["Preto"], H)])
an(R, "Realme C73", "128 GB", "4 GB", False, [(1160, ["Verde"])])
an(R, "Realme C73", "256 GB", "8 GB", False, [(1280, ["Verde"]), (1280, ["Roxo"], H)])
an(R, "Realme C75 5G", "256 GB", "8 GB", False, [(1590, ["Dourado", "Preto"])])
an(R, "Realme C85", "128 GB", "6 GB", False, [(1590, ["Azul", "Preto"], H)])
an(R, "Realme C85", "256 GB", "8 GB", True, [(1850, ["Azul", "Preto"])])
an(R, "Realme C85 5G", "256 GB", "8 GB", True, [(1960, ["Roxo", "Verde"])])
an(R, "Realme C85 Pro", "256 GB", "8 GB", True, [(1975, ["Roxo", "Verde"])])
an(R, "Realme P4 Lite", "256 GB", "4 GB", True, [(1350, ["Cinza"])])
an(R, "Realme P4 Power 5G", "512 GB", "12 GB", True, [(3120, ["Laranja", "Prata"])])

# Xiaomi / Redmi (a tabela de 24/11 não traz mais Tecno)
X, RD = "Xiaomi", "Redmi"
an(RD, "Redmi A5", "128 GB", "4 GB", False, [(990, ["Dourado", "Preto"])])
an(RD, "Redmi A7 Pro", "64 GB", "4 GB", False, [(915, ["Azul", "Preto", "Verde"])])
an(RD, "Redmi A7 Pro", "128 GB", "4 GB", False, [(1100, ["Azul", "Preto"])])
an(RD, "Redmi 15C", "128 GB", "4 GB", False, [(1160, ["Azul", "Verde"]), (1160, ["Preto"], H)])
an(RD, "Redmi 15C", "256 GB", "8 GB", False, [(1390, ["Azul", "Laranja", "Preto", "Verde"])])
an(RD, "Redmi 15", "256 GB", "8 GB", False, [(1540, ["Roxo"])])
an(RD, "Redmi 17", "128 GB", "4 GB", False, [(1370, ["Azul", "Preto", "Roxo"])])
an(RD, "Redmi 17", "128 GB", "4 GB", True, [(1400, ["Verde"])])
an(RD, "Redmi 17", "256 GB", "6 GB", False, [(1740, ["Azul", "Preto", "Roxo"]), (1720, ["Verde"])])
an(RD, "Redmi Note 15 4G", "128 GB", "6 GB", True, [(1610, ["Azul", "Roxo", "Verde"]), (1610, ["Preto"], H)])
an(RD, "Redmi Note 15 4G", "256 GB", "8 GB", False, [(1830, ["Roxo"])])
an(RD, "Redmi Note 15 Pro 4G", "256 GB", "8 GB", False, [(2090, ["Azul", "Preto"])])
an(RD, "Redmi Note 15 Pro 5G", "256 GB", "8 GB", False, [(2510, ["Azul"])])
an(RD, "Redmi Note 15 Pro 5G", "256 GB", "8 GB", True, [(2510, ["Prata", "Preto"])])
an(RD, "Redmi Note 15 Pro 5G", "512 GB", "8 GB", True, [(2590, ["Azul", "Preto", "Roxo"])])
an(RD, "Redmi Note 15 Pro 5G", "512 GB", "12 GB", True, [(3000, ["Preto"])])
an(RD, "Redmi Note 15 Pro+ 5G", "256 GB", "8 GB", True, [(2700, ["Azul", "Preto"])])
an(RD, "Redmi Note 15 Pro+ 5G", "512 GB", "12 GB", True, [(3110, ["Preto"])])
an(RD, "Redmi Note 17 4G", "256 GB", "8 GB", False, [(1860, ["Azul", "Preto", "Roxo"])])
an(RD, "Redmi Note 17 5G", "128 GB", "6 GB", False, [(1850, ["Preto", "Roxo", "Verde"])])
an(RD, "Redmi Note 17 Pro 5G", "256 GB", "8 GB", False, [(2590, ["Azul", "Laranja", "Preto", "Roxo"])])
an(RD, "Redmi Note 17 Pro Max 5G", "256 GB", "8 GB", False, [(3250, ["Branco", "Preto", "Verde"])])
an(RD, "Redmi Note 17 Pro Max 5G", "512 GB", "8 GB", False, [(3520, ["Branco", "Preto"])])
an(X, "Xiaomi 17T Pro 5G", "512 GB", "12 GB", True, [(5010, ["Preto"])])

# ----------------------------- TABLETS (tabela de 04/11, sem tabela nova) -----------------------------
H4 = True  # 🔥 da tabela de 04/11
SG = "Samsung"
tab(SG, "Galaxy Tab A11", '8,7"', "64 GB", "4 GB", [(1100, ["Cinza", "Preto"], H4)], ["SM-X133"])
tab(SG, "Galaxy Tab A11", '8,7"', "64 GB", "4 GB", [(1260, ["Prata", "Preto"], H4)], ["SM-X135G", "4G"])
tab(SG, "Galaxy Tab A11+", '11"', "256 GB", "8 GB", [(1825, ["Cinza"], H4)], ["SM-X230"])
tab(SG, "Galaxy Tab S10 FE", '10,9"', "128 GB", "8 GB", [(2670, ["Preto"], H4)], ["Caneta inclusa"])
tab("Poco", "Poco Pad X1", '11,2"', "512 GB", "8 GB", [(2310, ["Preto"], H4)])
tab("Poco", "Poco Pad M1", '12,1"', "256 GB", "8 GB", [(1970, ["Azul", "Preto"], H4)])
tab(RD, "Redmi Pad 2", '11"', "128 GB", "4 GB", [(1380, ["Preto"], H4), (1410, ["Verde"], H4), (1460, ["Roxo"], H4)])
tab(RD, "Redmi Pad 2", '11"', "128 GB", "4 GB", [(1430, ["Preto"], H4)], ["Com capa"])
tab(RD, "Redmi Pad 2", '11"', "256 GB", "8 GB", [(1590, ["Verde"], H4), (1595, ["Cinza"], H4), (1680, ["Roxo"], H4)])
tab(RD, "Redmi Pad 2 Pro", '12,1"', "256 GB", "8 GB", [(2020, ["Prata", "Roxo"], H4)])
tab(X, "Xiaomi Pad 7", '11,2"', "256 GB", "8 GB", [(2260, ["Preto"])])
tab(X, "Xiaomi Pad 8", '11,2"', "256 GB", "8 GB", [(2880, ["Preto"])])
tab(X, "Xiaomi Pad 8 Pro", '11,2"', "256 GB", "8 GB", [(3580, ["Preto"])])
# acessório: sem memória nem cor; aparece por último e fica fora do "preço mais baixo"
g("Novo", "Redmi Smart Pen", "", [(540, [], H4)], marca=RD, tipo="tablet",
  descricao="Caneta", acessorio=True, tabela=DATA_TABLETS, margem=MARGEM_TABLET)

# ids unicos
vistos = {}
for p in produtos:
    n = vistos.get(p["id"], 0)
    vistos[p["id"]] = n + 1
    if n:
        p["id"] += f"-{n+1}"

with open(SAIDA, "w", encoding="utf-8") as f:
    json.dump(produtos, f, ensure_ascii=False, indent=1)

from collections import Counter
print(len(produtos), "cartoes")
print(dict(Counter(p["marca"] for p in produtos)))
print(dict(Counter(p.get("tipo", "celular") for p in produtos)))
print("ids duplicados:", len(produtos) - len({p["id"] for p in produtos}))
precos = [p["preco"] for p in produtos]
print("menor:", min(precos), "maior:", max(precos))
