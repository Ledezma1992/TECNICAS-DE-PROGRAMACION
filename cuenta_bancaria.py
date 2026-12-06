class CuentaBancaria:
    "Clase que representa una cuenta bancaria del mundo real."

    def __init__(self, titular, numero_cuenta, tipo_cuenta, saldo_inicial=0.0):

        # Atributos de la clase (4 atributos)

        self.titular = titular
        self.numero_cuenta = numero_cuenta
        self.tipo_cuenta = tipo_cuenta
        self.saldo = saldo_inicial

    # Método 1: Depositar dinero

    def depositar(self, monto):
        if monto > 0:
            self.saldo += monto
            print(f"[Depósito exitoso] +${monto:.2f} en la cuenta de {self.titular}.")
        else:
            print("[Error] El monto a depositar debe ser mayor a cero.")

    # Método 2: Retirar dinero

    def retirar(self, monto):
        if monto <= 0:
            print("[Error] El monto a retirar debe ser mayor a cero.")
        elif monto > self.saldo:
            print(f"[Fondos insuficientes] {self.titular} intentó retirar ${monto:.2f}, pero su saldo es ${self.saldo:.2f}.")
        else:
            self.saldo -= monto
            print(f"[Retiro exitoso] -${monto:.2f} de la cuenta de {self.titular}.")

    # Método 3: Mostrar información completa de la cuenta

    def mostrar_estado(self):
        print("-" * 45)
        print(f"Titular:         {self.titular}")
        print(f"Nro. de Cuenta:  {self.numero_cuenta}")
        print(f"Tipo de Cuenta:  {self.tipo_cuenta}")
        print(f"Saldo Actual:    ${self.saldo:.2f}")
        print("-" * 45)


# Ejecución del programa (Creación de objetos)

if __name__ == "__main__":
    # Creación del primer objeto (instancia 1)
    cuenta_1 = CuentaBancaria("Robinson Rojas", "2204589102", "Ahorros", 600.00)

    # Creación del segundo objeto (instancia 2)
    cuenta_2 = CuentaBancaria("Juan Soto", "2209874321", "Corriente", 1300.50)

    # Uso de los métodos con el primer objeto
    print("\n--- OPERACIONES CUENTA 1 ---")
    cuenta_1.mostrar_estado()
    cuenta_1.depositar(250.00)
    cuenta_1.retirar(100.00)
    cuenta_1.mostrar_estado()

    # Uso de los métodos con el segundo objeto
    print("\n--- OPERACIONES CUENTA 2 ---")
    cuenta_2.mostrar_estado()
    cuenta_2.retirar(1500.00)  # Prueba de fondos insuficientes
    cuenta_2.retirar(300.50)
    cuenta_2.mostrar_estado()