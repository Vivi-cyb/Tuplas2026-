# Exercício 1: Sistema de Cadastro de Produtos
# Nível 1 - Loop + Condicional + Acumuladores

produtos = []

print("=" * 50)
print("SISTEMA DE CADASTRO DE PRODUTOS")
print("=" * 50)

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
    print("\n" + "=" * 50)
    print("RESUMO DO CADASTRO")
    print("=" * 50)
    
    # Total de produtos
    total_produtos = len(produtos)
    print(f"\n📦 Total de produtos: {total_produtos}")
    
    # Soma e média
    soma_precos = sum(p["preco"] for p in produtos)
    media_precos = soma_precos / total_produtos
    
    print(f"💰 Soma total: R$ {soma_precos:.2f}")
    print(f"📊 Média de preços: R$ {media_precos:.2f}")
    
    # Produto mais caro
    produto_caro = max(produtos, key=lambda p: p["preco"])
    print(f"🏆 Produto mais caro: {produto_caro['nome']} (R$ {produto_caro['preco']:.2f})")
    
    # Produtos acima de R$100
    caros = [p for p in produtos if p["preco"] > 100]
    print(f"⭐ Produtos acima de R$100: {len(caros)}")
    
    # Listar todos
    print("\n📝 Produtos cadastrados:")
    for i, p in enumerate(produtos, 1):
        print(f"  {i}. {p['nome']:<30} R$ {p['preco']:>8.2f}")
