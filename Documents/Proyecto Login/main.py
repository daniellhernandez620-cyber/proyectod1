import tkinter as tk

from interfaz import VentanaLogin


def main() -> None:
    raiz = tk.Tk()
    app = VentanaLogin(raiz)
    raiz.mainloop()


if __name__ == "__main__":
    main()