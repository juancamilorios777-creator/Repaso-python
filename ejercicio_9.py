#9.	Un vendedor recibe un sueldo base más un 10% extra por comisión de sus ventas, el vendedor desea saber cuánto dinero obtendrá por concepto de comisiones por las tres ventas que realiza en el mes y el total que recibirá en el mes tomando en cuenta su sueldo base y comisiones.


sueldo_base = float(input("Escriba el sueldo base del vendedor: "))
venta1 = float(input("Escriba el valor de la primera venta: "))
venta2 = float(input("Escriba el valor de la segunda venta: "))
venta3 = float(input("Escriba el valor de la tercera venta: "))


comision1 = venta1 * 0.10
comision2 = venta2 * 0.10
comision3 = venta3 * 0.10


comision_total = comision1 + comision2 + comision3


sueldo_total = sueldo_base + comision_total


print("La comisión por la primera venta es:", comision1)
print("La comisión por la segunda venta es:", comision2)
print("La comisión por la tercera venta es:", comision3)
print("La comisión total es:", comision_total)
print("El sueldo total del mes es:", sueldo_total)