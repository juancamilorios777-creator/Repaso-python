#11.	Un alumno desea saber cuál será su calificación final en la materia de Algoritmos.  Dicha calificación se compone de los siguientes porcentajes:
#	55% del promedio de sus tres calificaciones parciales.
# 	30% de la calificación del examen final. 
#	15% de la calificación de un trabajo final
	

nota1 = float(input("Escriba la primera nota: "))
nota2 = float(input("Escriba la segunda nota: "))
nota3 = float(input("Escriba la tercera nota "))
nota_examen_final = float(input("Escriba la nota del examen final: "))
nota_trabajo_final = float(input("Escriba la nota del trabajo final "))


Nota_promedio = (nota1 + nota2 + nota3) / 3 
Nota_ponderada = Nota_promedio * 0.55
nota_examen_pondera = nota_examen_final * 0.30
nota_trabajo_ponderada = nota_trabajo_final * 0.15

Calificacion_final = Nota_ponderada + nota_examen_pondera + nota_trabajo_ponderada

print("la nota del trabajo final es: ", nota_trabajo_ponderada)
print("La nota del examen final es: ", nota_examen_pondera)
print("La nota del 55 porciento es: ", Nota_ponderada)
print("La nota final es: ", Calificacion_final)
