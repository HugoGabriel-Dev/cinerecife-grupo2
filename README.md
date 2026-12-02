# 🎬 CineRecife — Sistema de Gestão de Cinema

Projeto final da disciplina Laboratório de Programação — Profª Rafaella Matos

## Grupo 2

| Integrante | Matrícula | Usuário GitHub | Funções sob sua responsabilidade |
|---|---|---|---|
|Pedro Henrique|12627840428|  |Criar Sair, Listar filmes, Cadastrar filme, e Limpar terminal|
|Hugo Gabriel|15411410401|HugoGabriel-Dev|Juntar as funções no código e enviar no github|
|Diego Simon|13760202462|  |Criar Remover filme e Buscar filmes por gênero|
|Gustavo Soares||  |Criar Relatório de bilheteria e Bomboniere|
|Nícolas Gomes||  |Criar Vender ingresso e Cancelar venda|

- Líder: Hugo Gabriel Pereira Paes
- Variante ( 0-1 — R$ 30,00, segunda-feira, 20%, 40 assentos, Animação)

## Sobre o sistema
De forma resumida, O nosso sistema (CineRecife) é um sistema de terminal para gerenciar um cinema de bairro com uma sala. Ele permite cadastrar, listar, buscar e remover filmes, vender ingressos escolhendo sessão e assento também, e cancelar vendas. Também irá controlar preços (inteira, meia e dia promocional), vende lanches na nossa bomboniere e gera um relatório com a bilheteria diretamente!, a ocupação das sessões e o total geral do cinema.

## Como executar
1. Tenha o Python 3 instalado (ou use o Codespaces / Colab).
2. Baixe o arquivo `cinerecife.py`.
3. No terminal, rode: `python cinerecife.py`

## Funcionalidades
- [x] Listar filmes
- [x] Cadastrar filme
- [x] Remover filme
- [x] Buscar por gênero
- [x] Vender ingresso
- [x] Cancelar venda
- [x] Relatório
(Marque com [x] o que funciona. Se algo ficou incompleto, explique aqui.)

## Estruturas de dados utilizadas
- **Lista:** `filmes` e `vendas` são listas, porque crescem e diminuem (cadastrar, remover, vender, cancelar) e precisamos percorrê-las e ordená-las.
- **Dictionary:** cada filme e cada venda é um dictionary, pois os dados têm nome (código, título, gênero, valor...). O `ocupados` de cada filme também é um dictionary, que liga cada horário ao seu conjunto de assentos. Os `produtos` da bomboniere ficam em um dictionary aninhado, com o código do produto apontando para nome, preço e estoque.
- **Tupla:** as `sessoes` de cada filme são tuplas, porque os horários não mudam depois do cadastro. Também usamos tuplas para `CLASSIFICACOES_VALIDAS`, `DIAS_SEMANA` e `INTEGRANTES`.
- **Set:** os assentos vendidos de cada sessão ficam em um set, porque um assento não pode se repetir. Também usamos set para os gêneros em cartaz (sem repetição) e para os códigos do carrinho, na verificação do combo.

## Como funciona cada parte
Cada integrante escreve, com as próprias palavras, como funcionam as funções pelas quais foi responsável e uma decisão que tomou (por exemplo, por que usou um set ali). Mínimo de 1 parágrafo por integrante.

### Nome do integrante — funções: exemplo_1(), exemplo_2()
### Pedro Henrique Ribeiro Nunes — funções: exibir_menu(), ler_inteiro(), buscar_filme(), validar_idade(), calcular_preco(), listar_filmes(), cadastrar_filme(), sair(), limpar_terminal()
Fiz as funções básicas que as outras usam. `ler_inteiro` repete a pergunta até o usuário digitar um número válido, usando `.isdigit()`. `calcular_preco` aplica primeiro a meia e depois o desconto do dia. Em `listar_filmes` usei `sorted` com `lambda` para ordenar os filmes, e em `cadastrar_filme` guardei os horários em tupla.

### Diego Simon de Moraes — funções: remover_filme(), filmes_por_genero()
`remover_filme` só remove o filme se não houver ingressos vendidos para ele. `filmes_por_genero` usa `filter` com `lambda` e compara em minúsculas, para "terror" e "Terror" acharem o mesmo filme.

### Gustavo Soares — funções: gerar_relatorio(), vender_bomboniere(), exibir_produtos()
`gerar_relatorio` mostra o total arrecadado, as vendas por filme (em dictionary), a ocupação das sessões e o reajuste de 10% com `map`. Usei um set para listar os gêneros sem repetir. Em `vender_bomboniere` o cliente monta um carrinho com `while`, o estoque é conferido, e o combo de pipoca com refrigerante é detectado com um set.

### Nícolas Gomes — funções: vender_ingresso(), cancelar_venda(), ler_sim_nao(), ler_tipo_ingresso()
`vender_ingresso` segue a sequência da venda (filme, sessão, idade, assento e tipo). Usei list comprehension para os assentos livres e um `while` para repetir o assento até ser válido. `cancelar_venda` libera o assento do set e remove a venda da lista.

### Hugo Gabriel Pereira Paes — funções: exibir_cabecalho(), perguntar_dia_promocional(), iniciar()
Juntei as partes de todos em um só arquivo. `exibir_cabecalho` mostra o grupo e a variante, `perguntar_dia_promocional` define se vale o desconto do dia, e `iniciar` é o menu principal, que chama as funções dos colegas em um `while`.

## Exemplo de uso
```
Opção: 5
Código do filme: 101
Sessões de Maré Alta no Capibaribe:
  1 - 14:00
  2 - 19:00
Escolha a sessão: 1
Idade do cliente: 20
Cliente preferencial (idoso, gestante ou PcD)? (S/N): n
Número do assento: 10
Tipo do ingresso - (I)nteira ou (M)eia: m

------ COMPROVANTE ------
Venda nº 1
Filme: Maré Alta no Capibaribe (código 101)
Sessão: 14:00
Assento: 10
Tipo: meia
Valor: R$ 12.00
-------------------------
```

------ COMPROVANTE ------
Venda nº 1
Filme: Maré Alta no Capibaribe (código 101)
Sessão: 14:00
Assento: 10
Tipo: meia
Valor: R$ 12.00
-------------------------
## Maior dificuldade e como resolvi
Nossa maior dificuldade foi as organização de ideias em geral, pois apesar de sabermos como usar diversas ferramentas, quebramos muito a cabeça na parte de organizar e assimilar como colocaríamos todos em prática juntos no mesmo código e solução.

## Declaração de uso de Inteligência Artificial
Marque UMA opção:

- [ ] Declaro que NÃO utilizei nenhuma ferramenta de IA neste projeto.
- [x] Declaro que utilizei IA apenas para os fins permitidos, conforme abaixo:

| Integrante | Ferramenta | Data | Pergunta feita (copie exatamente) | O que fez com a resposta |
|---|---|---|---|---|
|Hugo Gabriel|Claude|02/12/2026|Ajudou em tirar dúvidas de ferramentas e seus funcionamentos no python|Usamos todos os conceitos explicados para que nosso grupo organizasse e testasse o documento final (cinerecife.py), revisado pelo grupo e aprovado com sucesso|

Declaramos que todo o código deste repositório foi escrito pelos integrantes do grupo.
