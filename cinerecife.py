NUMERO_GRUPO = 2
VARIANTE = "0-1"
INTEGRANTES = (
    ("Hugo Gabriel Pereira Paes (líder)", "15411410401"),
    ("Pedro Henrique Ribeiro Nunes", "12627840428"),
    ("Diego Simon de Moraes", "13760202462"),
    ("Gustavo Soares", "12743772425"),   
    ("Nícolas Gomes", "15335890460"),    
)

PRECO_INTEIRA = 30.00
CAPACIDADE = 40
DIA_PROMOCIONAL = "segunda"
DESCONTO_PROMOCIONAL = 20
CLASSIFICACOES_VALIDAS = (0, 10, 12, 14, 16, 18)
ASSENTOS_PREFERENCIAIS = 5
DIAS_SEMANA = ("segunda", "terça", "quarta", "quinta", "sexta", "sábado", "domingo")

filmes = [
    {"codigo": 101, "titulo": "Maré Alta no Capibaribe", "genero": "Drama",
     "classificacao": 12, "duracao": 110, "sessoes": ("14:00", "19:00"),
     "ocupados": {"14:00": set(), "19:00": set()}},
    {"codigo": 102, "titulo": "Robôs do Sertão", "genero": "Ficção científica",
     "classificacao": 10, "duracao": 95, "sessoes": ("15:30", "18:00", "20:30"),
     "ocupados": {"15:30": set(), "18:00": set(), "20:30": set()}},
    {"codigo": 103, "titulo": "O Segredo do Casarão", "genero": "Terror",
     "classificacao": 16, "duracao": 102, "sessoes": ("21:00",),
     "ocupados": {"21:00": set()}},
    {"codigo": 104, "titulo": "Frevo no Pé", "genero": "Comédia",
     "classificacao": 0, "duracao": 88, "sessoes": ("13:00", "16:00"),
     "ocupados": {"13:00": set(), "16:00": set()}},
    {"codigo": 105, "titulo": "O Caranguejo Azul", "genero": "Animação",
     "classificacao": 0, "duracao": 85, "sessoes": ("14:30", "17:00"),
     "ocupados": {"14:30": set(), "17:00": set()}},
]
vendas = []  
produtos = {
    "pipoca": {"nome": "Pipoca média", "preco": 18.00, "estoque": 30},
    "refri": {"nome": "Refrigerante 500 ml", "preco": 9.00, "estoque": 40},
    "agua": {"nome": "Água 500 ml", "preco": 5.00, "estoque": 25},
    "chocolate": {"nome": "Chocolate", "preco": 7.50, "estoque": 20},
}
vendas_bomboniere = [] 

# Funções feitas por Pedro Henrique Ribeiro Nunes
def exibir_menu():
    print("\n===== CINERECIFE =====")
    print("1 - Listar filmes em cartaz")
    print("2 - Cadastrar filme")
    print("3 - Remover filme")
    print("4 - Buscar filmes por gênero")
    print("5 - Vender ingresso")
    print("6 - Cancelar venda")
    print("7 - Relatório da bilheteria")
    print("8 - Bomboniere")
    print("0 - Sair")


def ler_inteiro(mensagem, minimo, maximo):
    valor = input(mensagem).strip()
    while not valor.isdigit() or int(valor) < minimo or int(valor) > maximo:
        print("Valor inválido. Digite um número inteiro entre " + str(minimo) + " e " + str(maximo) + ".")
        valor = input(mensagem).strip()
    return int(valor)


def buscar_filme(filmes, codigo):
    for filme in filmes:
        if filme["codigo"] == codigo:
            return filme
    return None


def validar_idade(idade, classificacao):
    return idade >= classificacao


def calcular_preco(preco_base, tipo="inteira", promocional=False):
    preco = preco_base
    if tipo == "meia":
        preco = preco * 0.5
    if promocional:
        preco = preco * (1 - DESCONTO_PROMOCIONAL / 100)
    return float(preco)


def limpar_terminal():
    print("\n" * 30)


