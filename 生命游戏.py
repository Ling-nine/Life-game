import pygame,sys,time,threading,random
from pygame.locals import *

pygame.init()
WIDTH, HEIGHT = 740,400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('生命游戏')
#icon = pygame.image.load("./符号图片/pi.jpg")
#pygame.display.set_icon(icon)

f = pygame.font.SysFont('simsunnsimsun',70)
f1 = pygame.font.SysFont('simsunnsimsun',27)
f2 = pygame.font.SysFont('simsunnsimsun',50)

fullscreen = False
gamesize = 2
gamesizes = [5,10,20,40,50,100,200,250,500]
speed = 10

button_name = [['开始演化','重新开始','游戏暂停'],['随机生成','退出游戏',None]]
button_colors = [(255,255,255),(255,255,255),(255,255,255),(255,255,255),(255,255,255),(255,255,255)]
button_place = [[1100, 1350, 1600], [300,370]]
button_x = 200
button_y = 50

def copy_list(nested_list):
    new_copy = []
    for sub_list in nested_list:
        #临时列表
        temp = []
        #遍历sub_list
        for element in sub_list:
            #将元素追加到临时列表
            temp.append(element)
        #追加要复制的临时列表
        new_copy.append(temp)
    return new_copy

#获取周围存活细胞数量
def around(i,j):
    live = 0
    if i != 0:
        if board[i-1][j]:live += 1
    if i != len(board)-1:
        if board[i+1][j]:live += 1
    if j != 0:
        if board[i][j-1]:live += 1
    if j != len(board)-1:
        if board[i][j+1]:live += 1

    if i != 0 and j != 0:
        if board[i-1][j-1]:live += 1
    if i != len(board)-1 and j != len(board)-1:
        if board[i+1][j+1]:live += 1
    if i != 0 and j != len(board)-1:
        if board[i-1][j+1]:live += 1
    if i != len(board)-1 and j != 0:
        if board[i+1][j-1]:live += 1

    return live

#下一周期
def nexttime():
    global board
    nboard = copy_list(board)
    for i in range(len(board)):
        for j in range(len(board[i])):
            if board[i][j]:#规则
                if not (around(i,j) == 2 or around(i,j) == 3):
                    nboard[i][j] = 0
            else:
                if around(i,j) == 3:
                    nboard[i][j] = 1
    board = nboard
#开始演化
def run():
    global period,run,isrunning
    while 1:
        if not stop:
            period += 1
            isrunning = True
            time.sleep(2/speed)


#切换世界大小
def change_board():
    global board, dx, dy, period, speed, stop
    board = []
    dx, dy = -10, -10
    period = 0
    stop = True
    for i in range(gamesizes[gamesize]):
        board.append([])
        for j in range(gamesizes[gamesize]):
            board[i].append(0)

def random_board():
    global board
    for z in range(random.randint(int(gamesizes[gamesize]**2*0.3),int(gamesizes[gamesize]**2*0.5))):
        board[random.randint(0,gamesizes[gamesize]-1)][random.randint(0,gamesizes[gamesize]-1)] = 1

change_board()
isrunning = False
running = threading.Thread(target = run)
running.start()



