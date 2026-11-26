import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

from imc import calcular_imc, main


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


class MainTests(unittest.TestCase):
    def test_exibe_imc_com_duas_casas_decimais(self):
        """Falha se a interface deixar de mostrar o resultado calculado ao usuário."""
        output = io.StringIO()
        with patch("builtins.input", side_effect=["70", "1.75"]):
            with redirect_stdout(output):
                main()

        self.assertIn("22.86", output.getvalue())

    def test_mostra_erro_para_medidas_invalidas(self):
        """Falha se uma entrada inválida encerrar a interface sem orientação."""
        output = io.StringIO()
        with patch("builtins.input", side_effect=["0", "1.75"]):
            with redirect_stdout(output):
                main()

        self.assertIn("Erro:", output.getvalue())


if __name__ == "__main__":
    unittest.main()