def sair(vendas):
    total_ingressos = len(vendas)
    total_arrecadado = sum([venda["valor"] for venda in vendas])
    print("\n===== RESUMO DO DIA =====")
    print(f"Ingressos vendidos: {total_ingressos}")
    print(f"Total arrecadado: R$ {total_arrecadado:.2f}")
    print("Obrigado por usar o CineRecife. Até logo!")


def listar_filmes(filmes):
    if len(filmes) == 0:
        print("Nenhum filme em cartaz.")
        return
    ordenados = sorted(filmes, key=lambda filme: filme["titulo"].lower())
    for filme in ordenados:
        if filme["classificacao"] == 0:
            classificacao = "Livre"
        else:
            classificacao = str(filme["classificacao"]) + " anos"
        horas = filme["duracao"] // 60
        minutos = filme["duracao"] % 60
        print(f"\n[{filme['codigo']}] {filme['titulo']}")
        print(f"  Gênero: {filme['genero']} | Classificação: {classificacao} | Duração: {horas}h{minutos:02d}min")
        for sessao in filme["sessoes"]:
            livres = CAPACIDADE - len(filme["ocupados"][sessao])
            print(f"  Sessão {sessao}: {livres} assentos livres")


def cadastrar_filme(filmes):
    codigo = ler_inteiro("Digite o código do novo filme: ", 1, 9999)
    while buscar_filme(filmes, codigo) is not None:
        codigo = ler_inteiro("Esse código já existe, digite outro: ", 1, 9999)
    titulo = input("Digite o título do filme: ").strip()
    while titulo == "":
        titulo = input("Digite algum título para o filme: ").strip()
    genero = input("Digite o gênero do filme: ").strip()
    while genero == "":
        genero = input("Digite algum gênero para o filme: ").strip()
    classificacao = ler_inteiro("Digite a classificação indicativa [0, 10, 12, 14, 16 ou 18]: ", 0, 18)
    while classificacao not in CLASSIFICACOES_VALIDAS:
        classificacao = ler_inteiro("Digite uma classificação válida [0, 10, 12, 14, 16 ou 18]: ", 0, 18)
    duracao = ler_inteiro("Digite a duração do filme (de 60 a 240 minutos): ", 60, 240)
    quantidade = ler_inteiro("Quantas sessões o filme terá? (de 1 a 4): ", 1, 4)
    lista_horarios = []
    for i in range(quantidade):
        horario = input("Qual será o horário da sessão " + str(i + 1) + "? ").strip()
        while horario == "" or horario in lista_horarios:
            horario = input("Horário vazio ou repetido, digite outro para a sessão " + str(i + 1) + ": ").strip()
        lista_horarios.append(horario)
    sessoes = tuple(lista_horarios)
    ocupados = {}
    for horario in sessoes:
        ocupados[horario] = set()
    novo = {"codigo": codigo, "titulo": titulo, "genero": genero,
            "classificacao": classificacao, "duracao": duracao,
            "sessoes": sessoes, "ocupados": ocupados}
    filmes.append(novo)
    print("Filme cadastrado.")


# Funções feitas por Diego Simon de Moraes
def remover_filme(filmes, vendas):
    codigo = ler_inteiro("Código do filme a remover: ", 1, 9999)
    filme = buscar_filme(filmes, codigo)

    if filme is None:
        print("Filme não encontrado.")
        return

    for venda in vendas:
        if venda["codigo_filme"] == codigo:
            print("Não foi possível remover esse filme, pois já existem ingressos vendidos para ele.")
            return

    filmes.remove(filme)
    print("Filme removido.")


def filmes_por_genero(filmes, genero):
    resultado = filter(lambda filme: filme["genero"].lower() == genero.lower(), filmes)
    return list(resultado)


# Funções feitas por Nícolas Gomes
def ler_sim_nao(mensagem):
    resposta = input(mensagem).strip().lower()
    while resposta != "s" and resposta != "n":
        print("Digite S ou N.")
        resposta = input(mensagem).strip().lower()
    return resposta == "s"


