import nova2d # Import the engine

class MyGame(nova2d.Nova2d):
    def __init__(self):
        # Initialize the Nova2d engine. 
        # This will create self.player, setup the screen, and launch game_loop()
        super().__init__()

    def update(self):
        # Update input events via Nova2d InputHandler
        self.input.update()

        # Handle movement using the built-in self.player and self.player_speed from Nova2d
        if self.input.is_pressed(nova2d.pygame.K_UP) or self.input.is_pressed(nova2d.pygame.K_w):
            self.player.y -= self.player_speed
        if self.input.is_pressed(nova2d.pygame.K_DOWN) or self.input.is_pressed(nova2d.pygame.K_s):
            self.player.y += self.player_speed
        if self.input.is_pressed(nova2d.pygame.K_LEFT) or self.input.is_pressed(nova2d.pygame.K_a):
            self.player.x -= self.player_speed
        if self.input.is_pressed(nova2d.pygame.K_RIGHT) or self.input.is_pressed(nova2d.pygame.K_d):
            self.player.x += self.player_speed

        # Handle screen boundaries using Nova2d screen dimensions
        if self.player.x < 0: 
            self.player.x = 0
        if self.player.y < 0: 
            self.player.y = 0
        if self.player.x > self.screen_width - self.player.width: 
            self.player.x = self.screen_width - self.player.width
        if self.player.y > self.screen_height - self.player.height: 
            self.player.y = self.screen_height - self.player.height

    def render(self):
        # Render background using Nova2d bg_color
        self.screen.fill(self.bg_color)
        
        # Draw custom text
        text_surface = self.font.render('Hello, Nova2d-Python!', True, (150, 140, 130))
        text_rect = text_surface.get_rect(center=(self.screen_width / 2, self.screen_height / 2))
        self.screen.blit(text_surface, text_rect)

        # Draw the built-in Nova2d player
        self.player.draw(self.screen)
        
        nova2d.pygame.display.flip()

if __name__ == "__main__":
    # Launch the custom game instance
    game = MyGame()