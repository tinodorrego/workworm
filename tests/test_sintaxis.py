import ast
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class SintaxisTests(unittest.TestCase):
    def test_archivos_python_compilan(self):
        """Ningún .py del proyecto tiene errores de sintaxis ni marcas de conflicto de un merge."""
        for path in sorted(ROOT.glob("*.py")) + sorted((ROOT / "tests").glob("*.py")):
            texto = path.read_text(encoding="utf-8")
            with self.subTest(archivo=path.name):
                ast.parse(texto, filename=str(path))
                for marca in ("<<<<<<< ", ">>>>>>> "):
                    self.assertNotIn("\n" + marca, texto)


if __name__ == "__main__":
    unittest.main()
