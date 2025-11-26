produtos = [
    [1, "Coca-cola", 3.75, 2],
    [2, "Pepsi", 3.67, 5],
    [3, "Monster", 9.95, 1],
    [4, "Café", 1.25, 100],
    [5, "Redbull", 13.99, 2]
]

cedulas = [100, 50, 20, 10, 5, 2, 1, 0.50, 0.25, 0.10, 0.05, 0.01]


def exibir_lista(lista, i=0):
    # mostra a lista de produtos com id nome preço e estoque
    if i == 0:
        print("\n----------| MÁQUINA DE BEBIDAS |------------")
        print("ID | Produto      | Preço (R$) | Estoque")
        print("--------------------------------------------")
    if i < len(lista):
        p = lista[i]
        # mostra um produto por linha
        print(f"{p[0]}  | {p[1]} | {p[2]:.2f} | {p[3]}")
        # chama a função de novo para o próximo item
        return exibir_lista(lista, i + 1)
    else:
        print("--------------------------------------------")


def localizar_item(lista, codigo, i=0):
    # procura um produto pelo id
    if i == len(lista):
        return None
    if lista[i][0] == codigo:
        # se achar o id certo, devolve o produto
        return lista[i]
    # se não achar ainda, continua procurando
    return localizar_item(lista, codigo, i + 1)


def troco_recursivo(valor, notas, i=0):
    # calcula o troco usando "cédulas" disponíveis
    if i == len(notas):
        return

    n = notas[i]
    qtd = int(valor // n)
    if qtd > 0:
        # escolhe se é nota ou moeda
        if n >= 2:
            tipo = "nota"
        else:
            tipo = "moeda"

        # coloca no plural se tiver mais de uma
        if qtd > 1:
            plural = "s"
        else:
            plural = ""
        print(f"{qtd} {tipo}{plural} de R$ {n:.2f}")
        # diminui o valor que já foi usado no troco
        valor = round(valor - qtd * n, 2)
    # chama de novo para continuar com as próximas notas
    troco_recursivo(valor, notas, i + 1)


def ler_numero(msg, tipo="inteiro"):
    # lê um número digitado e verifica se é válido
    valor = input(msg)
    if tipo == "validado":
        if len(valor) == 0 or "0123456789" not in valor:
            print("Valor inválido, digite um número inteiro.")
            return ler_numero(msg, tipo)
        return int(valor)
    else:
        contador_decimais = 0
        for caractere_digitado in valor:
            if caractere_digitado == ".":
                contador_decimais += 1
            elif caractere_digitado not in "0123456789":
                print("Valor inválido, digite um número decimal.")
                return ler_numero(msg, tipo)
        if contador_decimais > 1:
            print("Número inválido (mais de um ponto decimal).")
            return ler_numero(msg, tipo)
        return float(valor)


def sistema(lista, notas):
    # mostra os produtos disponíveis
    exibir_lista(lista)
    # pede o id da bebida
    codigo = ler_numero("Digite o ID da bebida (ou 0 para sair): ", "inteiro")
    if codigo == 0:
        print("Encerrando máquina. Até logo!")
        return
    # procura o produto pelo id
    produto = localizar_item(lista, codigo)
    if produto is None:
        print("Código inválido. Tente novamente.")
        return sistema(lista, notas)
    # verifica se tem estoque
    if produto[3] <= 0:
        print("Produto esgotado. Escolha outro.")
        return sistema(lista, notas)
    # mostra o produto escolhido e o valor
    print(f"\nVocê escolheu: {produto[1]} - R$ {produto[2]:.2f}")
    # pede o valor pago
    pago = ler_numero("Insira o valor pago (R$): ", "float")
    # verifica se o valor é suficiente
    if pago < produto[2]:
        print(f"Valor insuficiente. Faltam R$ {produto[2] - pago:.2f}.")
        return sistema(lista, notas)
    # calcula o troco
    troco = round(pago - produto[2], 2)
    if troco > 0:
        print(f"\nTroco total: R$ {troco:.2f}")
        # mostra como o troco será dado
        troco_recursivo(troco, notas)
    else:
        print("\nPagamento exato! Sem troco.")
    # diminui uma unidade do estoque
    produto[3] -= 1
    # mostra que a compra deu certo
    print(f"\nCompra realizada: {produto[1]}")
    print(f"Estoque restante: {produto[3]} unidade(s)")
    # reinicia o sistema para outra compra
    return sistema(lista, notas)


# inicia o programa
sistema(produtos, cedulas)
