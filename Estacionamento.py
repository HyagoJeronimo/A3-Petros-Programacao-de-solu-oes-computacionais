from datetime import datetime

VAGAS = {}

def criar_vagas():
    """Inicializa todas as vagas do estacionamento."""
    # Vagas PCD
    for i in range(1, 5):
        vid = f"PCD-{i:02d}"
        VAGAS[vid] = {"tipo": "PCD", "ocupada": False, "placa": None, "nome": None, "entrada": None}

    # Vagas Professores
    for i in range(1, 7):
        vid = f"PRF-{i:02d}"
        VAGAS[vid] = {"tipo": "Professor", "ocupada": False, "placa": None, "nome": None, "entrada": None}

    # Vagas Comuns — Setor A
    for i in range(1, 9):
        vid = f"A-{i:02d}"
        VAGAS[vid] = {"tipo": "Comum", "ocupada": False, "placa": None, "nome": None, "entrada": None}

    # Vagas Comuns — Setor B
    for i in range(1, 9):
        vid = f"B-{i:02d}"
        VAGAS[vid] = {"tipo": "Comum", "ocupada": False, "placa": None, "nome": None, "entrada": None}

    # Vagas Comuns — Setor C
    for i in range(1, 7):
        vid = f"C-{i:02d}"
        VAGAS[vid] = {"tipo": "Comum", "ocupada": False, "placa": None, "nome": None, "entrada": None}

LINHA = "─" * 60

def cabecalho(titulo: str):
    print(f"\n{LINHA}")
    print(f"  {titulo}")
    print(LINHA)

def resumo_vagas():
    total   = len(VAGAS)
    ocupadas = sum(1 for v in VAGAS.values() if v["ocupada"])
    livres   = total - ocupadas
    pcd_l    = sum(1 for k, v in VAGAS.items() if k.startswith("PCD") and not v["ocupada"])
    prof_l   = sum(1 for k, v in VAGAS.items() if k.startswith("PRF") and not v["ocupada"])
    print(f"\n  Total: {total}  |  Livres: {livres}  |  Ocupadas: {ocupadas}")
    print(f"  PCD livres: {pcd_l}  |  Professores livres: {prof_l}")

def exibir_vagas(filtro: str = "todas"):
    """
    Exibe vagas formatadas em blocos por setor.
    filtro: 'todas' | 'livres' | 'ocupadas' | 'pcd' | 'professores'
    """
    secoes = {
        "PCD":        [k for k in VAGAS if k.startswith("PCD")],
        "Professores":[k for k in VAGAS if k.startswith("PRF")],
        "Setor A":    [k for k in VAGAS if k.startswith("A-")],
        "Setor B":    [k for k in VAGAS if k.startswith("B-")],
        "Setor C":    [k for k in VAGAS if k.startswith("C-")],
    }

    mapa_filtro = {
        "livres":      lambda k: not VAGAS[k]["ocupada"],
        "ocupadas":    lambda k: VAGAS[k]["ocupada"],
        "pcd":         lambda k: k.startswith("PCD"),
        "professores": lambda k: k.startswith("PRF"),
        "todas":       lambda k: True,
    }
    fn = mapa_filtro.get(filtro.lower(), mapa_filtro["todas"])

    for secao, ids in secoes.items():
        ids_filtrados = [i for i in ids if fn(i)]
        if not ids_filtrados:
            continue
        print(f"\n  [{secao}]")
        for vid in ids_filtrados:
            v = VAGAS[vid]
            if v["ocupada"]:
                entrada_str = v["entrada"].strftime("%H:%M") if v["entrada"] else "--:--"
                nome_str    = f" — {v['nome']}" if v["nome"] else ""
                print(f"    {vid:8s}  [OCUPADA]  {v['placa']:8s}{nome_str}  (entrada: {entrada_str})")
            else:
                print(f"    {vid:8s}  [ LIVRE ]")

def placa_ja_estacionada(placa: str):
    """Retorna o ID da vaga se a placa já estiver estacionada."""
    for vid, v in VAGAS.items():
        if v["ocupada"] and v["placa"] == placa.upper():
            return vid
    return None

def locar_vaga(vaga_id: str, placa: str, nome: str = ""):
    """Ocupa uma vaga com os dados do veículo."""
    vaga_id = vaga_id.upper()
    placa   = placa.upper()

    if vaga_id not in VAGAS:
        print(f"  ✗ Vaga '{vaga_id}' não encontrada.")
        return False

    if VAGAS[vaga_id]["ocupada"]:
        print(f"  ✗ Vaga {vaga_id} já está ocupada (placa: {VAGAS[vaga_id]['placa']}).")
        return False

    dup = placa_ja_estacionada(placa)
    if dup:
        print(f"  ✗ Placa {placa} já está registrada na vaga {dup}.")
        return False

    VAGAS[vaga_id]["ocupada"] = True
    VAGAS[vaga_id]["placa"]   = placa
    VAGAS[vaga_id]["nome"]    = nome if nome else None
    VAGAS[vaga_id]["entrada"] = datetime.now()
    tipo = VAGAS[vaga_id]["tipo"]
    print(f"  ✓ Vaga {vaga_id} ({tipo}) locada para {placa}" + (f" — {nome}" if nome else "") + ".")
    return True

