import os
import csv # Importamos nosso "tradutor" de CSV

# Dicionário que irá guardar a contagem dos produtos (Passo futuro)
contagem_produtos = {} 

# --- A parte que você já construiu ---
caminho_da_pasta = 'vendas_cafeteria'
lista_de_arquivos = os.listdir(caminho_da_pasta)

print(f"Iniciando processamento na pasta: '{caminho_da_pasta}'")
print("-" * 30) # Apenas um separador visual

for nome_do_arquivo in lista_de_arquivos:
    if nome_do_arquivo.endswith('.csv'):
        print(f"Processando arquivo: {nome_do_arquivo}...")
        
        # Monta o caminho completo de forma segura
        caminho_completo = os.path.join(caminho_da_pasta, nome_do_arquivo)

        # --- SUA TAREFA COMEÇA AQUI ---
        # Agora, vamos ler o arquivo usando o módulo CSV
        
        # 1. Abra o arquivo no modo de leitura 'r'
        #    O 'with' garante que o arquivo será fechado automaticamente.
        with open(caminho_completo, mode='r', encoding='utf-8') as arquivo:
            
            # 2. Crie um "leitor" de CSV a partir do arquivo
            #    Substitua 'None' pela função correta do módulo 'csv'
            leitor_csv = csv.reader(arquivo) 
            next(leitor_csv)
            # 3. O leitor_csv é um objeto "iterável". Podemos passar por ele com um loop.
            #    Cada 'linha' será uma lista de colunas.
            for linha in leitor_csv:
                nome_do_produto = linha[0] 
                
                # Dentro do 'for linha in leitor_csv:'

                # Lógica de contagem corrigida:
                if nome_do_produto in contagem_produtos:
                # Se já existe, incrementa o valor (a contagem)
                    contagem_produtos[nome_do_produto] += 1
                else:
                # Se é a primeira vez, cria a chave com o valor inicial 1
                    contagem_produtos[nome_do_produto] = 1
                # Por enquanto, apenas imprima a linha para vermos o que tem dentro
                

    else:
        print(f"Atenção: Arquivo '{nome_do_arquivo}' ignorado.")

print("-" * 30)
print("Processamento concluído.")
print("Resultado final da contagem:")
print(contagem_produtos) 