import customtkinter as ctk
from tkinter import ttk, messagebox
from database import obtener_conexion

class Dashboard(ctk.CTk):
    def __init__(self, usuario_id, nombre_usuario):
        super().__init__()

        self.usuario_id = usuario_id
        self.nombre_usuario = nombre_usuario

        # Configuración de la ventana
        self.title(f"SGVC - Panel de Control: {self.nombre_usuario}")
        self.geometry("1100x600")
        ctk.set_appearance_mode("dark")

        # Configurar el grid (2 columnas: menú y contenido)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # --- SIDEBAR (MENÚ LATERAL) ---
        self.sidebar_frame = ctk.CTkFrame(self, width=200, corner_radius=0)
        self.sidebar_frame.grid(row=0, column=0, sticky="nsew")
        
        self.logo_label = ctk.CTkLabel(self.sidebar_frame, text="S G V C", font=ctk.CTkFont(size=24, weight="bold"), text_color="#DEFF9A")
        self.logo_label.pack(pady=30)

        # Botones del Menú
        self.btn_inicio = ctk.CTkButton(self.sidebar_frame, text="🏠 Inicio", fg_color="transparent", anchor="w", command=self.mostrar_inicio)
        self.btn_inicio.pack(fill="x", padx=20, pady=5)

        # --- SUBMENÚ CONTRATOS ---
        self.lbl_contratos = ctk.CTkLabel(self.sidebar_frame, text="CONTRATOS", font=ctk.CTkFont(size=11, weight="bold"), text_color="gray")
        self.lbl_contratos.pack(pady=(20, 5), padx=20, anchor="w")

        self.btn_nuevo = ctk.CTkButton(self.sidebar_frame, text="  ➕ Nuevo Contrato", fg_color="transparent", anchor="w", command=self.mostrar_nuevo_contrato)
        self.btn_nuevo.pack(fill="x", padx=20, pady=5)

        self.btn_ver = ctk.CTkButton(self.sidebar_frame, text="  📋 Listado Completo", fg_color="transparent", anchor="w", command=self.mostrar_listado)
        self.btn_ver.pack(fill="x", padx=20, pady=5)

        self.btn_alertas = ctk.CTkButton(self.sidebar_frame, text="  ⚠️ Alertas", fg_color="transparent", anchor="w", command=self.mostrar_alertas)
        self.btn_alertas.pack(fill="x", padx=20, pady=5)

        # Botón Salir
        self.btn_salir = ctk.CTkButton(self.sidebar_frame, text="🚪 Cerrar Sesión", fg_color="#FF5555", hover_color="#CC0000", command=self.quit)
        self.btn_salir.pack(side="bottom", fill="x", padx=20, pady=20)

        # --- ÁREA DE CONTENIDO (DERECHA) ---
        self.content_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.content_frame.grid(row=0, column=1, padx=20, pady=20, sticky="nsew")
        
        # Iniciar en la pantalla de bienvenida
        self.mostrar_inicio()

    def limpiar_pantalla(self):
        for widget in self.content_frame.winfo_children():
            widget.destroy()

    def mostrar_inicio(self):
        self.limpiar_pantalla()
        lbl = ctk.CTkLabel(self.content_frame, text=f"¡Bienvenido de nuevo, {self.nombre_usuario}!", font=ctk.CTkFont(size=28, weight="bold"))
        lbl.pack(pady=40)
        
        info_card = ctk.CTkFrame(self.content_frame, width=400, height=200)
        info_card.pack(pady=20)
        ctk.CTkLabel(info_card, text="Resumen General", font=ctk.CTkFont(size=18, weight="bold")).pack(pady=10)
        ctk.CTkLabel(info_card, text="Aquí aparecerán tus métricas clave.").pack(pady=10)

    def mostrar_nuevo_contrato(self):
        self.limpiar_pantalla()
        ctk.CTkLabel(self.content_frame, text="Registrar Nuevo Contrato", font=ctk.CTkFont(size=24, weight="bold")).pack(pady=20)
        # Aquí irá el formulario de registro en la siguiente fase
        ctk.CTkLabel(self.content_frame, text="(Formulario en construcción...)").pack()

    def mostrar_listado(self):
        self.limpiar_pantalla()
        ctk.CTkLabel(self.content_frame, text="Listado de Contratos", font=ctk.CTkFont(size=24, weight="bold")).pack(pady=20)
        # Aquí irá la tabla con los datos de PostgreSQL
        ctk.CTkLabel(self.content_frame, text="(Tabla de datos en construcción...)").pack()

    def mostrar_alertas(self):
        self.limpiar_pantalla()
        ctk.CTkLabel(self.content_frame, text="Contratos por Vencer", font=ctk.CTkFont(size=24, weight="bold"), text_color="#FFAA00").pack(pady=20)
        ctk.CTkLabel(self.content_frame, text="No hay alertas críticas en este momento.").pack()

if __name__ == "__main__":
    # Prueba rápida: ID 1 para Angello
    app = Dashboard(1, "Angello")
    app.mainloop()