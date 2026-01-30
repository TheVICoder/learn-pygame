import pygame
import sys

pygame.init()

# Court variables
window_width = 1000
window_height = 600
bg_color = (0, 150, 10)
court_line = (255, 255, 255)

# Metadata
icon = pygame.image.load('demo_logo.png')
screen = pygame.display.set_mode((window_width, window_height), pygame.RESIZABLE)
pygame.display.set_caption("My Pygame Window")
pygame.display.set_icon(icon)

# Paddle variables (x, y, width, height)
red_paddle = pygame.Rect(75, 260, 10, 80)
blue_paddle = pygame.Rect(915, 260, 10, 80) 

# Ball variables
ball_x = 500
ball_y = 300
ball_radius = 30
ball_speed_x = 5   # Horizontal speed (positive = right, negative = left)
ball_speed_y = 0   # Vertical speed (positive = down, negative = up)
clock = pygame.time.Clock()

# Court boundaries (inner edges where ball can play)
court_left = 40      # 30 (rect start) + 10 (line thickness)
court_right = 960    # 30 + 940 - 10
court_top = 40       # 30 + 10
court_bottom = 560   # 30 + 540 - 10

def check_collisions():
    global ball_x, ball_y, ball_speed_x, ball_speed_y

    # Bounce off top and bottom walls
    if ball_y - ball_radius <= court_top:
        ball_speed_y = -ball_speed_y
        ball_y = court_top + ball_radius  # Prevent getting stuck
    if ball_y + ball_radius >= court_bottom:
        ball_speed_y = -ball_speed_y
        ball_y = court_bottom - ball_radius

    # Bounce off left wall (for now - later this would be a score)
    if ball_x - ball_radius <= court_left:
        ball_speed_x = -ball_speed_x
        ball_x = court_left + ball_radius

    # Bounce off right wall (for now - later this would be a score)
    if ball_x + ball_radius >= court_right:
        ball_speed_x = -ball_speed_x
        ball_x = court_right - ball_radius

    # Bounce off red paddle (left side)
    # Check if ball overlaps with paddle area (using ball radius for better detection)
    if (ball_x - ball_radius <= red_paddle.right and 
        ball_x + ball_radius >= red_paddle.left and
        ball_y + ball_radius >= red_paddle.top and 
        ball_y - ball_radius <= red_paddle.bottom and
        ball_speed_x < 0):  # Only bounce if moving toward paddle
        ball_speed_x = -ball_speed_x
        ball_x = red_paddle.right + ball_radius  # Prevent getting stuck

    # Bounce off blue paddle (right side)
    if (ball_x + ball_radius >= blue_paddle.left and 
        ball_x - ball_radius <= blue_paddle.right and
        ball_y + ball_radius >= blue_paddle.top and 
        ball_y - ball_radius <= blue_paddle.bottom and
        ball_speed_x > 0):  # Only bounce if moving toward paddle
        ball_speed_x = -ball_speed_x
        ball_x = blue_paddle.left - ball_radius  # Prevent getting stuck

def move_ball():
    global ball_x, ball_y

    ball_x += ball_speed_x
    ball_y += ball_speed_y
    
    check_collisions()

running = True

while running:  
    clock.tick(10)
    for event in pygame.event.get():  
        if event.type == pygame.QUIT: 
            pygame.quit()
            sys.exit() 
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                red_paddle.y -= 10
                if red_paddle.top < 40:  # Prevent moving above court top
                    red_paddle.y = 40
            if event.key == pygame.K_DOWN:
                red_paddle.y += 10
                if red_paddle.bottom > 560:  # Prevent moving below court bottom (570 - 10 for paddle height)
                    red_paddle.y = 480
    
    screen.fill(bg_color)
    pygame.draw.rect(screen, court_line, (30, 30, 940, 540), 10)
    pygame.draw.line(screen, court_line, (500, 30), (500, 570), 10)
    pygame.draw.circle(screen, (0, 0, 0), (ball_x, ball_y), ball_radius)
    pygame.draw.rect(screen, (155, 0, 0), red_paddle)   # Draw paddle as rectangle
    pygame.draw.rect(screen, (0, 0, 155), blue_paddle)  # Draw paddle as rectangle
    move_ball()
    pygame.display.flip()