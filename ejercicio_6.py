#6.	Lea la cantidad de dinero correspondiente a una compra y calcule el valor del IVA (19%), y el valor total de la factura, si al valor de la compra se le autoriza un descuento del 10% (antes de aplicarle el IVA).


compra = float(input("Escriba el valor de la compra: "))

valor_con_descuento = compra - (compra * 0.10)
valor_iva = valor_con_descuento * 0.19
total_factura = valor_con_descuento + valor_iva


print("Valor de la compra con descuento:", valor_con_descuento)
print("Valor del IVA:", valor_iva)
print("Valor total de la factura:", total_factura)