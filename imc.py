"""Calculadora de Índice de Massa Corporal (IMC)."""


def calcular_imc(peso: float, altura: float) -> float:
    """Retorna o IMC para medidas positivas de peso (kg) e altura (m)."""
    if peso <= 0 or altura <= 0:
        raise ValueError("Peso e altura devem ser maiores que zero.")

    return peso / (altura**2)


def main() -> None:
    """Lê medidas no terminal e mostra o IMC calculado."""
    try:
        peso = float(input("Digite seu peso em kg: "))
        altura = float(input("Digite sua altura em metros: "))
        imc = calcular_imc(peso, altura)
    except ValueError as erro:
        print(f"Erro: {erro}")
        return

    print(f"Seu IMC é: {imc:.2f}")


if __name__ == "__main__":
    main()
