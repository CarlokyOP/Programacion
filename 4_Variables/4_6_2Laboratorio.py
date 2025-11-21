tanque_a: str = imput(Ingrese los litros purificados en el tanque A)
tanque_a  = float(tanque_a)

#tanque_a = float 
tanque_b: str = imput(Ingrese los litros purificados en el tanque B)
tanque_b  = float(tanque_b)

total_produccion: float = tanque_a + tanque_b
print("Producción total de litros purificados:",total_produccion)