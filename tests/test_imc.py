import io
import math
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

from imc import calcular_imc, classificar_imc, main


class CalcularImcTests(unittest.TestCase):
    def test_calcula_imc_para_medidas_validas(self):
        """Falha se o cálculo deixar de dividir peso pela altura ao quadrado."""
        self.assertAlmostEqual(calcular_imc(70, 1.75), 22.8571428571, places=9)

    def test_rejeita_peso_zero(self):
        """Falha se peso zero for aceito e puder gerar um resultado enganoso."""
        with self.assertRaises(ValueError):
            calcular_imc(0, 1.75)

    def test_rejeita_altura_zero(self):
        """Falha se altura zero produzir divisão por zero em vez de um erro claro."""
        with self.assertRaises(ValueError):
            calcular_imc(70, 0)

    def test_rejeita_medidas_negativas(self):
        """Falha se valores negativos forem aceitos como medidas físicas válidas."""
        with self.assertRaises(ValueError):
            calcular_imc(-70, 1.75)
        with self.assertRaises(ValueError):
            calcular_imc(70, -1.75)

    def test_rejeita_medidas_nao_finitas(self):
        """Falha se NaN ou infinito forem aceitos como medidas reais."""
        for medida in (math.nan, math.inf, -math.inf):
            with self.subTest(medida=medida):
                with self.assertRaises(ValueError):
                    calcular_imc(medida, 1.75)
                with self.assertRaises(ValueError):
                    calcular_imc(70, medida)


class ClassificarImcTests(unittest.TestCase):
    def test_classifica_abaixo_do_peso_antes_de_18_5(self):
        """Falha se a faixa abaixo de 18,5 for classificada incorretamente."""
        self.assertEqual(classificar_imc(18.4), "Abaixo do peso")

    def test_classifica_peso_normal_de_18_5_a_menos_de_25(self):
        """Falha se os limites da faixa de peso normal mudarem."""
        self.assertEqual(classificar_imc(18.5), "Peso normal")
        self.assertEqual(classificar_imc(24.9), "Peso normal")

    def test_classifica_sobrepeso_de_25_a_menos_de_30(self):
        """Falha se os limites da faixa de sobrepeso mudarem."""
        self.assertEqual(classificar_imc(25), "Sobrepeso")
        self.assertEqual(classificar_imc(29.9), "Sobrepeso")

    def test_classifica_obesidade_a_partir_de_30(self):
        """Falha se 30 deixar de iniciar a faixa de obesidade."""
        self.assertEqual(classificar_imc(30), "Obesidade")


class MainTests(unittest.TestCase):
    def test_exibe_imc_com_duas_casas_decimais(self):
        """Falha se a interface deixar de mostrar o resultado calculado ao usuário."""
        output = io.StringIO()
        with patch("builtins.input", side_effect=["70", "1.75"]):
            with redirect_stdout(output):
                main()

        self.assertEqual(
            output.getvalue().splitlines()[-2:],
            ["Seu IMC é: 22.86", "Classificação: Peso normal"],
        )

    def test_mostra_erro_para_medidas_invalidas(self):
        """Falha se uma entrada inválida encerrar a interface sem orientação."""
        output = io.StringIO()
        with patch("builtins.input", side_effect=["0", "1.75"]):
            with redirect_stdout(output):
                main()

        self.assertIn("Erro:", output.getvalue())


if __name__ == "__main__":
    unittest.main()
