import tkinter as tk
from tkinter import ttk
from servicios.garaje_servicio import GarajeServicio

class AppGaraje:

    def __init__(self, root):
        self.root = root
        self.root.title("Garaje")

        self.servicio = GarajeServicio()

        tk.Label(root, text="Placa").pack()
        self.entry_placa = tk.Entry(root)
        self.entry_placa.pack()

        tk.Label(root, text="Marca").pack()
        self.entry_marca = tk.Entry(root)
        self.entry_marca.pack()

        tk.Label(root, text="Propietario").pack()
        self.entry_modelo = tk.Entry(root)
        self.entry_modelo.pack()

        tk.Button(root, text="Agregar", command=self.agregar).pack()
        tk.Button(root, text="Limpiar", command=self.limpiar).pack()

        self.tabla = ttk.Treeview(root, columns=("placa","marca","propietario"), show="headings")
        self.tabla.heading("placa", text="Placa")
        self.tabla.heading("marca", text="Marca")
        self.tabla.heading("propietario", text="Propietario")

        self.tabla.pack()

    def agregar(self):

        placa = self.entry_placa.get()
        marca = self.entry_marca.get()
        propietario = self.entry_modelo.get()

        self.servicio.agregar_vehiculo(placa, marca, propietario)

        self.actualizar_tabla()
        self.limpiar()

    def actualizar_tabla(self):

        for fila in self.tabla.get_children():
            self.tabla.delete(fila)

        for v in self.servicio.listar_vehiculos():
            self.tabla.insert("", "end", values=(v.placa, v.marca, v.propietario))

    def limpiar(self):

        self.entry_placa.delete(0, tk.END)
        self.entry_marca.delete(0, tk.END)
        self.entry_modelo.delete(0, tk.END)
