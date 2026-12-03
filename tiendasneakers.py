# PROYECTO FINAL: SISTEMA CRUD CON TKINTER
# Nombre del sistema: Tienda de Sneakers
# Integrantes: Juan Pablo Gallardo Mendoza / Eber Daniel Franco Delgado

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import os

NOMBRE_SISTEMA = "Tienda de Sneakers"
INTEGRANTES = "Juan Pablo Gallardo Mendoza · Eber Daniel Franco Delgado"

FONDO = "#F4F6F9"
FONDO_GRIS = "#E2E8F0"
COLOR_TEXTO = "#1E293B"
COLOR_BOTON = "#0F172A"
COLOR_BOTON_MOUSE = "#334155"
COLOR_TEXTO_BOTON = "white"
COLOR_TITULOS = "#0F172A"

LETRA_TITULO = ("Trebuchet MS", 26, "bold")
LETRA_SUBTITULO = ("Trebuchet MS", 15, "bold")
LETRA_BOTON = ("Trebuchet MS", 13, "bold")
LETRA_NORMAL = ("Verdana", 11)

ARCHIVO_LOGO = "logo.png"

CLAVE = 0
MODELO = 1
MARCA = 2
TALLA = 3
PRECIO = 4
STOCK = 5

PREFIJO_CLAVE = "SNK"

registros = [
    ["SNK001", "Air Jordan 1 Retro", "Nike", 27.5, 4200, 8],
    ["SNK002", "Dunk Low Panda", "Nike", 26.0, 2800, 2],
    ["SNK003", "Yeezy Boost 350", "Adidas", 28.0, 5500, 0],
    ["SNK004", "Campus 00s", "Adidas", 25.5, 2400, 12],
    ["SNK005", "550 White Green", "New Balance", 27.0, 2900, 3],
    ["SNK006", "9060 Sea Salt", "New Balance", 26.5, 3600, 5],
    ["SNK007", "Suede Classic", "Puma", 27.5, 1900, 1],
    ["SNK008", "Chuck 70 High", "Converse", 26.0, 2100, 10]
]


def mostrar(texto):
    area_resultados.config(state="normal")
    area_resultados.delete("1.0", tk.END)
    area_resultados.insert(tk.END, texto)
    area_resultados.config(state="disabled")


def generar_clave():
    numero_mayor = 0
    for registro in registros:
        numero = int(registro[CLAVE][len(PREFIJO_CLAVE):])
        if numero > numero_mayor:
            numero_mayor = numero
    return PREFIJO_CLAVE + str(numero_mayor + 1).zfill(3)


def buscar_posicion(clave_buscada):
    for posicion in range(len(registros)):
        if registros[posicion][CLAVE] == clave_buscada.upper():
            return posicion
    return -1


def etiqueta(contenedor, texto, fila):
    tk.Label(
        contenedor,
        text=texto,
        font=LETRA_NORMAL,
        bg=FONDO_GRIS,
        fg=COLOR_TEXTO
    ).grid(row=fila, column=0, sticky="e", pady=4)


def caja_texto(contenedor, fila, ancho=25):
    caja = tk.Entry(
        contenedor,
        font=LETRA_NORMAL,
        width=ancho,
        bg="white",
        fg=COLOR_TEXTO,
        insertbackground=COLOR_TEXTO,
        relief="solid",
        bd=1
    )
    caja.grid(row=fila, column=1, pady=4, padx=(6, 0))
    return caja


def boton(contenedor, texto, funcion, fila, columna):
    ttk.Button(
        contenedor,
        text=texto,
        style="Sistema.TButton",
        command=funcion
    ).grid(row=fila, column=columna, pady=12, padx=6)


def nueva_ventanita(titulo):
    ventanita = tk.Toplevel(ventana)
    ventanita.title(titulo)
    ventanita.config(bg=FONDO_GRIS, padx=20, pady=20)
    ventanita.resizable(False, False)
    ventanita.grab_set()

    tk.Label(
        ventanita,
        text=titulo,
        font=LETRA_SUBTITULO,
        bg=FONDO_GRIS,
        fg=COLOR_TITULOS
    ).grid(row=0, column=0, columnspan=2, pady=(0, 12))

    return ventanita


# REGLAS DEL SISTEMA

def es_numero_valido(texto):
    try:
        valor = float(texto)
        return valor >= 0
    except ValueError:
        return False


