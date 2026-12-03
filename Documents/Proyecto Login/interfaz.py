import tkinter as tk
from tkinter import ttk, messagebox

from usuario import Usuario
from Logica_negocio import LogicaNegocio


class VentanaLogin:

    def __init__(self, raiz: tk.Tk) -> None:
        self.raiz = raiz
        self.logica = LogicaNegocio()

        self.var_correo = tk.StringVar()
        self.var_contra = tk.StringVar()

        self.raiz.title("Sistema de Login")
        self.raiz.geometry("340x235")
        self.raiz.resizable(False, False)
        self.raiz.protocol("WM_DELETE_WINDOW", self.confirmar_cierre)

        self._construir_interfaz()

    def _construir_interfaz(self) -> None:
        marco = ttk.Frame(self.raiz, padding=15)
        marco.pack(fill="both", expand=True)

        titulo = ttk.Label(marco, text="INICIO DE SESIÓN", font=("Arial", 14, "bold"))
        titulo.grid(row=0, column=0, columnspan=2, pady=(0, 15))

        ttk.Label(marco, text="Correo Electrónico:").grid(row=1, column=0, sticky="w", pady=5)
        self.txt_correo = ttk.Entry(marco, textvariable=self.var_correo, width=22)
        self.txt_correo.grid(row=1, column=1, pady=5)

        ttk.Label(marco, text="Contraseña:").grid(row=2, column=0, sticky="w", pady=5)
        self.txt_contra = ttk.Entry(marco, textvariable=self.var_contra, show="*", width=22)
        self.txt_contra.grid(row=2, column=1, pady=5)

        btn_ingresar = ttk.Button(marco, text="Ingresar", command=self.intentar_ingreso)
        btn_ingresar.grid(row=3, column=0, columnspan=2, pady=(15, 0))

        self.txt_correo.focus_set()
        self.raiz.bind("<Return>", lambda evento: self.intentar_ingreso())

    def intentar_ingreso(self) -> None:
        correo = self.var_correo.get().strip()
        contrasenia = self.var_contra.get()

        if not correo or not contrasenia:
            messagebox.showwarning("Campos obligatorios",
                                   "Ingrese el correo y la contraseña.", parent=self.raiz)
            return

        if not self.logica.validar_formato_correo(correo):
            messagebox.showwarning("Correo inválido",
                                   "Ingrese un correo electrónico válido.", parent=self.raiz)
            return

        usuario = Usuario(correo, contrasenia)

        if self.logica.verificar_credenciales(usuario):
            messagebox.showinfo("Acceso permitido",
                                "Inicio de sesión exitoso.", parent=self.raiz)
        else:
            messagebox.showerror("Acceso denegado",
                                 "Correo o contraseña incorrectos.", parent=self.raiz)

    def confirmar_cierre(self) -> None:
        respuesta = messagebox.askyesno(
            "Confirmar cierre",
            "¿Está seguro de que desea cerrar la aplicación?",
            parent=self.raiz
        )
        if respuesta:
            self.raiz.destroy()