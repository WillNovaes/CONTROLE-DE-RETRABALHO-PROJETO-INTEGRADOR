
#Controle de Lotes Para Retrabalho

# Estrutura de dados
estoque = []  # lista com dicionários: {"produto": "010", "lote": "0001", "quantidade": 10}
ultimo_lote = 0  # Contador de lotes

# Produtos que sempre irão virar descarte após apontamento
produtos_automaticos = ["010", "011", "018"]

# Função: Apontamento + "transferência automatica" ==========================================================================================

def apontar_retrabalho():
    global ultimo_lote
    produto = input("DIGITE O CÓDIGO DO PRODUTO: ").strip()
    quantidade = int(input("DIGITE A QUANTIDADE (unidades): "))

    # Se o produto for automático, já manda pro lote "descarte"
    if produto in produtos_automaticos:
        lote_descarte = next(
            (item for item in estoque if item["produto"] == produto and item["lote"] == "DESCARTE"),
            None
        )
        if lote_descarte:
            lote_descarte["quantidade"] += quantidade
        else:
            estoque.append({
                "produto": produto,
                "lote": "DESCARTE",
                "quantidade": quantidade
            })
        print(f"♻️ Produto {produto} enviado automaticamente ao lote DESCARTE ({quantidade} un).")

    else:
        # gera um novo lote numérico caso não esteja no automatico
        ultimo_lote += 1
        lote = str(ultimo_lote).zfill(4)
        estoque.append({
            "produto": produto,
            "lote": lote,
            "quantidade": quantidade
        })
        print(f"✅ APONTAMENTO REGISTRADO COM SUCESSO: Produto {produto} - Lote {lote} - {quantidade} un")

# Função: Transferencia para descarte manual ================================================================================================

def transferir_para_descarte():
    produto = input("DIGITE O PRODUTO A SER TRANSFERIDO: ").strip()

    total_a_transferir = sum(
        item["quantidade"] for item in estoque
        if item["produto"] == produto and item["lote"] != "DESCARTE"
    )

    if total_a_transferir == 0:
        print("⚠️ Nenhum lote disponível para descarte (ou já está no descarte).")
        return

    # Zera os lotes normais
    for item in estoque:
        if item["produto"] == produto and item["lote"] != "DESCARTE":
            item["quantidade"] = 0

    # Soma no lote descarte
    lote_descarte = next(
        (item for item in estoque if item["produto"] == produto and item["lote"] == "DESCARTE"),
        None
    )

    if lote_descarte:
        lote_descarte["quantidade"] += total_a_transferir
    else:
        estoque.append({
            "produto": produto,
            "lote": "DESCARTE",
            "quantidade": total_a_transferir
        })

    print(f"♻️ {total_a_transferir} unidades do produto {produto} foram transferidas para o lote DESCARTE.")

# Função: Mostrar estoque acumulado ==========================================================================================================

def mostrar_estoque():
    print("\n=== ESTOQUE ATUAL ===")
    for item in estoque:
        if item["quantidade"] > 0:
            print(f"Produto {item['produto']} - Lote: {item['lote']} - {item['quantidade']} un")
    print("======================\n")

# Função: Listar produtos automáticos========================================================================================================

def listar_produtos_automaticos():
    print("\n=== PRODUTOS AUTOMÁTICOS (Descartes Diretos) ===")
    if not produtos_automaticos:
        print("Nenhum produto automático configurado.")
    else:
        for i, codigo in enumerate(produtos_automaticos, start=1):
            print(f"{i}. Produto {codigo}")
    print("===============================================\n")

# Menu principal para o cliente==============================================================================================================

while True:
    print("=====================================")
    print(" SISTEMA DE RETRABALHO - EMBUTIDOS")
    print("=====================================")
    print("1 - Apontar retrabalho")
    print("2 - Transferir para descarte")
    print("3 - Mostrar estoque acumulado")
    print("4 - Listar produtos automáticos")
    print("5 - Fechar o sistema")
    print("======================================")

    opcao = input("Escolha uma opção: ").strip()

    if opcao == "1":
        apontar_retrabalho()
    elif opcao == "2":
        transferir_para_descarte()
    elif opcao == "3":
        mostrar_estoque()
    elif opcao == "4":
        listar_produtos_automaticos()
    elif opcao == "5":
        print("Encerrando o sistema... ✅")
        break
    else:
        print("⚠️ Opção inválida! Tente novamente.")
