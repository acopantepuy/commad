# 1. El Comando (La interfaz o clase base)
class Comando:
    def ejecutar(self):
        pass
# 2. El Receptor (El Chef: el que sabe hacer el trabajo real)
class Chef:
    def cocinar_hamburguesa(self):
        print("Chef: ¡Cocinando hamburguesa jugosa!")
    def preparar_ensalada(self):
        print("Chef: ¡Preparando ensalada fresca!")
# 3. Comandos Concretos (Las comandas específicas)
class ComandoHamburguesa(Comando):
    def __init__(self, chef):
        self.chef = chef
    def ejecutar(self):
        self.chef.cocinar_hamburguesa()
class ComandoEnsalada(Comando):
    def __init__(self, chef):
        self.chef = chef
    def ejecutar(self):
        self.chef.preparar_ensalada()
# 4. El Invocador (El Mesero: quien guarda las comandas y las manda al Chef)
class Mesero:
    def __init__(self):
        self.cola_de_pedidos = []
    def tomar_pedido(self, comando):
        self.cola_de_pedidos.append(comando)
        print(f"Mesero: Pedido anotado.")
    def enviar_pedidos(self):
        for comando in self.cola_de_pedidos:
            comando.ejecutar()
        self.cola_de_pedidos.clear() # Limpiamos la bandeja
# --- ¡A probarlo! ---
# Creamos al Chef
mi_chef = Chef()
# Creamos las comandas
pedido1 = ComandoHamburguesa(mi_chef)
pedido2 = ComandoEnsalada(mi_chef)
# El mesero toma los pedidos
mesero = Mesero()
mesero.tomar_pedido(pedido1)
mesero.tomar_pedido(pedido2)
# El mesero envía todo a la cocina cuando sea necesario
print("--- Momento de cocinar ---")
mesero.enviar_pedidos()