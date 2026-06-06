# -*- coding: utf-8 -*-
# pyrefly: ignore [missing-import]
import pygame
import sys
from constants import (
    LARGURA_TELA, ALTURA_TELA, FPS, COR_FUNDO, COR_TEXTO,
    INTERVALO_SPAWN_ASTEROIDE
)
from sprites import Player, Asteroid, DashTrail

def main():
    """
    Função principal que inicializa o Pygame, gerencia o estado do jogo e o loop principal.
    """
    # Inicializa todos os módulos do Pygame
    pygame.init()
    
    # Define a resolução e o título da janela do jogo
    screen = pygame.display.set_mode((LARGURA_TELA, ALTURA_TELA))
    pygame.display.set_caption("Atari Space Asteroids 2D")
    
    # Objeto relógio para controlar a taxa de quadros por segundo (FPS)
    clock = pygame.time.Clock()
    
    # Carrega a fonte padrão do Pygame para desenhar os textos na tela
    fonte = pygame.font.SysFont("Courier New", 24, bold=True)
    fonte_grande = pygame.font.SysFont("Courier New", 48, bold=True)
    
    # -------------------------------------------------------------
    # Estruturas e Variáveis de Estado do Jogo
    # -------------------------------------------------------------
    all_sprites = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    bullets = pygame.sprite.Group()
    
    # Instancia o jogador e adiciona no grupo de sprites gerais
    player = Player()
    all_sprites.add(player)
    
    pontuacao = 0
    game_over = False
    
    # Variável para controlar o momento em que o último asteroide surgiu
    ultimo_spawn = pygame.time.get_ticks()

    def reiniciar_jogo():
        """
        Zera o estado do jogo para reiniciar uma nova partida.
        """
        nonlocal pontuacao, game_over, player, ultimo_spawn
        # Limpa todos os sprites existentes da rodada anterior
        all_sprites.empty()
        asteroids.empty()
        bullets.empty()
        
        # Recria o jogador e o adiciona ao grupo
        player = Player()
        all_sprites.add(player)
        
        # Reinicializa as variáveis de controle
        pontuacao = 0
        game_over = False
        ultimo_spawn = pygame.time.get_ticks()

    # -------------------------------------------------------------
    # Loop Principal do Jogo
    # -------------------------------------------------------------
    while True:
        # Define a taxa de quadros (FPS) constante para o jogo
        clock.tick(FPS)
        
        tempo_atual = pygame.time.get_ticks()
        
        # -------------------------------------------------------------
        # Processamento de Eventos (Teclado e Saída)
        # -------------------------------------------------------------
        for event in pygame.event.get():
            # Evento para fechar a janela
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
                
            # Evento para pressionamento de teclas únicas
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    if game_over:
                        # Se o jogo acabou, pressionar ESPAÇO reinicia a partida
                        reiniciar_jogo()
                    else:
                        # Se estiver jogando, a barra de espaço cria um projétil
                        tiro = player.shoot()
                        all_sprites.add(tiro)
                        bullets.add(tiro)
                elif event.key in (pygame.K_LSHIFT, pygame.K_z, pygame.K_x):
                    if not game_over:
                        # Ativa a mecânica de dash lateral do jogador
                        player.ativar_dash()
        
        # -------------------------------------------------------------
        # Atualização do Estado do Jogo (Física e Lógica)
        # -------------------------------------------------------------
        if not game_over:
            # Mecanismo de spawn aleatório de asteroides com base no tempo configurado
            if tempo_atual - ultimo_spawn > INTERVALO_SPAWN_ASTEROIDE:
                novo_asteroide = Asteroid()
                all_sprites.add(novo_asteroide)
                asteroids.add(novo_asteroide)
                ultimo_spawn = tempo_atual
            
            # Cria o rastro de ghosting se o jogador estiver em dash
            if player.em_dash:
                rastro = DashTrail(player.rect.center, player.image)
                all_sprites.add(rastro)

            # Atualiza todos os elementos visuais ativos na tela
            all_sprites.update()
            
            # -------------------------------------------------------------
            # Detecção de Colisões
            # -------------------------------------------------------------
            # Colisão entre Projéteis (tiros) e Asteroides (True, True indica que ambos somem)
            colisoes_tiros = pygame.sprite.groupcollide(bullets, asteroids, True, True)
            if colisoes_tiros:
                # Cada asteroide destruído concede 10 pontos
                for hit in colisoes_tiros:
                    pontuacao += 10
            
            # Colisão direta entre a Nave do Jogador e os Asteroides
            if pygame.sprite.spritecollideany(player, asteroids):
                game_over = True
            
            # Verifica se algum asteroide passou da borda inferior da tela
            for asteroide in asteroids:
                if asteroide.rect.bottom >= ALTURA_TELA:
                    game_over = True
                    break
        
        # -------------------------------------------------------------
        # Renderização Visual (Desenho dos Elementos)
        # -------------------------------------------------------------
        # Limpa a tela desenhando a cor de fundo retro
        screen.fill(COR_FUNDO)
        
        # Desenha todos os sprites na tela
        all_sprites.draw(screen)
        
        # Renderiza a pontuação atual no canto superior esquerdo
        texto_pontuacao = fonte.render(f"SCORE: {pontuacao}", True, COR_TEXTO)
        screen.blit(texto_pontuacao, (15, 15))
        
        # Renderiza tela de Game Over caso a condição seja verdadeira
        if game_over:
            # Linha principal de GAME OVER
            texto_game_over = fonte_grande.render("GAME OVER", True, COR_TEXTO)
            rect_go = texto_game_over.get_rect(center=(LARGURA_TELA // 2, ALTURA_TELA // 2 - 30))
            screen.blit(texto_game_over, rect_go)
            
            # Linha instrutiva para reiniciar
            texto_reiniciar = fonte.render("PRESSIONE ESPACO PARA REINICIAR", True, COR_TEXTO)
            rect_re = texto_reiniciar.get_rect(center=(LARGURA_TELA // 2, ALTURA_TELA // 2 + 30))
            screen.blit(texto_reiniciar, rect_re)
            
        # Atualiza a tela exibindo os novos desenhos realizados no buffer
        pygame.display.flip()

if __name__ == "__main__":
    main()
