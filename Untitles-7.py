fat = 15000
custos = 5000
perc_impostos = 0.15
impostos = fat * perc_impostos
lucro = fat - custos - impostos
print("O lucro é: ", lucro)

margem = lucro / fat
print("A margem de lucro é: ", margem)
meta_atingida = margem >= 0.3
print("Meta de margem de lucro atingida: ", meta_atingida)