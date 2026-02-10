#Un estudiante realiza un préstamo a un plazo de 5 años, donde la tasa fija de interés es del 5% anual, se debe #solicitar el monto del préstamo y se desea calcular la siguiente información. 

#• Cuanto dinero se ha pagado de intereses en un año. 
#• Cuanto dinero se ha pagado de intereses en el tercer trimestre del año. 
#• Cuanto dinero se ha pagado de intereses en el primer mes. 
#• Cuanto dinero se paga en total del préstamo solicitado incluyendo intereses. 


monto_prestamo = float(input("Ingrese el monto del préstamo: "))

tasa_anual = 0.05   
plazo = 5           


interes_anual = monto_prestamo * tasa_anual
interes_trimestre = interes_anual / 4
interes_mes = interes_anual / 12
interes_total_5años = interes_anual * plazo

total_pagar = monto_prestamo + interes_total_5años


print("\n--- Detalle del préstamo ---")
print("Monto del préstamo:", monto_prestamo)
print("Interés en un año:", interes_anual)
print("Interés en el tercer trimestre:", interes_trimestre)
print("Interés en el primer mes:", interes_mes)
print("Total a pagar en 5 años (capital + intereses):", total_pagar)