def ler_tipo_ingresso():
    resposta = input("Tipo do ingresso - (I)nteira ou (M)eia: ").strip().lower()
    while resposta != "i" and resposta != "m":
        print("Digite I para inteira ou M para meia.")
        resposta = input("Tipo do ingresso - (I)nteira ou (M)eia: ").strip().lower()
    if resposta == "i":
        return "inteira"
    return "meia"


def vender_ingresso(filmes, vendas, promocional):
    codigo = ler_inteiro("Código do filme: ", 1, 9999)
    filme = buscar_filme(filmes, codigo)
    if filme is None:
        print("Filme não encontrado.")
        return
    print("Sessões de " + filme["titulo"] + ":")
    for i in range(len(filme["sessoes"])):
        print(f"  {i + 1} - {filme['sessoes'][i]}")
    escolha = ler_inteiro("Escolha a sessão: ", 1, len(filme["sessoes"]))
    sessao = filme["sessoes"][escolha - 1]
    ocupados = filme["ocupados"][sessao]
    if len(ocupados) >= CAPACIDADE:
        print("Sessão lotada.")
        return
    idade = ler_inteiro("Idade do cliente: ", 0, 120)
    if not validar_idade(idade, filme["classificacao"]):
        print("Venda bloqueada: filme para maiores de " + str(filme["classificacao"]) + " anos")
        return
    preferencial = ler_sim_nao("Cliente preferencial (idoso, gestante ou PcD)? (S/N): ")
    livres = [assento for assento in range(1, CAPACIDADE + 1) if assento not in ocupados]
    print("Assentos livres: " + str(livres))
    print("(Assentos de 1 a " + str(ASSENTOS_PREFERENCIAIS) + " são reservados para clientes preferenciais.)")
    assento = ler_inteiro("Número do assento: ", 1, CAPACIDADE)
    while assento in ocupados or (assento <= ASSENTOS_PREFERENCIAIS and not preferencial):
        if assento in ocupados:
            print("Esse assento já está ocupado.")
        else:
            print("Assentos de 1 a " + str(ASSENTOS_PREFERENCIAIS) + " são reservados para clientes preferenciais.")
        assento = ler_inteiro("Escolha outro assento: ", 1, CAPACIDADE)
    tipo = ler_tipo_ingresso()
    valor = calcular_preco(preco_base=PRECO_INTEIRA, tipo=tipo, promocional=promocional)
    ocupados.add(assento)
    maior_id = 0
    for venda in vendas:
        if venda["id"] > maior_id:
            maior_id = venda["id"]
    nova_venda = {"id": maior_id + 1, "codigo_filme": filme["codigo"],
                  "titulo": filme["titulo"], "sessao": sessao,
                  "assento": assento, "tipo": tipo, "valor": valor}
    vendas.append(nova_venda)
    print("\n------ COMPROVANTE ------")
    print(f"Venda nº {nova_venda['id']}")
    print(f"Filme: {nova_venda['titulo']} (código {nova_venda['codigo_filme']})")
    print(f"Sessão: {nova_venda['sessao']}")
    print(f"Assento: {nova_venda['assento']}")
    print(f"Tipo: {nova_venda['tipo']}")
    print(f"Valor: R$ {nova_venda['valor']:.2f}")
    print("-------------------------")


def cancelar_venda(filmes, vendas):
    id_venda = ler_inteiro("ID da venda a cancelar: ", 1, 999999)
    venda_encontrada = None
    for venda in vendas:
        if venda["id"] == id_venda:
            venda_encontrada = venda
    if venda_encontrada is None:
        print("Venda não encontrada.")
        return
    filme = buscar_filme(filmes, venda_encontrada["codigo_filme"])
    if filme is not None:
        filme["ocupados"][venda_encontrada["sessao"]].discard(venda_encontrada["assento"])
    vendas.remove(venda_encontrada)
    print(f"Venda {id_venda} cancelada. Valor estornado: R$ {venda_encontrada['valor']:.2f}")


