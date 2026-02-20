#1. Crear una clase llamada CuentaBancaria
class CuentaBancaria:
    def __init__(self, titular, numero_cuenta, saldo):
        self.titular = titular
        self.numero_cuenta = numero_cuenta
        self.saldo = saldo

    #metodos
    def mostrar_info(self):
        print(f"nombre del titular {self.titular}  | cuenta: {self.numero_cuenta} | saldo: {self.saldo}")

    def depositar(self, monto):
        self.saldo += monto
        print(f"se deposito con exito y su saldo es: {self.saldo}")
    def retirar(self, monto):
        if monto <= self.saldo:
            self.saldo -= monto
        else:
            print("saldo insuficiente")
#3. crear una lista vacia
cuentas=[]

#4. crear funciones

def crear_cuenta():
    nombre = input("nombre del titular: ")
    numero = input("numero de cuenta: ")
    saldo_inicial= float(input("saldo inicial: "))

    cuenta_nueva = CuentaBancaria(nombre, numero, saldo_inicial)
    cuentas.append(cuenta_nueva)
    print("la cuenta fue creada con exito")
def mostrar_cuenta():
    if not cuentas:
        print("no se encuntro ninguna cuenta coincidente")
    else:
        for c in cuentas:
            c.mostrar_info()

def realizar_deposito():
    num = input("ingrese su numero de cuenta: ")
    for c in cuentas:
        if c.numero_cuenta == num:
            monto = float(input("ingrese monto a depositar: "))
            c.depositar(monto)
            return
    print("la cuenta no existe")

def realizar_retiro():
    num = input("ingrese su numero de cuenta: ")
    for c in cuentas:
        if c.numero_cuenta == num:
            monto = float(input("ingrese monto a retirar: "))
            c.retirar(monto)
            return
    print("la cuenta no existe")

def menu():
    while True:
        print("------------------------MENU DE BANCO--------------------")
        print("1. CREAR CUENTA")
        print("2. MOSTRAR CUENTA")
        print("3. DEPOSITAR DINERO")
        print("4. RETIRAR DINERO")
        print("5. SALIR")
        
        opcion = input("elija la opcion que requiera: ")
        if opcion == "1":
                crear_cuenta()
        elif opcion == "2":
                mostrar_cuenta()
        elif opcion == "3":
                realizar_deposito()
        elif opcion == "4":
                realizar_retiro()
        elif opcion == "5":
            break
menu()    
            


    




