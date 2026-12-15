         
Ana = {
    "nome": "Ana",

    "idade": 28,
    "cidade": "Salvador",
    "profissão": "Desenvolvedora"
}

Carlos = {
    "nome": "Carlos",
    "idade": 31,

    "cidade": "São Paulo",
    "profissão": "Analista"
}

Bia = {
    "nome": "Bia",
    "idade": 25,
    "cidade": "Minas Gerais",
    "profissão": "Estagiária"
}




pessoas=("profissão") 

# criando a lista com os três dicionários
pessoas = [Ana, Carlos, Bia]


print(pessoas[0]) #Ana
print(pessoas[1]) #Carlos
print(pessoas[2]) #Bia

# acessando as informações específicas
print(pessoas[0]["nome"])
print(pessoas[1]["nome"])
print(pessoas[2]["nome"])

print(pessoas[0]["profissão"])
print(pessoas[1]["profissão"])
print(pessoas[2]["profissão"])

#verificando o tipo de variável 
print(type(pessoas))




