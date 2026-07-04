# Exercício 2: Jogo de Adivinhação Melhorado
# Nível 2 - Loop + Condicional + Lógica + Validação
# Versão 2: Estatísticas globais e dicas

import random

# Variáveis globais para estatísticas
estatisticas = {
    "jogos_totais": 0,
    "jogos_ganhos": 0,
    "tentativas_totais": 0,
    "melhor_resultado": float('inf')
}

def jogar():
    """Função principal do jogo"""
    global estatisticas
    
    numero_secreto = random.randint(1, 100)
    tentativas = 0
    max_tentativas = 7
    historico = []
    
    print("\n" + "=" * 60)
    print(" " * 15 + "🎮 JOGO DE ADIVINHAÇÃO 🎮")
    print("=" * 60)
    print(f"\nPense em um número entre 1 e 100!")
    print(f"Você tem {max_tentativas} tentativas para acertar.")
    print(f"💡 Dica: Comece pelo meio (50)!\n")
    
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
                
                # Atualizar estatísticas
                estatisticas["jogos_totais"] += 1
                estatisticas["jogos_ganhos"] += 1
                estatisticas["tentativas_totais"] += tentativas
                estatisticas["melhor_resultado"] = min(estatisticas["melhor_resultado"], tentativas)
                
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
    
    # Atualizar estatísticas
    estatisticas["jogos_totais"] += 1
    estatisticas["tentativas_totais"] += tentativas
    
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
            mostrar_estatisticas()
            print("\n👋 Obrigado por jogar! Até logo!\n")
            break
        else:
            print("⚠️ Resposta inválida! Digite 's' ou 'n'.")

def mostrar_estatisticas():
    """Exibe as estatísticas gerais do jogador"""
    global estatisticas
    
    if estatisticas["jogos_totais"] == 0:
        print("\nNenhum jogo foi jogado ainda.")
        return
    
    print("\n" + "=" * 60)
    print(" " * 18 + "📊 SUAS ESTATÍSTICAS 📊")
    print("=" * 60)
    print(f"🎮 Total de jogos: {estatisticas['jogos_totais']}")
    print(f"🏆 Jogos ganhos: {estatisticas['jogos_ganhos']}")
    taxa_vitoria = (estatisticas["jogos_ganhos"] / estatisticas["jogos_totais"]) * 100
    print(f"📈 Taxa de vitória: {taxa_vitoria:.1f}%")
    
    if estatisticas["jogos_ganhos"] > 0:
        media_tentativas = estatisticas["tentativas_totais"] / estatisticas["jogos_ganhos"]
        print(f"⭐ Melhor resultado: {estatisticas['melhor_resultado']} tentativas")
        print(f"📊 Média de tentativas (vitórias): {media_tentativas:.1f}")
    
    print("=" * 60)

# Executar o jogo
if __name__ == "__main__":
    menu_principal()
