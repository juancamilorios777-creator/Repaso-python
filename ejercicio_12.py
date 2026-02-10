#12.	Un maestro desea saber qué porcentaje de hombres y qué porcentaje de mujeres hay en un grupo de alumnos.

hombres = int(input("La cantidad de hombres del grupo es: "))
mujeres = int(input("La cantidad de mujeres del grupo es: "))

suma = hombres + mujeres
hombres_porcentaje = (hombres / suma) * 100
mujeres_porcentaje = (mujeres / suma) * 100

print("El porcentaje de hombres en el grupo es: ", hombres_porcentaje, "%")
print("El porcentaje de mujeres en el grupo es: ", mujeres_porcentaje, "%")