# Funções feitas por Gustavo Soares
def gerar_relatorio(filmes, vendas, vendas_bomboniere=None):
    if vendas_bomboniere is None:
        vendas_bomboniere = []
    print("\n===== RELATÓRIO DA BILHETERIA =====")
    valores = [venda["valor"] for venda in vendas]
    total_ingressos_valor = sum(valores)
    if len(vendas) == 0:
        print("Ainda não há vendas de ingressos.")
    else:
        inteiras = len([venda for venda in vendas if venda["tipo"] == "inteira"])
        meias = len([venda for venda in vendas if venda["tipo"] == "meia"])
        print(f"Total arrecadado com ingressos: R$ {total_ingressos_valor:.2f}")
        print(f"Ingressos vendidos: {len(vendas)} (inteiras: {inteiras} | meias: {meias})")
        por_filme = {}
        for venda in vendas:
            por_filme[venda["titulo"]] = por_filme.get(venda["titulo"], 0) + 1
        print("\nIngressos por filme:")
        for titulo in por_filme:
            print(f"  {titulo}: {por_filme[titulo]}")
        mais_vendido = max(por_filme, key=lambda titulo: por_filme[titulo])
        print(f"Filme com mais ingressos vendidos: {mais_vendido} ({por_filme[mais_vendido]})")
    print("\nTaxa de ocupação por sessão:")
    for filme in filmes:
        for sessao in filme["sessoes"]:
            ocupacao = len(filme["ocupados"][sessao]) / CAPACIDADE * 100
            print(f"  {filme['titulo']} - {sessao}: {ocupacao:.1f}%")
    generos = set()
    for filme in filmes:
        generos.add(filme["genero"])
    print("\nGêneros em cartaz: " + str(sorted(generos)))
    if len(vendas) > 0:
        reajustados = list(map(lambda valor: valor * 1.10, valores))
        print("\nSimulação de reajuste de 10%:")
        for i in range(len(vendas)):
            print(f"  Venda {vendas[i]['id']}: R$ {valores[i]:.2f} -> R$ {reajustados[i]:.2f}")
    total_bomboniere = sum([venda["total"] for venda in vendas_bomboniere])
    print(f"\nTotal da bomboniere: R$ {total_bomboniere:.2f}")
    print(f"Total geral do cinema (ingressos + bomboniere): R$ {total_ingressos_valor + total_bomboniere:.2f}")
    if len(vendas_bomboniere) == 0:
        print("Nenhum produto da bomboniere vendido ainda.")
    else:
        contagem = {}
        for venda in vendas_bomboniere:
            for item in venda["itens"]:
                contagem[item["nome"]] = contagem.get(item["nome"], 0) + item["quantidade"]
        produto_top = max(contagem, key=lambda nome: contagem[nome])
        print(f"Produto mais vendido: {produto_top} ({contagem[produto_top]} unidades)")


def exibir_produtos(produtos):
    print("\n--- Produtos ---")
    for codigo in produtos:
        produto = produtos[codigo]
        print(f"  {codigo} - {produto['nome']} | R$ {produto['preco']:.2f} | estoque: {produto['estoque']}")


