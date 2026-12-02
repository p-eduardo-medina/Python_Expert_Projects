def coins_div(lst):
	p=[sum(lst)//3]*3
	for i in sorted(lst,reverse=True): #ordenar los numeros inversamente para que los mas grandes se vayan primero
		if  i-p[0]==0: #Checar si una entrada ya es cero
			p[0]-=i
		elif i-p[1]==0:
			p[1]-=i
		elif i-p[2]==0:
			p[2]-=i
		else:
			p[2]-=i #Sino, restar el valor mas grande a la ultima entrada
		p.sort() # Ordenar la lista para que el valor mas grande siempre este al final
	return p[0]==p[2] #Checar si el valor mas grande es igual al valor mas pequeño, si es asi, significa que los tres valores son iguales y se puede dividir en tres partes iguales


print(f'{coins_div([1, 2, 3, 2, 2, 2, 3])} ➞ True')
print(f'{coins_div([5, 3, 10, 1, 2])} ➞ False')
print(f'{coins_div([2, 4, 3, 2, 4, 9, 7, 8, 6, 9])} ➞ True')