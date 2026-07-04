# Exercício 2: Jogo de Adivinhação Melhorado
# Nível 2 - Loop + Condicional + Lógica + Validação

import random

def jogar():
    """Função principal do jogo"""
    numero_secreto = random.randint(1, 100)
    tentativas = 0
    max_tentativas = 7
    historico = []
    
    print("\n" + "=" * 60)
    print(" " * 15 + "🎮 JOGO DE ADIVINHAÇÃO 🎮")
    print("=" * 60)
    print(f"\nPense em um número entre 1 e 100!")
    print(f"Você tem {max_tentativas} tentativas para acertar.\n")
    
    while tentativas < max_tentativas:
        try:
            # Solicitar entrada do usuário
            entrada = input(f"Tentativa {tentativas + 1}/{max_tentativas} - Digite um número: ").strip()
            
            # Validar se é um número inteiro
            if not entrada.isdigit():
                print("❌ Entrada inválida! Digite um número inteiro.")
                continue
            
            numero = int(entrada)
            
            # Validar intervalo
            if numero < 1 or numero > 100:
                print("❌ O número deve estar entre 1 e 100!")
                continue
            
            # Incrementar tentativas
            tentativas += 1
            historico.append(numero)
            
            # Comparar com o número secreto
            if numero == numero_secreto:
                print("\n" + "🎉" * 30)
                print(f"🎉 PARABÉNS! Você acertou! 🎉")
                print("🎉" * 30)
                print(f"\n✅ Número secreto: {numero_secreto}")
                print(f"✅ Tentativas usadas: {tentativas}")
                
                # Calcular pontuação
                pontos = max(0, (max_tentativas - tentativas + 1) * 10)
                print(f"⭐ Pontuação: {pontos} pontos")
                
                return True
            
            elif numero < numero_secreto:
                print(f"📈 Muito BAIXO! Tente um número maior.")
                
            else:  # numero > numero_secreto
                print(f"📉 Muito ALTO! Tente um número menor.")
            
            # Mostrar feedback de tentativas restantes
            restantes = max_tentativas - tentativas
            if restantes > 0:
                print(f"Tentativas restantes: {restantes}\n")
        
        except Exception as e:
            print(f"❌ Erro: {e}")
            continue
    
    # Perder o jogo
    print("\n" + "❌" * 30)
    print(f"❌ GAME OVER! Você perdeu! ❌")
    print("❌" * 30)
    print(f"\n😢 O número correto era: {numero_secreto}")
    print(f"📍 Seu histórico de tentativas: {historico}")
    print(f"❌ Tentativas usadas: {tentativas}/{max_tentativas}")
    
    return False

def menu_principal():
    """Menu de controle do jogo"""
    while True:
        resultado = jogar()
        
        if resultado:
            pergunta = "\n🎮 Deseja jogar novamente? (s/n): "
        else:
            pergunta = "\n🎮 Deseja tentar novamente? (s/n): "
        
        resposta = input(pergunta).strip().lower()
        
        if resposta == 's':
            continue
        elif resposta == 'n':
            print("\n👋 Obrigado por jogar! Até logo!\n")
            break
        else:
            print("⚠️ Resposta inválida! Digite 's' ou 'n'.")

# Executar o jogo
if __name__ == "__main__":
    menu_principal()