def vender_bomboniere(produtos, vendas_bomboniere):
    carrinho = []  

    while True:
        exibir_produtos(produtos)
        codigo = input("Código do produto (0 para finalizar): ").strip().lower()
        if codigo == "0":
            break
        if codigo not in produtos:
            print("Produto inválido.")
            continue
        no_carrinho = 0
        for item in carrinho:
            if item["codigo"] == codigo:
                no_carrinho = no_carrinho + item["quantidade"]
        disponivel = produtos[codigo]["estoque"] - no_carrinho
        if disponivel <= 0:
            print("Sem estoque disponível desse produto.")
            continue
        quantidade = ler_inteiro("Quantidade (máximo " + str(disponivel) + "): ", 1, disponivel)
        achou = False
        for item in carrinho:
            if item["codigo"] == codigo:
                item["quantidade"] = item["quantidade"] + quantidade
                achou = True
        if not achou:
            carrinho.append({"codigo": codigo, "nome": produtos[codigo]["nome"],
                             "quantidade": quantidade, "preco": produtos[codigo]["preco"]})
        print("Adicionado ao carrinho.")
    if len(carrinho) == 0:
        print("Carrinho vazio. Nada foi vendido.")
        return
    total = 0.0
    codigos_no_carrinho = set()
    for item in carrinho:
        total = total + item["preco"] * item["quantidade"]
        codigos_no_carrinho.add(item["codigo"])
    desconto = 0.0
    if "pipoca" in codigos_no_carrinho and "refri" in codigos_no_carrinho:
        desconto = total * 0.10
        print("Combo pipoca + refrigerante: 10% de desconto!")
    total_final = total - desconto
    print("\n--- Resumo do pedido ---")
    for item in carrinho:
        print(f"  {item['quantidade']}x {item['nome']} = R$ {item['preco'] * item['quantidade']:.2f}")
    print(f"Subtotal: R$ {total:.2f}")
    print(f"Desconto: R$ {desconto:.2f}")
    print(f"Total: R$ {total_final:.2f}")
    if not ler_sim_nao("Confirmar compra? (S/N): "):
        print("Compra cancelada.")
        return
    itens_vendidos = []
    for item in carrinho:
        produtos[item["codigo"]]["estoque"] = produtos[item["codigo"]]["estoque"] - item["quantidade"]
        itens_vendidos.append({"codigo": item["codigo"], "nome": item["nome"], "quantidade": item["quantidade"], "subtotal": item["preco"] * item["quantidade"]})
    vendas_bomboniere.append({"id": len(vendas_bomboniere) + 1, "itens": itens_vendidos, "total": total_final})

    print("\n------ COMPROVANTE BOMBONIERE ------")
    for item in itens_vendidos:
        print(f"  {item['quantidade']}x {item['nome']}: R$ {item['subtotal']:.2f}")
    print(f"Desconto combo: R$ {desconto:.2f}")
    print(f"Total pago: R$ {total_final:.2f}")
    print("------------------------------------")


# Funções feitas por Hugo Gabriel Pereira Paes 
def exibir_cabecalho():
    print("=" * 45)
    print("Grupo " + str(NUMERO_GRUPO) + " · Variante " + VARIANTE)
    print("=" * 45)
    for nome, matricula in INTEGRANTES:
        print(nome + " - matrícula " + matricula)
    print("=" * 45)


def perguntar_dia_promocional():
    print("\nQual é o dia da semana hoje?")
    for i in range(len(DIAS_SEMANA)):
        print(str(i + 1) + " - " + DIAS_SEMANA[i])
    escolha = ler_inteiro("Escolha o dia: ", 1, 7)
    dia = DIAS_SEMANA[escolha - 1]
    promocional = dia == DIA_PROMOCIONAL
    if promocional:
        print("Hoje é dia promocional! Desconto de " + str(DESCONTO_PROMOCIONAL) + "% nos ingressos.")
    else:
        print("Hoje não é dia promocional.")
    return promocional


def iniciar():
    exibir_cabecalho()
    promocional = perguntar_dia_promocional()
    while True:
        exibir_menu()
        opcao = ler_inteiro("Opção: ", 0, 8)
        if opcao == 0:
            sair(vendas)
            break
        elif opcao == 1:
            listar_filmes(filmes)
        elif opcao == 2:
            cadastrar_filme(filmes)
        elif opcao == 3:
            remover_filme(filmes, vendas)
        elif opcao == 4:
            genero = input("Digite o gênero: ").strip()
            encontrados = filmes_por_genero(filmes, genero)
            if len(encontrados) == 0:
                print("Nenhum filme encontrado desse gênero.")
            else:
                listar_filmes(encontrados)
        elif opcao == 5:
            vender_ingresso(filmes, vendas, promocional)
        elif opcao == 6:
            cancelar_venda(filmes, vendas)
        elif opcao == 7:
            gerar_relatorio(filmes, vendas, vendas_bomboniere)
        elif opcao == 8:
            vender_bomboniere(produtos, vendas_bomboniere)
        input("\nPressione Enter para voltar ao menu...")
        limpar_terminal()


iniciar()
