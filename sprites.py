# -*- coding: utf-8 -*-
import pygame
import random
from constants import (
    LARGURA_TELA, ALTURA_TELA, COR_PLAYER, COR_TIRO, COR_ASTEROIDE,
    VELOCIDADE_JOGADOR, LARGURA_JOGADOR, ALTURA_JOGADOR,
    VELOCIDADE_TIRO, LARGURA_TIRO, ALTURA_TIRO,
    VELOCIDADE_MIN_ASTEROIDE, VELOCIDADE_MAX_ASTEROIDE,
    LARGURA_MIN_ASTEROIDE, LARGURA_MAX_ASTEROIDE,
    VELOCIDADE_DASH, DURACAO_DASH, COOLDOWN_DASH
)

class Player(pygame.sprite.Sprite):
    """
    Representa a nave controlada pelo jogador.
    Desenha um triângulo verde clássico estilo retro.
    """
    def __init__(self):
        super().__init__()
        # Cria uma superfície transparente para desenhar a nave
        self.image = pygame.Surface((LARGURA_JOGADOR, ALTURA_JOGADOR), pygame.SRCALPHA)
        
        # Desenha a nave como um triângulo apontado para cima (estilo retro)
        pontos_nave = [
            (LARGURA_JOGADOR // 2, 0),                       # Topo (ponta)
            (0, ALTURA_JOGADOR),                             # Canto inferior esquerdo
            (LARGURA_JOGADOR, ALTURA_JOGADOR)                # Canto inferior direito
        ]
        pygame.draw.polygon(self.image, COR_PLAYER, pontos_nave)
        
        self.rect = self.image.get_rect()
        # Posiciona a nave centralizada na parte inferior da tela
        self.rect.centerx = LARGURA_TELA // 2
        self.rect.bottom = ALTURA_TELA - 20
        
        # Armazena a velocidade da nave
        self.speed = VELOCIDADE_JOGADOR

        # Atributos para controle do Dash Lateral
        self.em_dash = False              # Indica se a nave está no meio de um dash
        self.ultimo_dash = 0              # Tempo do último dash (em ms)
        self.direcao_dash = 0             # Direção atual do dash: -1 (esquerda), 1 (direita)
        self.tempo_inicio_dash = 0        # Tempo de início do dash atual (em ms)
        self.ultima_direcao = 1           # Guarda a última direção horizontal (-1 ou 1)
        self.velocidade_dash = VELOCIDADE_DASH
        self.duracao_dash = DURACAO_DASH
        self.dash_cooldown = COOLDOWN_DASH

    def update(self):
        """
        Atualiza a posição do jogador com base nas teclas pressionadas ou no dash ativo.
        Garante que a nave permaneça dentro dos limites horizontais da tela.
        """
        tempo_atual = pygame.time.get_ticks()
        
        # Processa o movimento especial do dash
        if self.em_dash:
            if tempo_atual - self.tempo_inicio_dash < self.duracao_dash:
                self.rect.x += self.direcao_dash * self.velocidade_dash
            else:
                self.em_dash = False
        else:
            # Movimentação padrão da nave
            keys = pygame.key.get_pressed()
            if keys[pygame.K_LEFT]:
                self.rect.x -= self.speed
                self.ultima_direcao = -1
            elif keys[pygame.K_RIGHT]:
                self.rect.x += self.speed
                self.ultima_direcao = 1
            
        # Garante que o jogador não ultrapasse os limites da tela
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > LARGURA_TELA:
            self.rect.right = LARGURA_TELA

    def ativar_dash(self):
        """
        Tenta ativar o dash lateral da nave caso o cooldown já tenha passado.
        Define a direção com base no input atual ou na última direção percorrida.
        """
        tempo_atual = pygame.time.get_ticks()
        if tempo_atual - self.ultimo_dash >= self.dash_cooldown and not self.em_dash:
            keys = pygame.key.get_pressed()
            direcao = 0
            if keys[pygame.K_LEFT]:
                direcao = -1
            elif keys[pygame.K_RIGHT]:
                direcao = 1
                
            # Caso o jogador esteja parado, o dash ocorre na última direção de movimento
            if direcao == 0:
                direcao = self.ultima_direcao
                
            self.em_dash = True
            self.direcao_dash = direcao
            self.tempo_inicio_dash = tempo_atual
            self.ultimo_dash = tempo_atual

    def shoot(self):
        """
        Cria e retorna um novo projétil posicionado no topo da nave.
        """
        # O tiro sai do meio da ponta superior da nave
        return Bullet(self.rect.centerx, self.rect.top)


class Bullet(pygame.sprite.Sprite):
    """
    Representa o projétil disparado pela nave do jogador.
    Desenha um pequeno retângulo vertical amarelo.
    """
    def __init__(self, x, y):
        super().__init__()
        # Cria a superfície do tiro
        self.image = pygame.Surface((LARGURA_TIRO, ALTURA_TIRO))
        self.image.fill(COR_TIRO)
        
        self.rect = self.image.get_rect()
        # Define a posição inicial do tiro
        self.rect.centerx = x
        self.rect.bottom = y
        self.speed = VELOCIDADE_TIRO

    def update(self):
        """
        Move o tiro para cima. Remove-o se sair da tela.
        """
        self.rect.y -= self.speed
        # Se o tiro passar do topo da tela, ele é deletado
        if self.rect.bottom < 0:
            self.kill()


class Asteroid(pygame.sprite.Sprite):
    """
    Representa os asteroides inimigos que caem do topo da tela.
    Desenha formas geométricas simples de tamanhos e velocidades aleatórias.
    """
    def __init__(self):
        super().__init__()
        # Define um tamanho aleatório para o asteroide dentro dos limites
        self.tamanho = random.randint(LARGURA_MIN_ASTEROIDE, LARGURA_MAX_ASTEROIDE)
        
        # Cria uma superfície transparente para desenhar o asteroide
        self.image = pygame.Surface((self.tamanho, self.tamanho), pygame.SRCALPHA)
        
        # Desenha o asteroide (um polígono irregular para dar aparência de rocha espacial)
        raio = self.tamanho // 2
        pontos_asteroide = []
        num_vertices = 8
        for i in range(num_vertices):
            # Adiciona alguma variação no raio para dar o formato irregular retro
            distancia_raio = raio * random.uniform(0.7, 1.0)
            angulo = i * (2 * 3.14159 / num_vertices)
            x = raio + int(distancia_raio * pygame.math.Vector2(1, 0).rotate_rad(angulo).x)
            y = raio + int(distancia_raio * pygame.math.Vector2(1, 0).rotate_rad(angulo).y)
            pontos_asteroide.append((x, y))
            
        pygame.draw.polygon(self.image, COR_ASTEROIDE, pontos_asteroide)
        
        self.rect = self.image.get_rect()
        # Define uma posição X aleatória no topo da tela para iniciar a queda
        self.rect.x = random.randint(0, LARGURA_TELA - self.tamanho)
        self.rect.bottom = 0  # Começa logo acima da tela
        
        # Define uma velocidade aleatória para descida
        self.speed = random.randint(VELOCIDADE_MIN_ASTEROIDE, VELOCIDADE_MAX_ASTEROIDE)

    def update(self):
        """
        Move o asteroide para baixo. Ele será removido quando sair da tela
        ou se o jogo for reiniciado. No loop principal, também verificamos se ele passa do limite inferior.
        """
        self.rect.y += self.speed
        # Se o asteroide sair completamente pelo fundo da tela
        if self.rect.top > ALTURA_TELA:
            self.kill()


class DashTrail(pygame.sprite.Sprite):
    """
    Efeito visual de rastro (ghosting) verde clássico deixado pelo jogador durante o dash.
    Este sprite diminui sua transparência gradualmente (fade out) até desaparecer da tela.
    """
    def __init__(self, pos_centro, imagem_jogador):
        super().__init__()
        # Cria uma cópia da imagem atual da nave do jogador
        self.image = imagem_jogador.copy()
        
        # Define a opacidade inicial para torná-lo translúcido
        self.alpha = 150
        self.image.set_alpha(self.alpha)
        
        self.rect = self.image.get_rect(center=pos_centro)
        self.tempo_criacao = pygame.time.get_ticks()
        self.duracao = 200  # Duração total do rastro em milissegundos
        
    def update(self, *args, **kwargs):
        """
        Atualiza a opacidade do rastro com base no tempo decorrido.
        Remove o rastro quando a duração expirar.
        """
        tempo_atual = pygame.time.get_ticks()
        tempo_decorrido = tempo_atual - self.tempo_criacao
        
        if tempo_decorrido >= self.duracao:
            self.kill()
        else:
            # Calcula o fade out linear
            fator_fade = 1.0 - (tempo_decorrido / self.duracao)
            self.image.set_alpha(int(self.alpha * fator_fade))
