import pygame
import time
import random

pygame.init()

width, height = 800, 600
dis = pygame.display.set_mode((width, height))
pygame.display.set_caption('Snake Game')

white = (255, 255, 255)
yellow = (255, 255, 102)
black = (0, 0, 0)
red = (213, 50, 80)
green = (0, 255, 0)
blue = (50, 153, 213)

snake_block = 10
snake_speed = 15

font_style = pygame.font.SysFont("bahnschrift", 25)
score_font = pygame.font.SysFont("comicsansms", 35)

def your_score(score):
    value = score_font.render(f"Score: {score}", True, yellow)
    dis.blit(value, [0, 0])

def our_snake(snake_block, snake_list):
    for x in snake_list:
        pygame.draw.rect(dis, black, [x[0], x[1], snake_block, snake_block])

def massage(msg, color):
    msg = font_style.render(msg, True, color)
    dis.blit(msg, [width / 6, height / 3])

def gameLoop():
    game_over = False
    game_close = False