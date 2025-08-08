print('Sistema de reserva de Hoteles')
#informacion del hotel
vista_al_mar = True
tarifa_diaria = 250000

#pedido de datos al usuario
nombre_cliente = input('Nombre Cliente: ')
dias_estancia = int(input('Dia de estancia: '))

print(f'''*** Sistema de Reserva de Hoteles ***
Cliente: {nombre_cliente}
Dias de estancia: {dias_estancia}
Tarifa diaria: {tarifa_diaria}
Habitacion con vista al mar?: {vista_al_mar}''')