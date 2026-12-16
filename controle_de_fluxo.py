# Controle de temperatura

temperatura = int(input("Qual é a temperatura "))


if temperatura >= 85:
        print("ALERTA: Alta temperatura!")
    
else:
        print("A temperatura está normal.")
        temperatura = int(input("Digte a temperatura da máquina:"))

while temperatura < 85:
        print("monitorando equipamento", temperatura)
        temperatura +=15

print("temperatura elevada!")

Sensores = {
"Sensor": 1,
"Sensor": 2,
"Sensor": 3,
"Sensor": 4,
}

#criando lista de Sensores
Sensores = [
        {"Sensor":  1, "temperatura" : 65},
        {"Sensor":  2,  "temperatura" : 70},
        {"Sensor":  3, "temperatura" : 80},
        {"Sensor":  4, "temperatura" : 120}
]

# Adicionando novos sensores
Sensores.append ({"Sensor": 5, "temperatura" :130})
Sensores.append ({"Sensor": 6, "temperatura" :140})
Sensores.append ({"Sensor": 7, "temperatura" :160})


# Exibindo e monitorando os sensores
for Sensor in Sensores:
        print("Sensor" , Sensor["Sensor"])
        print("Temperatura", Sensor["temperatura"])
        if Sensor["temperatura"] >=85:
         print("ALERTA: Temperatura elevada!")
else:
         print("Temperatura normal.")

print("----------------")
print("Monitoramento finalizado")