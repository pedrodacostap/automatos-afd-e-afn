class AFN:
    def __init__(self, estados, alfabeto, transicoes, estado_inicial, estados_finais):
        self.estados = estados
        self.alfabeto = alfabeto
        self.transicoes = transicoes
        self.estado_inicial = estado_inicial
        self.estados_finais = estados_finais

    def processar(self, palavra):
        estados_atuais = {self.estado_inicial}

        for simbolo in palavra:
            if simbolo not in self.alfabeto:
                return False

            proximos_estados = set()

            for estado in estados_atuais:
                if (estado, simbolo) in self.transicoes:
                    proximos_estados.update(self.transicoes[(estado, simbolo)])

            estados_atuais = proximos_estados

        return bool(estados_atuais & self.estados_finais)


# Definição da máquina AFN
estados = {"q0", "q1", "q2"}
alfabeto = {"0", "1"}

estado_inicial = "q0"
estados_finais = {"q2"}

transicoes = {
    ("q0", "0"): {"q0"},
    ("q0", "1"): {"q0", "q1"},
    ("q1", "0"): {"q2"},
    ("q1", "1"): {"q2"},
    ("q2", "0"): {"q2"},
    ("q2", "1"): {"q2"}
}

afn = AFN(estados, alfabeto, transicoes, estado_inicial, estados_finais)


def testar(maquina):
    while True:
        palavra = input("Digite uma palavra com 0 e 1 (ou 'sair'): ")

        if palavra.lower() == "sair":
            print("Programa encerrado.")
            break

        if maquina.processar(palavra):
            print("Palavra ACEITA pela máquina.")
        else:
            print("Palavra REJEITADA pela máquina.")


testar(afn)