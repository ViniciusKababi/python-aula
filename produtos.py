
# criar o primeiro dicionário
produto ={
"nome" : "teclado",


"preço"   :  120.50,


"categoria" : "Periféricos",


"estoque"   :   10,
}
#2 criar outros dicionários
mouse = {
          "nome": "mouse",

          "preço": 50.00,


          "categoria" : "Periféricos",

          }

monitor = {
          "nome":  "monitor",
          "preço": 500.00,


          "categoria" : "Periféricos",

          }

cpu = {
          "nome": "cpu",

        "preço": 2000.00,


          "categoria" : "Periféricos"
          }



#3 criar a lista depois dos dicionários

produtos = [produto, mouse, monitor, cpu]

print(produtos[1]) #mouse
print(produtos[2]) #monitor
print(produtos[3]) #cpu


# acessando as informações específicas 

print(produtos[0]["nome"])        
print(produtos[1]["nome"])          
print(produtos[2]["nome"])          
print(produtos[3]["nome"]) 


print(produtos[1]["preço"])

# alterar estoque do último produto
produtos[-1]["estoque"] = 9

#imprimir lista atualizada
print(produtos)

#verificando o tipo de variável 
print(type(produtos))


          
          
          
          
          






