def ordenar_tuplas_por_idade(lista_tuplas):
  return sorted(lista_tuplas, key=lambda x: x[1])

entrada = input()
tuplas = eval(entrada.strip())
print(ordenar_tuplas_por_idade(tuplas))