# -*- coding: utf-8 -*-
import pygame
import random
from constants import (
    LARGURA_TELA, ALTURA_TELA, COR_PLAYER, COR_TIRO, COR_ASTEROIDE,
    VELOCIDADE_JOGADOR, LARGURA_JOGADOR, ALTURA_JOGADOR,
    VELOCIDADE_TIRO, LARGURA_TIRO, ALTURA_TIRO,
    VELOCIDADE_MIN_ASTEROIDE, VELOCIDADE_MAX_ASTEROIDE,
    LARGURA_MIN_ASTEROIDE, LARGURA_MAX_ASTEROIDE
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

    def update(self):
        """
        Atualiza a posição do jogador com base nas teclas pressionadas.
        Garante que a nave permaneça dentro dos limites da tela.
        """
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT]:
            self.rect.x += self.speed
            
        # Limita a movimentação para não ultrapassar as bordas laterais da tela
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > LARGURA_TELA:
            self.rect.right = LARGURA_TELA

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
