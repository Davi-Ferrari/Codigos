def mesclar_dicionários(dic1, dic2):
  dic1.update(dic2)
  return dic1

entrada=input()
dic1_str,dic2_str=entrada.split(';')
dic1=eval(dic1_str.strip())
dic2=eval(dic2_str.strip())

print(mesclar_dicionários(dic1, dic2))