def texto_alerta(stock):
    if stock == 0:
        return "Agotado"
    elif stock > 0 and stock <= 3:
        return "Por agotarse"
    else:
        return "Disponible"


def cumple_regla_propia(registro):
    return registro[PRECIO] >= 3500


# BIENVENIDA

def bienvenida():
    area_resultados.config(state="normal")
    area_resultados.delete("1.0", tk.END)

    area_resultados.tag_configure(
        "titulo",
        font=("Trebuchet MS", 24, "bold"),
        foreground=COLOR_TITULOS,
        justify="center"
    )

    area_resultados.tag_configure(
        "centro",
        font=LETRA_NORMAL,
        foreground=COLOR_TEXTO,
        justify="center"
    )

    area_resultados.insert(
        tk.END,
        "\nBienvenidos a " + NOMBRE_SISTEMA + "\n\n",
        "titulo"
    )

    area_resultados.insert(
        tk.END,
        "Usa el menú de la izquierda para administrar el inventario.\n",
        "centro"
    )

    area_resultados.config(state="disabled")


# IMPRIMIR INVENTARIO

def imprimir():
    if not registros:
        mostrar("\nINVENTARIO DE SNEAKERS\n\nNo hay registros en el inventario.")
        return

    encabezado = (
        f"{'CLAVE':<8} {'MODELO':<23} {'MARCA':<14} "
        f"{'TALLA':>6} {'PRECIO':>10} {'STOCK':>6} "
        f"{'ALERTA':<15} {'CLASIFICACIÓN':<12}"
    )

    separador = "-" * len(encabezado)
    filas = [encabezado, separador]

    for registro in registros:
        alerta = texto_alerta(registro[STOCK])

        clasificacion = (
            "Gama alta"
            if cumple_regla_propia(registro)
            else "Estándar"
        )

        modelo = str(registro[MODELO])[:23]
        marca = str(registro[MARCA])[:14]

        filas.append(
            f"{registro[CLAVE]:<8} "
            f"{modelo:<23} "
            f"{marca:<14} "
            f"{registro[TALLA]:>6.1f} "
            f"${registro[PRECIO]:>9.2f} "
            f"{registro[STOCK]:>6} "
            f"{alerta:<15} "
            f"{clasificacion:<12}"
        )

    filas.append(separador)
    filas.append(f"Total de sneakers registrados: {len(registros)}")
    filas.append("")
    filas.append("RS08: Alertas según disponibilidad de stock.")
    filas.append("RS10: Precio >= $3,500 = Gama alta; menor = Estándar.")

    mostrar("\n".join(filas))


# ALTAS

def abrir_altas():
    ventanita = nueva_ventanita("Altas - Nuevo Sneaker")

    clave_nueva = generar_clave()

    etiqueta(ventanita, "Clave:", 1)

    tk.Label(
        ventanita,
        text=clave_nueva,
        font=LETRA_NORMAL,
        bg=FONDO_GRIS,
        fg=COLOR_TEXTO
    ).grid(row=1, column=1, sticky="w", pady=4, padx=(6, 0))

    etiqueta(ventanita, "Modelo:", 2)
    caja_modelo = caja_texto(ventanita, 2)

    etiqueta(ventanita, "Marca:", 3)
    caja_marca = caja_texto(ventanita, 3)

    etiqueta(ventanita, "Talla:", 4)
    caja_talla = caja_texto(ventanita, 4)

    etiqueta(ventanita, "Precio:", 5)
    caja_precio = caja_texto(ventanita, 5)

    etiqueta(ventanita, "Stock:", 6)
    caja_stock = caja_texto(ventanita, 6)

    def guardar():
        modelo = caja_modelo.get().strip()
        marca = caja_marca.get().strip()
        talla_txt = caja_talla.get().strip()
        precio_txt = caja_precio.get().strip()
        stock_txt = caja_stock.get().strip()

        if not modelo or not marca or not talla_txt or not precio_txt or not stock_txt:
            messagebox.showwarning(
                "Campos vacíos",
                "Por favor llena todos los campos.",
                parent=ventanita
            )
            return

        if not (
            es_numero_valido(talla_txt)
            and es_numero_valido(precio_txt)
            and stock_txt.isdigit()
        ):
            messagebox.showerror(
                "Dato inválido",
                "Talla y precio deben ser números válidos y stock un entero.",
                parent=ventanita
            )
            return

        if float(talla_txt) <= 0 or float(precio_txt) <= 0:
            messagebox.showerror(
                "Dato inválido",
                "La talla y el precio deben ser mayores que cero.",
                parent=ventanita
            )
            return

        if not messagebox.askyesno(
            "Confirmar registro",
            "¿Deseas guardar este sneaker?",
            parent=ventanita
        ):
            return

        nuevo = [
            clave_nueva,
            modelo,
            marca,
            float(talla_txt),
            float(precio_txt),
            int(stock_txt)
        ]

        registros.append(nuevo)

        messagebox.showinfo(
            "Alta exitosa",
            "Sneaker registrado con clave " + clave_nueva,
            parent=ventanita
        )

        ventanita.destroy()
        imprimir()

    boton(ventanita, "Guardar", guardar, 10, 0)
    boton(ventanita, "Cancelar", ventanita.destroy, 10, 1)


