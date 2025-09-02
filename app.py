from tkinter import *
from tkinter import ttk
from GetData import GetData
import threading

class Interface:
    def execute(self):
        window = Tk()

        window.title("Automacao Google Maps + Selenium + Tkinter ")
        window.geometry("700x500+100+0")

        self.text_distancia = Label(window, text="0")
        self.text_distancia.pack()

        label_from = Label(window, text="De:")
        label_from.pack()

        self.input_from = ttk.Entry(window)
        self.input_from.pack()

        label_from_region = Label(window, text="Estado:")
        label_from_region.pack()


        self.input_from_region = ttk.Entry(window)
        self.input_from_region.pack()

        label_to = Label(window, text="Para:")
        label_to.pack()

        self.input_to = ttk.Entry(window)
        self.input_to.pack()

        label_to_region = Label(window, text="Estado:")
        label_to_region.pack()

        self.input_to_region = ttk.Entry(window)
        self.input_to_region.pack()


        button_buscar = ttk.Button(window, text="Buscar", command=lambda: threading.Thread(target=self.get).start())
        button_buscar.pack()


        window.mainloop()

    def get(self):
        from_city = "{},{}".format(self.input_from.get(), self.input_from_region.get())
        to_city = "{},{}".format(self.input_to.get(), self.input_to_region.get())
        distancia = GetData().get(from_city, to_city)
        self.text_distancia.config(text=distancia)

Interface().execute()



