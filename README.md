# Autômatos AFD e AFN

Implementações simples, em Python, de um Autômato Finito Determinístico (AFD)
e de um Autômato Finito Não Determinístico (AFN).

## Arquivos

- `afd.py`: reconhece palavras binárias cujo último símbolo é `1`.
- `afn.py`: reconhece palavras binárias que contêm pelo menos um símbolo
  depois da ocorrência de um `1`.

Os programas recebem palavras formadas por `0` e `1` pelo terminal e informam
se cada palavra foi aceita ou rejeitada. Digite `sair` para encerrar.

## Requisitos

- Python 3.8 ou mais recente.

O projeto não utiliza dependências externas.

## Como executar

Clone o repositório e acesse a pasta:

```bash
git clone https://github.com/pedrodacostap/automatos-afd-e-afn.git
cd automatos-afd-e-afn
```

Para executar o AFD:

```bash
python afd.py
```

Para executar o AFN:

```bash
python afn.py
```

## Exemplos

No AFD, `101` é aceita e `110` é rejeitada.

No AFN, `10` e `011` são aceitas, enquanto `1` e `00` são rejeitadas.