# CONSULTAS

def abrir_consultas():
    ventanita = nueva_ventanita("Consultas por Marca o Talla")

    etiqueta(ventanita, "Buscar marca o talla:", 1)
    caja_busqueda = caja_texto(ventanita, 1)

    def buscar():
        termino = caja_busqueda.get().strip().lower()

        if termino == "":
            messagebox.showwarning(
                "Búsqueda vacía",
                "Escribe una marca o talla.",
                parent=ventanita
            )
            return

        encontrados = []

        for registro in registros:
            marca_actual = str(registro[MARCA]).lower()
            talla_actual = str(registro[TALLA])

            if termino in marca_actual or termino == talla_actual:
                encontrados.append(registro)

        if not encontrados:
            mostrar("No se encontraron sneakers con: " + termino)
        else:
            texto = (
                f"{'CLAVE':<8} {'MODELO':<23} {'MARCA':<14} "
                f"{'TALLA':>6} {'PRECIO':>10} {'STOCK':>6} {'ALERTA':<15}\n"
            )

            texto += "-" * 90 + "\n"

            for registro in encontrados:
                texto += (
                    f"{registro[CLAVE]:<8} "
                    f"{registro[MODELO]:<23} "
                    f"{registro[MARCA]:<14} "
                    f"{registro[TALLA]:>6} "
                    f"${registro[PRECIO]:>9.2f} "
                    f"{registro[STOCK]:>6} "
                    f"{texto_alerta(registro[STOCK]):<15}\n"
                )

            texto += f"\nResultados encontrados: {len(encontrados)}"
            mostrar(texto)

        ventanita.destroy()

    boton(ventanita, "Buscar", buscar, 2, 0)
    boton(ventanita, "Cancelar", ventanita.destroy, 2, 1)


# BAJAS

def abrir_bajas():
    ventanita = nueva_ventanita("Bajas - Eliminar Sneaker")

    etiqueta(ventanita, "Clave:", 1)
    caja_clave = caja_texto(ventanita, 1, 20)

    def eliminar():
        clave = caja_clave.get().strip()
        pos = buscar_posicion(clave)

        if pos == -1:
            messagebox.showerror(
                "No encontrado",
                "No existe un sneaker con esa clave.",
                parent=ventanita
            )
            return

        modelo_eliminado = registros[pos][MODELO]

        confirmar = messagebox.askyesno(
            "Confirmar baja",
            f"¿Deseas eliminar '{modelo_eliminado}'?",
            parent=ventanita
        )

        if confirmar:
            registros.pop(pos)

            messagebox.showinfo(
                "Baja exitosa",
                "Sneaker eliminado correctamente.",
                parent=ventanita
            )

            ventanita.destroy()
            imprimir()

    boton(ventanita, "Eliminar", eliminar, 2, 0)
    boton(ventanita, "Cancelar", ventanita.destroy, 2, 1)


# CAMBIOS

