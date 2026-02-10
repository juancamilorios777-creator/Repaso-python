#7.	Dada una cantidad de tiempo medida en horas, minutos y segundos, diga a cuántos segundos equivale.


horas = int(input("Escriba la cantidad de horas: "))
minutos = int(input("Escriba la cantidad de minutos: "))
segundos = int(input("Escriba la cantidad de segundos: "))


total_segundos = (horas * 3600) + (minutos * 60) + segundos


print("El tiempo total en segundos es:", total_segundos)