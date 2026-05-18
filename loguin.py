#Sistema de loguin simples

#Usuarios cadastrados
usuario_correto = "Leandro"
senha_correta = "1234"
print("=== Sistema de Loguin===")

#Senha correta
usuario = input("Digite o usuario ")
senha = input("Digite sua senha ")

#Sistema de Verificação
if usuario == usuario_correto and senha == senha_correta:
            print("\nLoguin Realizado com sucesso")
            print(f"Bem-Vindo, {usuario}")

else:
        print("\nUsuário ou senha incorretos!")