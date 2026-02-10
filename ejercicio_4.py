#4.	Dadas las 3 notas de un aprendiz, calcule la definitiva de la asignatura si la primera nota tiene un valor del 20%, la segunda del 30% y la última del 50%.

nota1 = float(input("Escriba la primera nota: "))
nota2 = float(input("Escriba la segunda nota: "))
nota3 = float(input("Escriba la tercera nota: "))

suma = (nota1 * 0.20) + (nota2 * 0.30) + (nota3 * 0.50) 
resultado_suma = suma 

print("La nota difinitiva es: ", resultado_suma )