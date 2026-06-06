# -*- coding: utf-8 -*-
# Configurações e constantes do jogo no estilo Atari

# Configurações da Tela
LARGURA_TELA = 800
ALTURA_TELA = 600
FPS = 60

# Definição de Cores (Paleta estilo Atari / Retro)
COR_FUNDO = (0, 0, 0)          # Preto absoluto
COR_TEXTO = (255, 255, 255)    # Branco para pontuação e textos
COR_PLAYER = (0, 255, 0)       # Verde brilhante clássico para a nave
COR_TIRO = (255, 255, 0)       # Amarelo para os projéteis
COR_ASTEROIDE = (255, 69, 0)   # Vermelho-alaranjado para os asteroides perigosos

# Configurações do Jogador (Nave)
VELOCIDADE_JOGADOR = 9  # Velocidade aumentada de 7 para 9
LARGURA_JOGADOR = 50
ALTURA_JOGADOR = 40

# Configurações do Dash Lateral do Jogador
VELOCIDADE_DASH = 22       # Velocidade de deslocamento rápido durante o dash
DURACAO_DASH = 150         # Duração do dash em milissegundos
COOLDOWN_DASH = 800        # Tempo de recarga do dash em milissegundos

# Configurações do Tiro (Bullet)
VELOCIDADE_TIRO = 10
LARGURA_TIRO = 6
ALTURA_TIRO = 15

# Configurações dos Asteroides
VELOCIDADE_MIN_ASTEROIDE = 2
VELOCIDADE_MAX_ASTEROIDE = 6
LARGURA_MIN_ASTEROIDE = 30
LARGURA_MAX_ASTEROIDE = 60
INTERVALO_SPAWN_ASTEROIDE = 1000  # Milissegundos entre o aparecimento de cada asteroide
