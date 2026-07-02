class AFD:
    def __init__(self, estados, alfabeto, transicoes, estado_inicial, estados_finais):
        self.estados = estados
        self.alfabeto = alfabeto
        self.transicoes = transicoes
        self.estado_inicial = estado_inicial
        self.estados_finais = estados_finais

    def processar(self, palavra):
        estado_atual = self.estado_inicial

        for simbolo in palavra:
            if (estado_atual, simbolo) not in self.transicoes:
                return False

            estado_atual = self.transicoes[(estado_atual, simbolo)]

        return estado_atual in self.estados_finais
#class para armazena as informaçoes

estados = {"q0", "q1"}

alfabeto = {"0", "1"}

estado_inicial = "q0"

estados_finais = {"q1"}

transicoes = {
    ("q0", "0"): "q0",
    ("q0", "1"): "q1",
    ("q1", "0"): "q0",
    ("q1", "1"): "q1"
}

afd = AFD(
    estados,
    alfabeto,
    transicoes,
    estado_inicial,
    estados_finais
)


def testar(maquina):
    while True:
        palavra = input("Digite uma palavra (ou sair): ")

        if palavra.lower() == "sair":
            print("Programa encerrado")
            break # para encera o codigo

        if maquina.processar(palavra):
            print("Palavra ACEITA")
        else:
            print("Palavra REJEITADA")


testar(afd)