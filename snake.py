import pygame
import time
import random
pygame.mixer.init()
eat_sound = pygame.mixer.Sound("sounds/eat.wav")
crash_sound = pygame.mixer.Sound("sounds/crash.wav")
pygame.mixer.music.load("sounds/bg.wav")
pygame.mixer.music.play(-1)  # Loop background music

# Initialize pygame
pygame.init()

# Colors
white = (255, 255, 255)
yellow = (255, 255, 102)
black = (0, 0, 0)
red = (213, 50, 80)
green = (0, 255, 0)
blue = (50, 153, 213)

# Window size
width, height = 600, 400
win = pygame.display.set_mode((width, height))
pygame.display.set_caption("🐍 Snake Game by ChatGPT")

# Clock & font
clock = pygame.time.Clock()
snake_block = 10
snake_speed = 15
font = pygame.font.SysFont("comicsansms", 25)

def score_display(score):
    value = font.render("Score: " + str(score), True, black)
    win.blit(value, [0, 0])

def draw_snake(snake_block, snake_list):
    for i, segment in enumerate(snake_list):
        color = (34, 139, 34) if i < len(snake_list) - 1 else (0, 100, 0)  # Head is darker
        pygame.draw.rect(win, color, [segment[0], segment[1], snake_block, snake_block], border_radius=5)

        # Add eyes to the snake head
        if i == len(snake_list) - 1:
            eye_radius = 2
            eye_color = (255, 255, 255)
            x = segment[0]
            y = segment[1]
            pygame.draw.circle(win, eye_color, (x + 3, y + 3), eye_radius)
            pygame.draw.circle(win, eye_color, (x + 7, y + 3), eye_radius)


def message(msg, color):
    mesg = font.render(msg, True, color)
    win.blit(mesg, [width / 6, height / 3])

def game_loop():
    game_over = False
    game_close = False

    x1 = width / 2
    y1 = height / 2

    x1_change = 0
    y1_change = 0

    snake_list = []
    length_of_snake = 1

    foodx = round(random.randrange(0, width - snake_block) / 10.0) * 10.0
    foody = round(random.randrange(0, height - snake_block) / 10.0) * 10.0

    while not game_over:

        while game_close:
            win.fill(blue)
            message("Game Over! Press C-Play Again or Q-Quit", red)
            score_display(length_of_snake - 1)
            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        game_over = True
                        game_close = False
                    if event.key == pygame.K_c:
                        game_loop()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_over = True
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    x1_change = -snake_block
                    y1_change = 0
                elif event.key == pygame.K_RIGHT:
                    x1_change = snake_block
                    y1_change = 0
                elif event.key == pygame.K_UP:
                    y1_change = -snake_block
                    x1_change = 0
                elif event.key == pygame.K_DOWN:
                    y1_change = snake_block
                    x1_change = 0

        x1 += x1_change
        y1 += y1_change

        if x1 >= width or x1 < 0 or y1 >= height or y1 < 0:
            game_close = True

        win.fill(blue)
        pygame.draw.rect(win, yellow, [foodx, foody, snake_block, snake_block])
        snake_head = [x1, y1]
        snake_list.append(snake_head)

        if len(snake_list) > length_of_snake:
            del snake_list[0]

        for block in snake_list[:-1]:
            if block == snake_head:
                game_close = True
                crash_sound.play()


        draw_snake(snake_block, snake_list)
        score_display(length_of_snake - 1)

        pygame.display.update()

        if x1 == foodx and y1 == foody:
            eat_sound.play()
            foodx = round(random.randrange(0, width - snake_block) / 10.0) * 10.0
            foody = round(random.randrange(0, height - snake_block) / 10.0) * 10.0
            length_of_snake += 1
               

        clock.tick(snake_speed)

    pygame.quit()
    quit()

# Start the game
game_loop()
