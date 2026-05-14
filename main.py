import customtkinter as ctk
from tkinter import messagebox
# Importamos las funciones de autenticación y base de datos
from auth import verificar_login, registrar_usuario
from database import inicializar_db
# IMPORTANTE: Importamos la clase Dashboard que creamos antes
from dashboard import Dashboard 

# 1. Configuración de estética moderna
ctk.set_appearance_mode("dark") 
ctk.set_default_color_theme("blue")

class LoginApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # Configuración básica de la ventana principal
        self.title("Sistema de Gestión de Contratos | Login")
        self.geometry("450x550")
        self.resizable(False, False)
        
        # Al arrancar, intentamos preparar las tablas en PostgreSQL
        try:
            inicializar_db()
        except Exception as e:
            print(f"Aviso: Esperando configuración de base de datos... ({e})")

        # --- DISEÑO DE LA INTERFAZ ---
        self.frame = ctk.CTkFrame(master=self, corner_radius=20)
        self.frame.pack(pady=40, padx=40, fill="both", expand=True)

        self.label = ctk.CTkLabel(
            master=self.frame, 
            text="GESTIÓN DE CONTRATOS", 
            font=("Roboto", 22, "bold")
        )
        self.label.pack(pady=(30, 20))

        self.entry_user = ctk.CTkEntry(
            master=self.frame, 
            placeholder_text="Nombre de usuario", 
            width=280, 
            height=45
        )
        self.entry_user.pack(pady=12)

        self.entry_pass = ctk.CTkEntry(
            master=self.frame, 
            placeholder_text="Contraseña", 
            show="*", 
            width=280, 
            height=45
        )
        self.entry_pass.pack(pady=12)

        self.button_login = ctk.CTkButton(
            master=self.frame, 
            text="INICIAR SESIÓN", 
            command=self.login, 
            width=280, 
            height=45,
            font=("Roboto", 14, "bold")
        )
        self.button_login.pack(pady=(25, 10))

        self.button_reg = ctk.CTkButton(
            master=self.frame, 
            text="Crear cuenta nueva", 
            fg_color="transparent", 
            border_width=1, 
            command=self.registrar,
            height=35
        )
        self.button_reg.pack(pady=10)

    # --- LÓGICA DE LOS BOTONES ---

    def login(self):
        user = self.entry_user.get()
        pw = self.entry_pass.get()
        
        if not user or not pw:
            messagebox.showwarning("Campos vacíos", "Por favor ingresa usuario y contraseña.")
            return

        # VERIFICACIÓN: auth.py debe devolver el (id, username) si es correcto
        resultado = verificar_login(user, pw) 
        
        if resultado:
            # resultado[0] es el ID, resultado[1] es el nombre
            id_usuario = resultado[0]
            nombre_usuario = resultado[1]
            
            messagebox.showinfo("Éxito", f"¡Bienvenido, {nombre_usuario}!\nAcceso concedido.")
            
            # --- SALTO AL DASHBOARD ---
            self.destroy() # Cerramos el login
            app_dashboard = Dashboard(id_usuario, nombre_usuario) # Abrimos panel
            app_dashboard.mainloop()
        else:
            messagebox.showerror("Error", "Credenciales incorrectas o usuario no registrado.")

    def registrar(self):
        user = self.entry_user.get()
        pw = self.entry_pass.get()
        
        if user and pw:
            if registrar_usuario(user, pw):
                messagebox.showinfo("Registro", f"Usuario '{user}' registrado exitosamente.")
                self.entry_user.delete(0, 'end')
                self.entry_pass.delete(0, 'end')
            else:
                messagebox.showerror("Error", "El usuario ya existe o hubo un error de conexión.")
        else:
            messagebox.showwarning("Error", "Debes completar ambos campos para registrarte.")

if __name__ == "__main__":
    app = LoginApp()
    app.mainloop()