while True:
    # 操作检测
    x = pygame.mouse.get_pos()[0]
    y = pygame.mouse.get_pos()[1]
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        elif event.type == KEYDOWN:
            if event.key == K_F11:
                fullscreen = not fullscreen
                if fullscreen:
                    # 全屏效果，参数重设
                    size = init_width, init_height = pygame.display.list_modes()[0]
                    screen = pygame.display.set_mode(size, FULLSCREEN | HWSURFACE)
                else:
                    init_width, init_height = WIDTH, HEIGHT
                    screen = pygame.display.set_mode((WIDTH, HEIGHT))
        if fullscreen:
            if 5 < x <= 1005 and 5 < y <= 1005:
                px, py = (x - 5) // (1000 // gamesizes[gamesize]), (y - 5) // (1000 // gamesizes[gamesize])
            else:
                px, py = None, None

            # 按钮
            button_colors = [(255, 255, 255), (255, 255, 255), (255, 255, 255), (255, 255, 255), (255, 255, 255),
                             (255, 255, 255)]
            turn_colors = [(255, 255, 255), (255, 255, 255), (255, 255, 255), (255, 255, 255)]
            mouse_on = None
            #选项按钮
            if 1100 <= x <= 1800 and 300 <= y <= 420:
                for q in range(len(button_place[0])):
                    for p in range(len(button_place[1])):
                        if (button_place[0][q] <= x <= button_place[0][q] + button_x) and (button_place[1][p] <= y <= button_place[1][p] + button_y):
                            button_colors[q+p*3] = (255,255,0)
                            mouse_on = q+p*3
            #调节按钮
            elif 1450 <= x <= 1490 and 100 <= y <= 240:
                if 120 <= y < 170:
                    turn_colors[(y-120)//25] = (255,255,0)
                    mouse_on = 1000 + 1000 * ((y - 120) // 25)

                elif 190 <= y < 240:
                    turn_colors[(y-190)//25+2] = (255,255,0)
                    mouse_on = 1000 * ((y - 120) // 25)

            if event.type == MOUSEBUTTONDOWN:
                #世界区域
                if not (px == None or py == None):
                    board[py][px] = not board[py][px]
                elif mouse_on != None:
                    if mouse_on == 0:#开始演化
                        stop = False
                    elif mouse_on == 1:#重新开始
                        change_board()
                    elif mouse_on == 2:#游戏暂停
                        stop = not stop
                    elif mouse_on == 3:#随机生成
                        change_board()
                        random_board()
                    elif mouse_on == 4:#退出游戏
                        pygame.quit()
                        sys.exit()
                    elif mouse_on == 1000:
                        speed += 1
                        if speed > 40:
                            speed = 40
                    elif mouse_on == 2000:
                        speed -= 1
                        if speed < 1:
                            speed = 1
                    elif mouse_on == 3000:
                        if gamesize+1 < len(gamesizes):
                            gamesize += 1
                        change_board()

                    elif mouse_on == 4000:
                        if gamesize-1 >= 0:
                            gamesize -= 1
                        change_board()


     #全屏开始游戏
    if fullscreen:
        screen.fill((0,0,0))
        pygame.draw.rect(screen, (255,255,255), (5, 5, 1010, 1010), 5)
        interval = 1000 // gamesizes[gamesize]
        for i in range(gamesizes[gamesize]):
            for j in range(gamesizes[gamesize]):
                if board[j][i]:
                    pygame.draw.rect(screen, (0, 255, 255),
                                    (9 + interval * i, 9 + interval * j, interval, interval), 0)
                if gamesizes[gamesize] < 200:
                    pygame.draw.rect(screen, (190, 190, 190), (9 + interval * i, 9 + interval * j, interval+1, interval+1), 1)
        if 5 < x <= 1050 and 5 < y <= 1005:
            pygame.draw.rect(screen, (255, 255, 255), (9 + interval * j, 9 + interval * i, interval + 1, interval + 1), 1)

        if not stop:
            if isrunning:
                nexttime()
                isrunning = False
        screen.blit(f2.render(f'生命周期:{period}', 1, (255, 255, 255)), (1100, 50))
        screen.blit(f2.render(f'演化速率:{speed}', 1, (255, 255, 255)), (1100, 120))
        screen.blit(f2.render(f'世界大小:{gamesizes[gamesize]}', 1, (255, 255, 255)), (1100, 190))
        if stop:
            screen.blit(f2.render('已暂停', 1, (255, 255, 0)), (1600, 190))
        '''
        screen.blit(f1.render(f'x:{x} y:{y}', 1, (255, 255, 255)), (1200, 720))
        screen.blit(f1.render(f'px:{px} py:{py}', 1, (255, 255, 255)), (1200, 850))
        '''
        #if px != None and py != None:
            #screen.blit(f1.render(f'a:{around(py,px)}', 1, (255, 255, 255)), (1900, 850))
        screen.blit(f1.render('每个细胞迭代后的状态由该细胞及周围8个细胞状态所决定。',
                              1, (255, 255, 255)), (1100, 500))
        screen.blit(f1.render('在康威的生命游戏中，规定了如下生存定律。',
                              1, (255, 255, 255)), (1100, 540))
        screen.blit(f1.render('(1)当前细胞为死亡状态时，当周围有3个存活细胞时，',
                              1, (255, 255, 255)), (1100, 580))
        screen.blit(f1.render('则迭代后该细胞变成存活状态(繁殖)；若原先为生，则保持不变。',
                              1, (255, 255, 255)), (1100, 620))
        screen.blit(f1.render('(2)当前细胞为存活状态时，当周围的邻居细胞低于两个存活时，',
                              1, (255, 255, 255)), (1100, 660))
        screen.blit(f1.render('该细胞变成死亡状态(饥饿)。',
                              1, (255, 255, 255)), (1100, 700))
        screen.blit(f1.render('(3)当前细胞为存活状态时，当周围有两个或3个存活细胞时，',
                              1, (255, 255, 255)), (1100, 740))
        screen.blit(f1.render('该细胞保持原样。',
                              1, (255, 255, 255)), (1100, 780))
        screen.blit(f1.render('(4)当前细胞为存活状态时，当周围有3个以上的存活细胞时，',
                              1, (255, 255, 255)), (1100, 820))
        screen.blit(f1.render('该细胞变成死亡状态(拥挤)。',
                              1, (255, 255, 255)), (1100, 860))
        screen.blit(f1.render('定义最初的细胞结构为种子，当所有种子细胞按以上规则处理后，',
                              1, (255, 255, 255)), (1100, 900))
        screen.blit(f1.render('可以得到第1代细胞图。按规则继续处理，可以得到下一代。',
                              1, (255, 255, 255)), (1100, 940))

        #游戏选项
        long = 40
        pygame.draw.polygon(screen, turn_colors[0],((1450, 140), (1450 + long, 140), (1450 + long // 2, 140 - long // 2)))
        pygame.draw.polygon(screen, turn_colors[1],((1450, 150), (1450 + long, 150), (1450 + long // 2, 150 + long // 2)))
        pygame.draw.polygon(screen, turn_colors[2],((1450, 210), (1450 + long, 210), (1450 + long // 2, 210 - long // 2)))
        pygame.draw.polygon(screen, turn_colors[3],((1450, 220), (1450 + long, 220), (1450 + long // 2, 220 + long // 2)))
        screen.blit(f2.render('开始演化', 1, button_colors[0]), (button_place[0][0], button_place[1][0]))
        screen.blit(f2.render('重新开始', 1, button_colors[1]), (button_place[0][1], button_place[1][0]))
        screen.blit(f2.render('游戏暂停', 1, button_colors[2]), (button_place[0][2], button_place[1][0]))
        screen.blit(f2.render('随机生成', 1, button_colors[3]), (button_place[0][0], button_place[1][1]))
        screen.blit(f2.render('退出游戏', 1, button_colors[4]), (button_place[0][1], button_place[1][1]))
        #特殊生成

        # 更新图像
        pygame.display.flip()

    else:
        screen.blit(f.render('全屏(F11)开始游戏', 1, (255,255,255)), (50, 150))
        pygame.display.flip()
