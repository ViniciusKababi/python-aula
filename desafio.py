# lista de equipamentos

equipamentos = [
    {"nome": "Equipamento 01", "temperatura":30},
    {"nome": "Equipamento 02", "temperatura":32},
    {"nome": "Equipamento 03", "temperatura":28},
    {"nome": "Equipamento 04", "temperatura":35}
]

# Adicionando novos equipamentos
equipamentos.append ({"nome": "Equipamento 05", "temperatura":29}),
equipamentos.append ({"nome": "Equipamento 05", "temperatura":36}),

# Controle de temperatura
for equipamento in equipamentos:
    print("Estou analisando um equipamento...")

    if equipamento["temperatura"] >30:
        status = "ALERTA! temperatura elevada"
    else:

     status = "normal" 
    print(equipamento["nome"], "-", equipamento["temperatura"], "°C", "-", status)    