def liberar_vaga(vaga_id: str):
    """Libera uma vaga ocupada."""
    vaga_id = vaga_id.upper()

    if vaga_id not in VAGAS:
        print(f"  ✗ Vaga '{vaga_id}' não encontrada.")
        return False

    v = VAGAS[vaga_id]
    if not v["ocupada"]:
        print(f"  ✗ Vaga {vaga_id} já está livre.")
        return False

    placa   = v["placa"]
    entrada = v["entrada"]
    duracao = datetime.now() - entrada if entrada else None

    VAGAS[vaga_id].update({"ocupada": False, "placa": None, "nome": None, "entrada": None})

    dur_str = ""
    if duracao:
        minutos = int(duracao.total_seconds() // 60)
        h, m    = divmod(minutos, 60)
        dur_str = f"  Permanência: {h}h{m:02d}min"

    print(f"  ✓ Vaga {vaga_id} liberada (placa {placa}).{dur_str}")
    return True

def liberar_por_placa(placa: str):
    """Localiza e libera a vaga pela placa do veículo."""
    vid = placa_ja_estacionada(placa.upper())
    if not vid:
        print(f"  ✗ Placa {placa.upper()} não encontrada no estacionamento.")
        return False
    return liberar_vaga(vid)

def buscar_placa(placa: str):
    """Exibe informações sobre onde um veículo está estacionado."""
    vid = placa_ja_estacionada(placa.upper())
    if not vid:
        print(f"  Placa {placa.upper()} não está estacionada.")
        return
    v = VAGAS[vid]
    entrada_str = v["entrada"].strftime("%d/%m/%Y %H:%M") if v["entrada"] else "—"
    nome_str    = v["nome"] if v["nome"] else "—"
    print(f"\n  Placa  : {v['placa']}")
    print(f"  Vaga   : {vid}  ({v['tipo']})")
    print(f"  Nome   : {nome_str}")
    print(f"  Entrada: {entrada_str}")

def menu():
    cabecalho("ESTACIONAMENTO — FACULDADE")
    print("""
  1. Ver todas as vagas
  2. Filtrar vagas (livres / ocupadas / PCD / professores)
  3. Locar uma vaga
  4. Liberar uma vaga
  5. Liberar por placa
  6. Buscar por placa
  0. Sair
""")
    return input("  Opção: ").strip()

def submenu_filtro():
    print("""
  Filtrar por:
    1. Todas
    2. Livres
    3. Ocupadas
    4. PCD
    5. Professores
""")
    op = input("  Opção: ").strip()
    mapa = {"1": "todas", "2": "livres", "3": "ocupadas", "4": "pcd", "5": "professores"}
    return mapa.get(op, "todas")

def run():
    criar_vagas()
    while True:
        op = menu()

        if op == "1":
            cabecalho("TODAS AS VAGAS")
            resumo_vagas()
            exibir_vagas("todas")

        elif op == "2":
            filtro = submenu_filtro()
            cabecalho(f"VAGAS — {filtro.upper()}")
            exibir_vagas(filtro)

        elif op == "3":
            cabecalho("LOCAR VAGA")
            resumo_vagas()
            exibir_vagas("livres")

            print()
            vaga  = input("  ID da vaga (ex: A-01, PCD-01): ").strip()
            placa = input("  Placa do veículo (ex: ABC-1234): ").strip()
            nome  = input("  Nome do proprietário (opcional): ").strip()
            locar_vaga(vaga, placa, nome)

        elif op == "4":
            cabecalho("LIBERAR VAGA")
            exibir_vagas("ocupadas")
            print()
            vaga = input("  ID da vaga a liberar: ").strip()
            liberar_vaga(vaga)

        elif op == "5":
            cabecalho("LIBERAR POR PLACA")
            placa = input("  Placa do veículo: ").strip()
            liberar_por_placa(placa)

        elif op == "6":
            cabecalho("BUSCAR PLACA")
            placa = input("  Placa do veículo: ").strip()
            buscar_placa(placa)

        elif op == "0":
            print("\n  Encerrando o sistema. Até logo!\n")
            break

        else:
            print("  Opção inválida. Tente novamente.")

        input("\n  [Enter para continuar]")


if __name__ == "__main__":
    run()