def abrir_cambios():
    ventanita = nueva_ventanita("Cambios - Precio o Stock")

    etiqueta(ventanita, "Clave:", 1)
    caja_clave = caja_texto(ventanita, 1, 20)

    campo_elegido = tk.IntVar(value=PRECIO)

    opciones = [
        ("Precio", PRECIO),
        ("Stock", STOCK)
    ]

    fila = 2

    for texto_opcion, numero_campo in opciones:
        tk.Radiobutton(
            ventanita,
            text=texto_opcion,
            variable=campo_elegido,
            value=numero_campo,
            font=LETRA_NORMAL,
            bg=FONDO_GRIS,
            fg=COLOR_TEXTO,
            selectcolor="white",
            activebackground=FONDO_GRIS
        ).grid(
            row=fila,
            column=0,
            columnspan=2,
            sticky="w",
            padx=40
        )

        fila += 1

    etiqueta(ventanita, "Nuevo valor:", 8)
    caja_nuevo = caja_texto(ventanita, 8, 20)

    def guardar_cambio():
        clave = caja_clave.get().strip()
        nuevo_val = caja_nuevo.get().strip()
        pos = buscar_posicion(clave)

        if pos == -1:
            messagebox.showerror(
                "No encontrado",
                "No existe un sneaker con esa clave.",
                parent=ventanita
            )
            return

        campo = campo_elegido.get()

        if campo == PRECIO:
            if not es_numero_valido(nuevo_val) or float(nuevo_val) <= 0:
                messagebox.showerror(
                    "Dato inválido",
                    "El precio debe ser mayor que cero.",
                    parent=ventanita
                )
                return

            registros[pos][PRECIO] = float(nuevo_val)

        elif campo == STOCK:
            if not nuevo_val.isdigit():
                messagebox.showerror(
                    "Dato inválido",
                    "El stock debe ser un entero igual o mayor que cero.",
                    parent=ventanita
                )
                return

            registros[pos][STOCK] = int(nuevo_val)

        messagebox.showinfo(
            "Cambio guardado",
            "Registro actualizado correctamente.",
            parent=ventanita
        )

        ventanita.destroy()
        imprimir()

    boton(ventanita, "Guardar", guardar_cambio, 9, 0)
    boton(ventanita, "Cancelar", ventanita.destroy, 9, 1)


# SALIR

def salir():
    if messagebox.askyesno(
        "Salir",
        "¿Seguro que deseas salir del sistema?"
    ):
        ventana.destroy()


# VENTANA PRINCIPAL

ventana = tk.Tk()
ventana.title(NOMBRE_SISTEMA)
ventana.geometry("1150x650")
ventana.config(bg=FONDO)

estilo = ttk.Style()
estilo.theme_use("clam")

estilo.configure(
    "Sistema.TButton",
    font=LETRA_BOTON,
    background=COLOR_BOTON,
    foreground=COLOR_TEXTO_BOTON,
    borderwidth=0,
    focuscolor=COLOR_BOTON,
    padding=(16, 8)
)

estilo.map(
    "Sistema.TButton",
    background=[("active", COLOR_BOTON_MOUSE)]
)

encabezado = tk.Frame(ventana, bg=FONDO)
encabezado.pack(pady=15)

if os.path.exists(ARCHIVO_LOGO):
    imagen_logo = tk.PhotoImage(file=ARCHIVO_LOGO)
    ventana.iconphoto(False, imagen_logo)

    tk.Label(
        encabezado,
        image=imagen_logo,
        bg=FONDO
    ).pack(side="left", padx=10)

tk.Label(
    encabezado,
    text=NOMBRE_SISTEMA,
    font=LETRA_TITULO,
    bg=FONDO,
    fg=COLOR_TITULOS
).pack(side="left")

cuerpo = tk.Frame(ventana, bg=FONDO)
cuerpo.pack(fill="both", expand=True, padx=20)

menu = tk.Frame(cuerpo, bg=FONDO_GRIS, padx=15, pady=15)
menu.pack(side="left", fill="y")

tk.Label(
    menu,
    text="MENÚ",
    font=LETRA_SUBTITULO,
    bg=FONDO_GRIS,
    fg=COLOR_TITULOS
).pack(pady=(0, 10))

botones = [
    ("Altas", abrir_altas),
    ("Bajas", abrir_bajas),
    ("Cambios", abrir_cambios),
    ("Consultas", abrir_consultas),
    ("Imprimir", imprimir),
    ("Salir", salir)
]

for texto_boton, funcion in botones:
    ttk.Button(
        menu,
        text=texto_boton,
        style="Sistema.TButton",
        width=12,
        command=funcion
    ).pack(pady=6)

area_resultados = scrolledtext.ScrolledText(
    cuerpo,
    font=("Consolas", 10),
    bg=FONDO,
    fg=COLOR_TEXTO,
    wrap="none",
    padx=10,
    pady=10
)

area_resultados.pack(
    side="left",
    fill="both",
    expand=True,
    padx=(15, 0)
)

tk.Label(
    ventana,
    text=INTEGRANTES,
    font=("Verdana", 10),
    bg=FONDO,
    fg="gray"
).pack(pady=10)

bienvenida()
ventana.mainloop()