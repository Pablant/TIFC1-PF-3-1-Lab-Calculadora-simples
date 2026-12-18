#criando as ferramentas necessarias para a logica
# continuar = input("gostaria de continuar ? Digite s para continuar e n: ")
# print(continuar)
# if continuar == "s" :
#     print("continuou")
# elif continuar == "n" :
#     print("não continuou")

# while continuar == "s" :
#  print("calcuadora encerrada")
# primeiro_numero = int(input(str("Digite um numero: ")))
# # print(primeiro_numero)
# segundo_numero = int(input(str("Digite um numero: ")))
# # print(segundo_numero)
# somar = primeiro_numero + segundo_numero
# # print(somar)
# subtrair = primeiro_numero - segundo_numero
# # print(subtrair)
# multiplicar = primeiro_numero * segundo_numero
# # print(multiplicar)
# dividir = primeiro_numero / segundo_numero
# # print(dividir)


# print("=== CALCULADORA ===")
# print("1 - Adição")
# print("2 - Subtração")
# print("3 - Multiplicação")
# print("4 - Divisão")
# opcoes = int(input("Qual operação gostaria de realizar ? "))

# if opcoes == 1 :
#     print("resultado: " + str(somar))
# elif opcoes == 2 :
#     print("resultado: " + str(subtrair))
# elif opcoes == 3 :
#     print("resultado: " + str(multiplicar))
# elif opcoes == 4 :
#     print("resultado: " + str(dividir))
# else :
#  print("Operação invalida")


# continuar = input("gostaria de continuar ? Digite s para continuar e n: ")

# if continuar == "s" :
#     print("=== CALCULADORA ===")
#     print("1 - Adição")
#     print("2 - Subtração")
#     print("3 - Multiplicação")
#     print("4 - Divisão")
#     opcoes = int(input("Qual operação gostaria de realizar ? "))

#     primeiro_numero = int(input(str("Digite um numero: ")))
#     segundo_numero = int(input(str("Digite um numero: ")))

#     # somar = primeiro_numero + segundo_numero
#     subtrair = primeiro_numero - segundo_numero
#     multiplicar = primeiro_numero * segundo_numero
#     dividir = primeiro_numero / segundo_numero

#     if opcoes == 1 :
#         somar = primeiro_numero + segundo_numero
#         print("resultado: " + str(somar))
#     elif opcoes == 2 :
#          print("resultado: " + str(subtrair))
#     elif opcoes == 3 :
#          print("resultado: " + str(multiplicar))
#     elif opcoes == 4 :
#          print("resultado: " + str(dividir))
#     else :
#          print("Opção invalida")
# continuar = input("deseja realizar outra operação ?")
#     if continuar == "s" :
#          print("quis continuar")
#     elif continuar == "n" :
#          print("Calculadora encerrada")
# elif continuar == "n" :
#      print("Calculadora encerrada")
# else :
#      continuar
continuar = "s"
while continuar == "s" :
        print("=== CALCULADORA ===")
        print("1 - Adição")
        print("2 - Subtração")
        print("3 - Multiplicação")
        print("4 - Divisão")
        opcoes = int(input("Qual operação gostaria de realizar ? "))
        primeiro_numero = float(input("Digite o primeiro numero: "))
        segundo_numero = float(input("Digite o segundo numero: "))

        if opcoes == 1 :
            adicao = primeiro_numero + segundo_numero
            print("Resultado: " + str(adicao))
        elif opcoes == 2 :
            subtrair = primeiro_numero - segundo_numero
            print("Resultado: " + str(subtrair))
        elif opcoes == 3 :
            multiplicar = primeiro_numero * segundo_numero
            print("Resultado: " + str(multiplicar))
        elif opcoes == 4 :
            if segundo_numero == 0 :
                print("Não é possível dividir por zero.")
            
            else: 
                dividir = primeiro_numero / segundo_numero
                print("Resultado: " + str(dividir))
        else :
             print("Operação inválida.")
        # elif segundo_numero == 0 :
        #         print("Não e possivel dividr por Zero")
        continuar = input("deseja realizar outra operação? digite s para continuar e n para finalizar ")

print("calculadora finalizada")

     
