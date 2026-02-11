class UsuarioStreaming:
    def __init__(self, nombre, plan):
        self.nombre = nombre              
        self.plan = plan                  
        self.horasVistas = 0.0            
        self.peliculasVistas = 0          

    def verContenido(self, horas):
        if horas > 0:
            self.horasVistas += horas
            self.peliculasVistas += 1
        else:
            print(" Las horas deben ser mayores que cero")

    def calcularCostoMensual(self):
        if self.plan.lower() == "basico":
            return 19900
        elif self.plan.lower() == "estandar":
            return 29900
        elif self.plan.lower() == "premium":
            return 39900
        else:
            return 0

    def tipoUsuario(self):
        if self.horasVistas > 40:
            return "Usuario frecuente"
        else:
            return "Usuario casual"

    def mostrarResumen(self):
        print("\n RESUMEN DEL USUARIO ")
        print(f"Nombre: {self.nombre}")
        print(f"Plan: {self.plan.capitalize()}")
        print(f"Horas vistas: {self.horasVistas}")
        print(f"Películas vistas: {self.peliculasVistas}")
        print(f"Costo mensual: ${self.calcularCostoMensual()}")
        print(f"Tipo de usuario: {self.tipoUsuario()}")


def main():
    print("Bienvenido a la plataforma streaming")

    nombre = input("Ingrese su nombre: ")

    while True:
        plan = input("Ingrese su plan (Basico / Estandar / Premium): ").lower()
        if plan in ["basico", "estandar", "premium"]:
            break
        else:
            print(" Plan inválido. Intente nuevamente.")

    usuario = UsuarioStreaming(nombre, plan)

    while True:
        print("\n MENÚ")
        print("1. Ver contenido")
        print("2. Mostrar resumen")
        print("3. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            try:
                horas = float(input("Ingrese las horas vistas: "))
                usuario.verContenido(horas)
                print(" Contenido registrado correctamente")
            except ValueError:
                print(" Debe ingresar un número válido")

        elif opcion == "2":
            usuario.mostrarResumen()

        elif opcion == "3":
            print(" Gracias por usar la plataforma")
            break

        else:
            print(" Opción no válida")


if __name__ == "__main__":
    main() 