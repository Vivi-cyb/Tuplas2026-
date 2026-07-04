# Exercício 1: Sistema de Cadastro de Produtos
# Nível 1 - Loop + Condicional + Acumuladores
# Versão melhorada com mais validações e formatação

produtos = []

def formatar_moeda(valor):
    """Formata um valor para formato de moeda brasileira"""
    return f"R$ {valor:,.2f}".replace(",", ".")

print("=" * 60)
print(" " * 15 + "SISTEMA DE CADASTRO DE PRODUTOS")
print("=" * 60)

# Loop para cadastrar produtos
while True:
    print("\n[Digite 'sair' para finalizar]")
    nome = input("Nome do produto: ").strip()
    
    # Condição para sair
    if nome.lower() == "sair":
        if len(produtos) == 0:
            print("\nNenhum produto foi cadastrado.")
            break
        break
    
    # Validação do nome
    if not nome:
        print("❌ Nome inválido! Tente novamente.")
        continue
    
    # Validação do preço
    try:
        preco = float(input(f"Preço de {nome}: R$ "))
        if preco < 0:
            print("❌ Preço não pode ser negativo!")
            continue
    except ValueError:
        print("❌ Preço inválido! Digite um número.")
        continue
    
    # Adicionar produto à lista
    produtos.append({"nome": nome, "preco": preco})
    print(f"✅ Produto '{nome}' cadastrado com sucesso!")

# Exibir estatísticas
if len(produtos) > 0:
    print("\n" + "=" * 60)
    print(" " * 20 + "RESUMO DO CADASTRO")
    print("=" * 60)
    
    # Total de produtos
    total_produtos = len(produtos)
    print(f"\n📦 Total de produtos cadastrados: {total_produtos}")
    
    # Soma e média
    soma_precos = sum(p["preco"] for p in produtos)
    media_precos = soma_precos / total_produtos
    
    print(f"💰 Soma total: {formatar_moeda(soma_precos)}")
    print(f"📊 Média de preços: {formatar_moeda(media_precos)}")
    
    # Produto mais caro
    produto_caro = max(produtos, key=lambda p: p["preco"])
    print(f"🏆 Produto mais caro: {produto_caro['nome']} ({formatar_moeda(produto_caro['preco'])})")
    
    # Produtos acima de R$100
    caros = [p for p in produtos if p["preco"] > 100]
    percentual = (len(caros) / total_produtos) * 100
    print(f"⭐ Produtos acima de R$100: {len(caros)} ({percentual:.1f}%)")
    
    # Listar todos com formatação melhorada
    print("\n📝 Produtos cadastrados:")
    print("-" * 60)
    print(f"{'#':<4} {'Nome':<35} {'Preço':>15}")
    print("-" * 60)
    for i, p in enumerate(produtos, 1):
        print(f"{i:<4} {p['nome']:<35} {formatar_moeda(p['preco']):>15}")
    print("-" * 60)
