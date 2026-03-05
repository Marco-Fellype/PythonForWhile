# Iniciamos um laço for que vai contar de 10 até 1
for segundos in range(10, 0, -1):  
    # Verificamos se o número atual (segundos) é par
    if segundos % 2 == 0: 
        # Se for par, exibimos uma mensagem específica
        print(f"Faltam apenas {segundos} segundos - Não perca essa oportunidade!")
    else: 
        # Se for ímpar, exibimos uma mensagem diferente
        print(f"A contagem continua: {segundos} segundos restantes.")

# Após a contagem, exibimos a mensagem final
print("Aproveite a promoção agora!")