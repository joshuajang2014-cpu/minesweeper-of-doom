import pygame
from constants import *
import sys
import random
from collections import deque

def start_setting(rows,cols,mine_count):
    opened_count = 0  
    state = PLAYING
    time=0 
    flags=[[False]*cols for _ in range(rows)] 
    opened=[[False]*cols for _ in range(rows)]
    board = make_board(rows,cols,mine_count)
    flags_count = 0
    open_list = []
    return opened_count,time,flags,opened,board,flags_count,open_list

def draw_state_lose(screen,WIDTH,HEIGHT,F_COLOR,img_lose):
    img_lose_place = img_lose.get_rect(center = (WIDTH//2, HEIGHT//2))
    screen.blit(img_lose, img_lose_place)

def draw_state_won(screen, WIDTH,HEIGHT,F_COLOR,time,img_win,font):
    img_win_place = img_win.get_rect(center = (WIDTH//2, HEIGHT//2))
    screen.blit(img_win, img_win_place)
    clock_text = font.render(f"{time: .0f}", True, F_COLOR)
    clock_text_rect = clock_text.get_rect(center = (WIDTH // 2 - CELL // 4, HEIGHT // 2 + CELL // 2))
    screen.blit(clock_text, clock_text_rect)

def draw_header(screen, H_BG, C_HIDDEN, WIDTH, HEADER_HEIGHT, font, flag_count, time, MINE_COUNT,F_COLOR,img_header):
    img_header_place = img_header.get_rect(center = (WIDTH//2, HEADER_HEIGHT//2))
    screen.blit(img_header, img_header_place)
    flags_text = font.render(f"{flag_count:03d}", False, (255, 216, 79))
    flags_text_rect = flags_text.get_rect(center = (WIDTH // 2 - 58, HEADER_HEIGHT // 2))
    screen.blit(flags_text, flags_text_rect)
    t = int(time)
    clock_text = font.render(f"{t:03d}", False, (79, 216, 255))
    clock_text_rect = clock_text.get_rect(center = (WIDTH // 2 + 61, HEADER_HEIGHT // 2))
    screen.blit(clock_text, clock_text_rect)

def draw_main_5_star(ROWS, COLS, CELL, GAP,HEADER_HEIGHT,screen, C_FLAG,C_OPEN, img_cell_map, img_header, anime_imgs): 
    for r in range(ROWS):
        for c in range(COLS):
            rect = pygame.Rect(
                c * CELL,
                r * CELL + HEADER_HEIGHT,
                CELL,
                CELL
            #     c * CELL + GAP, 
            #     r * CELL + GAP + HEADER_HEIGHT, 
            #     CELL - (GAP * 2),   
            #     CELL - (GAP * 2)
            )
            if flags[r][c]:
                pygame.draw.rect(screen, C_FLAG, rect)
                screen.blit(img_cell_map[11], rect)
            elif opened[r][c]:
                pygame.draw.rect(screen, C_OPEN, rect)
                screen.blit(img_cell_map[board[r][c]], rect)
            else:
                pygame.draw.rect(screen, C_HIDDEN, rect)
                screen.blit(img_cell_map[10], rect)

    for r,c,t in open_list :
        anime_imgs_rect = anime_imgs[t].get_rect(center=(c*CELL + CELL//2,r*CELL + CELL//2 + HEADER_HEIGHT))
        screen.blit(anime_imgs[t],anime_imgs_rect)

def make_board(n,m,mines):
   netflix_matrix_boring_numbers=[[0]*m for _ in range(n)]
   The_Hat_of_Doom=[(i,j) for i in range(0,n) for j in range(0,m)]
   mine_list=[]

   for x in range(mines):
       a = random.randint(0,n*m-mines)
       i, j = The_Hat_of_Doom[a]
       mines+=1
       netflix_matrix_boring_numbers[i][j] = MINE
       mine_list.append(The_Hat_of_Doom[a])
       del The_Hat_of_Doom[a]
   # return netflix_matrix_boring_numbers
   for i in range(n):
       for j in range(m):
           if netflix_matrix_boring_numbers[i][j]==9:
               continue
           for ii in range(-1,+2):
               for jj in range(-1,+2):
                   if 0<= i+ii < n and  0<= j+jj < m and netflix_matrix_boring_numbers[i+ii][j+jj] == MINE:
                       netflix_matrix_boring_numbers[i][j] += 1
   return netflix_matrix_boring_numbers

def all_cells_i_command_as_fbi_open_up_in_formations(board,opened,rows,cols,start_y,start_x):
    que = deque([])

    count = 1
    opened[start_y][start_x] = True
    que.append([start_y,start_x])
    open_list.append([start_y,start_x,-1])
    while que:
        y,x = que.popleft()
        for dy,dx in ((-1,-1),(-1,0),(-1,1),
                    (0,-1),         (0,1),
                    (1,-1),  (1,0), (1,1)):
            yy,xx =y+dy,x+dx

            if not 0 <= xx < cols or not 0 <= yy < rows or opened[yy][xx]:
                continue

            opened[yy][xx] = True
            open_list.append([yy,xx,-1])
            count += 1
            if board[yy][xx] == 0 :
                que.append((yy,xx))
    return count

# Pygame init
pygame.init()
font = pygame.font.SysFont(None,36)
screen = pygame.display.set_mode((COLS*CELL,ROWS*CELL+HEADER_HEIGHT))
clock = pygame.time.Clock()

# load image
img_cell_map = {}
for i in range(1, 9) :
    img_cell_map[i] = pygame.image.load("minesweeper_assets/cells/cell_" + str(i) + ".png").convert_alpha()
img_cell_map[0] = pygame.image.load("minesweeper_assets/cells/cell_empty.png").convert_alpha()
img_cell_map[10] = pygame.image.load("minesweeper_assets/cells/cell_closed.png").convert_alpha()
img_cell_map[11] = pygame.image.load("minesweeper_assets/cells/cell_flag.png").convert_alpha()
img_cell_map[9] = pygame.image.load("minesweeper_assets/cells/cell_mine.png").convert_alpha()
anime_imgs = []
for i in range(7) :
    anime_imgs.append(pygame.image.load("minesweeper_assets/open_anim_fire/open_" + str(i) + ".png").convert_alpha())
    anime_imgs[i]=pygame.transform.scale(anime_imgs[i],(CELL*2,CELL*2))
for key in img_cell_map :
    img_cell_map[key] = pygame.transform.scale(img_cell_map[key], (CELL,CELL))

img_header = pygame.image.load("minesweeper_assets/header.png").convert_alpha()
img_header = pygame.transform.scale(img_header, (256, 64))
img_lose = pygame.image.load("minesweeper_assets/screens/lose.png").convert_alpha()
img_win = pygame.image.load("minesweeper_assets/screens/win.png").convert_alpha()
img_win = pygame.transform.scale(img_win,(CELL*16,CELL*18))
img_lose = pygame.transform.scale(img_lose,(CELL*16,CELL*18))
font = pygame.font.Font("minesweeper_assets/fonts/Silkscreen-Regular.ttf", 32)
effect = pygame.mixer.Sound("minesweeper_assets/sound/freesound_gamestudio-explode-408427.mp3")
pygame.mixer.music.load("minesweeper_assets/sound/dreamy_rabbit-8-bit-game-music-122259.mp3")
pygame.mixer.music.play(-1) 
state = PLAYING
opened_count,time,flags,opened,board,flags_count,open_list = start_setting(ROWS,COLS,MINE_COUNT)
while True:
    mx,my = pygame.mouse.get_pos()
    r= (my-HEADER_HEIGHT)//CELL
    c= mx//CELL
    # event handling
    
    for event in pygame.event.get():         
        if event.type == pygame.QUIT :
            pygame.quit() 
            sys.exit()

        if event.type ==pygame.MOUSEBUTTONDOWN:
            if my <= HEADER_HEIGHT:
                continue
            if event.button == 1 and not flags[r][c] and not opened[r][c]:

                if board [r][c]==9:
                    state=LOST

                elif board [r][c]==0:
                    count = all_cells_i_command_as_fbi_open_up_in_formations(board, opened, ROWS, COLS, r, c)
                    effect.play()
                    opened_count += count
                else:
                    opened[r][c]= True
                    opened_count+= 1
                    open_list.append([r,c,-1])
                    effect.play()
                print("open", r, c, board[r][c])
            elif event.button == 3 and not opened[r][c]:
                flags[r][c]=True if not flags[r][c] else False
                print("flag", r, c, flags[r][c])
                if flags[r][c]:
                    flags_count+=1
                else:
                    flags_count-=1
        if state != PLAYING and event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                opened_count,time,flags,opened,board,flags_count,open_list = start_setting(ROWS,COLS,MINE_COUNT)
                state = PLAYING

    # Main Logic
    # print("opened_count :", opened_count)
    if opened_count == ROWS*COLS-MINE_COUNT:
        state = WON
    if state == PLAYING:
        time+=(1/FPS)
    for i in range(len(open_list)):
        open_list[i][2]+=1

    i = 0
    while i < len(open_list) :
        open_list[i][2] += 1
        if open_list[i][2] == 7 :
            open_list.pop(i)
        else :
            i += 1

    # Drawing
    screen.fill(C_BG)   
    if state == PLAYING:
        draw_header(screen, H_BG, C_HIDDEN, WIDTH, HEADER_HEIGHT, font, flags_count, time, MINE_COUNT,F_COLOR,img_header) 
        draw_main_5_star(ROWS, COLS, CELL, GAP,HEADER_HEIGHT,screen, C_FLAG,C_OPEN,img_cell_map ,img_header, anime_imgs)
    elif state == WON:
        draw_state_won(screen, WIDTH,HEIGHT,F_COLOR,time,img_win,font)
    else:
        draw_state_lose(screen,WIDTH,HEIGHT,L_COLOR,img_lose)
    pygame.display.flip()
    clock.tick(FPS)

    # 배경음악 (bgm) # -1 = 무한 반복

    # 효과음
