from datos import cargar_datos, filtrar_datos

datos, total = cargar_datos()
assert total == 48
assert len(datos) == 45
assert datos['id'].is_unique
assert not datos.isna().any().any()
assert len(datos[datos['estado'] == 'Pendiente']) == 17
assert len(datos[datos['estado'] == 'En proceso']) == 9
assert len(datos[datos['estado'] == 'Resuelto']) == 19
assert len(filtrar_datos(datos, 'Redes', 'Todas', 'Todos', '')) == 9
assert len(filtrar_datos(datos, 'Redes', 'Alta', 'Pendiente', '')) == 2
assert len(filtrar_datos(datos, 'Todas', 'Todas', 'Todos', 'IMPRESORA')) == 4
assert filtrar_datos(datos, 'Todas', 'Todas', 'Todos', 'inexistente123').empty
assert filtrar_datos(datos, 'Todas', 'Todas', 'Todos', '[').empty
print('Pruebas de datos y filtros correctas.')
