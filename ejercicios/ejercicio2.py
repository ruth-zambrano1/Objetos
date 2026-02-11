class Pedido:
    def __init__(self, cliente, valor_pedido, costo_envio, distancia_km):
        self.__cliente = cliente
        self.__valor_pedido = valor_pedido
        self.__costo_envio = costo_envio
        self.__distancia_km = distancia_km

        if self.__distancia_km > 10:
            self.__costo_envio += 10000

    def get_cliente(self):
        return self.__cliente

    def get_valor_pedido(self):
        return self.__valor_pedido

    def get_costo_envio(self):
        return self.__costo_envio

    def get_distancia_km(self):
        return self.__distancia_km

    def set_cliente(self, cliente):
        self.__cliente = cliente

    def set_valor_pedido(self, valor):
        self.__valor_pedido = valor

    def set_costo_envio(self, costo):
        self.__costo_envio = costo

    def set_distancia_km(self, distancia):
        self.__distancia_km = distancia

    def aplicar_descuento(self):
        if self.__valor_pedido > 100000:
            self.__valor_pedido *= 0.9  

    def calcular_total(self):
        return self.__valor_pedido + self.__costo_envio

    def mostrar_factura(self):
        print("\n Factura")
        print("---------------------------")
        print(f"Cliente: {self.__cliente}")
        print(f"Valor del pedido: ${self.__valor_pedido:,.0f}")
        print(f"Costo de envío: ${self.__costo_envio:,.0f}")
        print(f"Distancia: {self.__distancia_km} km")
        print(f"TOTAL A PAGAR: ${self.calcular_total():,.0f}")
        print("---------------------------")


try:
    cliente = input("Ingrese el nombre del cliente: ")
    valor_pedido = float(input("Ingrese el valor del pedido: "))
    costo_envio = float(input("Ingrese el costo del envío: "))
    distancia = float(input("Ingrese la distancia en km: "))

    pedido = Pedido(cliente, valor_pedido, costo_envio, distancia)
    pedido.aplicar_descuento()
    pedido.mostrar_factura()

except ValueError:
    print(" Error: Ingrese solo valores numéricos válidos.")