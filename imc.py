"""Calculadora de Índice de Massa Corporal (IMC)."""

import math


def calcular_imc(peso: float, altura: float) -> float:
    """Retorna o IMC para medidas positivas de peso (kg) e altura (m)."""
    if (
        not math.isfinite(peso)
        or not math.isfinite(altura)
        or peso <= 0
        or altura <= 0
    ):
        raise ValueError("Peso e altura devem ser números finitos maiores que zero.")

    return peso / (altura**2)


def classificar_imc(imc: float) -> str:
    """Retorna a classificação didática correspondente ao valor do IMC."""
    if imc < 18.5:
        return "Abaixo do peso"
    if imc < 25:
        return "Peso normal"
    if imc < 30:
        return "Sobrepeso"
    return "Obesidade"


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
    print(f"Classificação: {classificar_imc(imc)}")


if __name__ == "__main__":
    main()
