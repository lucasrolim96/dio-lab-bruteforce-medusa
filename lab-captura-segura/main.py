"""Laboratório de segurança com cenários inteiramente fictícios.

O programa não monitora teclado, não altera arquivos e não usa a rede.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Evento:
    horario: str
    categoria: str
    descricao: str
    sinal: str


CENARIOS = {
    "1": (
        "Keylogger (simulação defensiva)",
        (
            Evento("09:14", "entrada", "Alerta fictício: um aplicativo tentou observar entrada de texto", "observacao_entrada"),
            Evento("09:15", "processo", "Aplicativo de origem não reconhecida em execução", "origem_desconhecida"),
            Evento("09:16", "rede", "Alerta fictício de tentativa de envio para destino desconhecido", "destino_desconhecido"),
        ),
    ),
    "2": (
        "Ransomware (simulação defensiva)",
        (
            Evento("10:21", "arquivos", "Alerta fictício de alterações rápidas em vários documentos", "alteracao_massa"),
            Evento("10:22", "processo", "Processo relacionado não reconhecido", "origem_desconhecida"),
            Evento("10:23", "mensagem", "Mensagem de resgate representada apenas como evento de texto", "nota_resgate"),
        ),
    ),
}


RECOMENDACOES = {
    "observacao_entrada": "Pare de inserir senhas nesse aplicativo, anote o alerta e avise o suporte responsável.",
    "origem_desconhecida": "Confira a origem do aplicativo e se a execução era esperada.",
    "destino_desconhecido": "Peça à equipe de segurança para avaliar o alerta de rede.",
    "alteracao_massa": "Evite continuar usando o equipamento; informe o suporte para proteger os arquivos e preservar evidências.",
    "nota_resgate": "Não pague nem abra links da mensagem. Procure o suporte e siga o plano de resposta da organização.",
}


def analisar(eventos: tuple[Evento, ...]) -> list[str]:
    """Relaciona sinais simulados a próximos passos defensivos."""
    sinais = {evento.sinal for evento in eventos}
    return [texto for sinal, texto in RECOMENDACOES.items() if sinal in sinais]


def exibir_relatorio(titulo: str, eventos: tuple[Evento, ...]) -> None:
    print(f"\n{titulo.upper()}")
    print("=" * len(titulo))
    print("Estes eventos são fictícios; nenhum dado real foi coletado.\n")

    for evento in eventos:
        print(f"[{evento.horario}] {evento.categoria.upper()}: {evento.descricao}")

    print("\nCOMO INTERPRETAR")
    print("Um alerta merece atenção, mas sozinho não confirma uma infecção. Considere o contexto e procure a equipe responsável.\n")
    print("PRÓXIMOS PASSOS")
    for numero, recomendacao in enumerate(analisar(eventos), start=1):
        print(f"{numero}. {recomendacao}")


def main() -> None:
    print("LABORATÓRIO DIDÁTICO — EVENTOS FICTÍCIOS")
    print("Este exercício não captura teclas, não altera arquivos e não acessa a internet.")
    print("\nEscolha um cenário para analisar:")
    print("1. Captura de dados (keylogger)")
    print("2. Ransomware")
    print("3. Ver os dois cenários")
    escolha = input("Opção (1, 2 ou 3): ").strip()

    if escolha in CENARIOS:
        titulo, eventos = CENARIOS[escolha]
        exibir_relatorio(titulo, eventos)
    elif escolha == "3":
        for titulo, eventos in CENARIOS.values():
            exibir_relatorio(titulo, eventos)
    else:
        print("Opção não reconhecida. Execute novamente e escolha 1, 2 ou 3.")

    print("\nCuide dos dados e peça ajuda se algo inesperado acontecer.")


if __name__ == "__main__":
    main()
