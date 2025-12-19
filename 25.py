anoatual = int(input("Informe o ano atual: "))
ano_nasc = int(input("Informe o seu ano de nascimento: "))
idade = anoatual - ano_nasc
anovoto = ano_nasc+18

if idade >=18:
    print(f"Voce tem ou fará {idade} anos, voce já pode votar!")
elif idade==1:
    print(f"Voce tem apenas {idade} ano, voce não pode votar!\n Voce podera votar a partir de {anovoto}.")
elif idade==0:
    print(f"Voce ainda nem chegou a nascer!")
else:
    print(f"Voce tem ou fara {idade} anos, voce não pode votar!\n Voce podera votar a partir de {anovoto}.")   