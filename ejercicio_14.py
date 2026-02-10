#14.	Se trata de escribir el algoritmo que permita emitir la factura correspondiente a una compra de varios artículos (4) determinados, del que se adquieren una o varias unidades. El IVA es del 19%.


cant_computador = int(input("Cantidad de computadores: "))
precio_computador = float(input("Precio unitario del computador: "))

cant_mouse = int(input("Cantidad de mouse: "))
precio_mouse = float(input("Precio unitario del mouse: "))

cant_ram = int(input("Cantidad de memorias RAM: "))
precio_ram = float(input("Precio unitario de la RAM: "))

cant_lampara = int(input("Cantidad de lámparas: "))
precio_lampara = float(input("Precio unitario de la lámpara: "))


subtotal_computador = cant_computador * precio_computador
subtotal_mouse = cant_mouse * precio_mouse
subtotal_ram = cant_ram * precio_ram
subtotal_lampara = cant_lampara * precio_lampara

subtotal = subtotal_computador + subtotal_mouse + subtotal_ram + subtotal_lampara


iva = subtotal * 0.19

total_factura = subtotal + iva

print("\n--- FACTURA ---")
print("Subtotal computadores:", subtotal_computador)
print("Subtotal mouse:", subtotal_mouse)
print("Subtotal RAM:", subtotal_ram)
print("Subtotal lámparas:", subtotal_lampara)
print("Subtotal general:", subtotal)
print("IVA (19%):", iva)
print("TOTAL A PAGAR:", total_factura)
