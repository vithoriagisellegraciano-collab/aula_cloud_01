#media trimestre aluno
n1= float(input("Digite sua primeira nota: "))
n2= float(input("Digite sua segunda nota: "))
n3= float(input("Digite sua terceira nota: "))
media = (n1+n2+n3)/3
print("Sua Média é:",round(media,2)) #arrendonda p/ duas casas decimais

if media <= 0:
#verifica se as notas são zero
    print("ERRO: Média inválida, verifique os valores digitados")

elif media >= 70:
    print("Parabéns! Você foi APROVADO!🎉")
elif media>= 50:
    print("Você está em RECUPERAÇÂO!SE ESFORCE! 💪")
else:
    print("REPROVADO!! Boa sorte ano que vem.😞")
