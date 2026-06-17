# ============================================================================
# ESTUDO DE CASO 2 - LÓGICA DE PROGRAMAÇÃO
# Fundamentos de Linguagem Python Para Construção de Game
# Jogo: Pedra, Papel e Tesoura (2 Jogadores)
# ============================================================================

# ----------------------------------------------------------------------------
# SEÇÃO 1: APRESENTAÇÃO E REGRAS DO JOGO
# ----------------------------------------------------------------------------

# A função print() exibe mensagens no console (saída padrão).
# Usamos para apresentar o jogo e suas regras ao usuário.
print("------------------------------------------------------")
print("--- Jogo Pedra, Papel e Tesoura (2 Jogadores) ---")
print("------------------------------------------------------")
print("Bem-vindos! Cada jogador deve escolher uma das opções.")

# Criamos uma tupla com as opções válidas do jogo.
# Tupla é uma estrutura imutável - ideal aqui porque as opções nunca mudam.
# Isso garante que ninguém possa modificar acidentalmente as opções durante o jogo.
opcoes_validas = ("pedra", "papel", "tesoura")

# A f-string (f"") permite inserir variáveis diretamente dentro da string.
# Mostramos ao usuário quais são as opções disponíveis.
print(f"Opções válidas: {opcoes_validas}")

# O operador "*" multiplica strings - criamos uma linha de separação visual.
# Isso melhora a legibilidade da interface no console.
print("-" * 25)

# ----------------------------------------------------------------------------
# SEÇÃO 2: COLETA DOS DADOS DE ENTRADA
# ----------------------------------------------------------------------------

# A função input() captura o que o usuário digita no teclado (entrada padrão).
# O texto dentro dos parênteses é o prompt exibido antes da entrada.
# Importante: input() SEMPRE retorna uma string, independente do que foi digitado.
jogada_jogador1_inicial = input("Jogador 1, digite sua jogada: ")
jogada_jogador2_inicial = input("Jogador 2, digite sua jogada: ")

# ----------------------------------------------------------------------------
# SEÇÃO 3: TRATAMENTO E NORMALIZAÇÃO DOS DADOS
# ----------------------------------------------------------------------------

# .lower() - Converte toda a string para minúsculas.
#   Por que fazer isso? Para evitar erro quando usuário digitar "Pedra" ou "PEDRA".
#   Transformamos tudo em minúsculo para padronizar a comparação.

# .strip() - Remove espaços em branco do início e fim da string.
#   Por que fazer isso? O usuário pode digitar " pedra " com espaços acidentais.
#   Removemos esses espaços para evitar erros de validação.

# Aplicamos ambos os métodos em sequência (encadeamento de métodos).
jogada_jogador1 = jogada_jogador1_inicial.lower().strip()
jogada_jogador2 = jogada_jogador2_inicial.lower().strip()

# Exibimos as jogadas normalizadas para confirmar o que foi capturado.
# Isso ajuda na depuração (debug) e na experiência do usuário.
print("-" * 25)
print(f"Jogador 1 escolheu: {jogada_jogador1}")
print(f"Jogador 2 escolheu: {jogada_jogador2}")
print("-" * 25)

# ----------------------------------------------------------------------------
# SEÇÃO 4: VALIDAÇÃO DAS JOGADAS
# ----------------------------------------------------------------------------

# Usamos o operador "not in" para verificar se a jogada NÃO está na tupla.
# O operador "in" verifica se um elemento existe em uma sequência (tupla, lista, etc).
# Combinamos duas verificações com "or" (OU lógico).
# 
# Explicação do operador "or": 
# Se UMA das condições for verdadeira, todo o if é executado.
# Isso significa: se jogador1 fez jogada inválida OU jogador2 fez jogada inválida.
if jogada_jogador1 not in opcoes_validas or jogada_jogador2 not in opcoes_validas:
    # Se entrou aqui, pelo menos um jogador digitou algo errado.
    print("Erro: Uma ou ambas as jogadas são inválidas! Por favor, use apenas 'pedra', 'papel' ou 'tesoura'.")

# ----------------------------------------------------------------------------
# SEÇÃO 5: LÓGICA PRINCIPAL DO JOGO (ESTRUTURA CONDICIONAL)
# ----------------------------------------------------------------------------

# Usamos estruturas elif (else if) para criar decisões encadeadas.
# O programa executa APENAS o primeiro bloco cuja condição for verdadeira.
# Isso é mais eficiente que usar vários ifs separados.

# CASO 1: VERIFICAÇÃO DE EMPATE
# -------------------------------
# O operador "==" compara igualdade entre duas variáveis.
# Se as jogadas forem idênticas, o jogo termina em empate.
# Não importa quais opções foram escolhidas, só importa que são iguais.
elif jogada_jogador1 == jogada_jogador2:
    print("Resultado: É um empate!")

# CASO 2: VERIFICAÇÃO DE VITÓRIA DO JOGADOR 1
# --------------------------------------------
# Agrupamos todas as 3 combinações que fazem o Jogador 1 vencer.
# Usamos "and" (E lógico) dentro de cada combinação: precisamos que ambas as 
# condições sejam verdadeiras para a combinação ser válida.
#
# Usamos "or" (OU lógico) entre as combinações: basta UMA das combinações 
# ser verdadeira para o Jogador 1 vencer.
#
# A barra invertida "\" no final da linha é o operador de continuação.
# Permite quebrar uma linha longa em várias linhas para melhor legibilidade.
elif (jogada_jogador1 == "pedra" and jogada_jogador2 == "tesoura") or \
     (jogada_jogador1 == "tesoura" and jogada_jogador2 == "papel") or \
     (jogada_jogador1 == "papel" and jogada_jogador2 == "pedra"):
    # Se qualquer uma das combinações acima for verdadeira, Jogador 1 vence.
    print("Resultado: Jogador 1 venceu! Parabéns!")

# CASO 3: VITÓRIA DO JOGADOR 2 (POR ELIMINAÇÃO)
# ----------------------------------------------
# Se não foi empate e o Jogador 1 não venceu, então o Jogador 2 venceu.
# Usamos "else" (senão) para capturar TODAS as outras possibilidades.
# Isso é possível porque só existem 3 resultados possíveis no jogo.
else:
    # Essa mensagem será exibida em qualquer outro cenário que não os anteriores.
    print("Resultado: Jogador 2 venceu! Parabéns!")

# ----------------------------------------------------------------------------
# SEÇÃO 6: FINALIZAÇÃO DO JOGO
# ----------------------------------------------------------------------------

# Mensagem final indicando que o jogo terminou.
# O "\n" é um caractere de escape que cria uma nova linha (pula uma linha).
# Isso melhora a formatação visual da saída.
print("\n--- Fim de Jogo ---")

# ============================================================================
# RESUMO DOS CONCEITOS UTILIZADOS NO CÓDIGO:
# ============================================================================
# 1. Variáveis - Armazenam dados (strings, tuplas)
# 2. Entrada/Saída - input() e print()
# 3. Manipulação de strings - .lower() e .strip()
# 4. Estruturas de dados - Tuplas (imutáveis)
# 5. Operadores de comparação - == (igual), != (diferente), in (pertence)
# 6. Operadores lógicos - and (E), or (OU), not (NÃO)
# 7. Estruturas condicionais - if, elif, else
# 8. f-strings - Formatação de strings com variáveis
# 9. Operador de continuação - \ (barra invertida)
# 10. Comentários - Documentação do código com #
# ============================================================================