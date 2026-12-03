import csv
import re
from pathlib import Path

from usuario import Usuario


class LogicaNegocio:

    PATRON_CORREO = re.compile(r"^[\w.-]+@[\w-]+\.[\w.]+$")

    def __init__(self, ruta_csv: str = "usuarios.csv") -> None:
        self.ruta_csv = Path(ruta_csv)
        self._inicializar_archivo_pruebas()

    def _inicializar_archivo_pruebas(self) -> None:
        # Crea el archivo con un usuario de prueba si no existe
        if not self.ruta_csv.exists():
            with open(self.ruta_csv, "w", newline="", encoding="utf-8") as archivo:
                escritor = csv.writer(archivo)
                escritor.writerow(["correo", "contrasenia"])
                escritor.writerow(["admin@correo.com", "clave123"])

    def validar_formato_correo(self, correo: str) -> bool:
        return self.PATRON_CORREO.match(correo) is not None

    def validar_seguridad_contrasenia(self, contrasenia: str) -> bool:
        # Mínimo 8 caracteres, con al menos una letra y un número
        if len(contrasenia) < 8:
            return False
        tiene_letra = any(c.isalpha() for c in contrasenia)
        tiene_numero = any(c.isdigit() for c in contrasenia)
        return tiene_letra and tiene_numero

    def verificar_credenciales(self, usuario_ingresado: Usuario) -> bool:
        with open(self.ruta_csv, "r", newline="", encoding="utf-8") as archivo:
            for fila in csv.DictReader(archivo):
                if (fila["correo"] == usuario_ingresado.correo
                        and fila["contrasenia"] == usuario_ingresado.contrasenia):
                    return True
        return False

import tkinter as tk

from interfaz import VentanaLogin


def main() -> None:
    raiz = tk.Tk()
    app = VentanaLogin(raiz)
    raiz.mainloop()


if __name__ == "__main__":
    main()