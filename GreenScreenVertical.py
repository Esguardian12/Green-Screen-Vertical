import pygame,random,math,time
pygame.init()
W,H = 1000,700
s = pygame.display.set_mode((W,H))
clk = pygame.time.Clock()
t0 = time.time()
BLACK = (0,0,0)
PRIMARY = (0,255,0)
ACCENT = (255,255,255)
bars = []
for i in range(40):
    x = i*(W/40)
    bars.append([x,0,0,random.random(),random.choice(list("LOCK"))])
fade=pygame.Surface((W,H))
fade.fill(BLACK)
fade.set_alpha(30)
while True:
    dt=clk.tick(60)/1000
    t=time.time()-t0
    if t > 15:
        pygame.quit()
        exit()
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            pygame.quit()
            exit()
    s.blit(fade,(0,0))
    phase = int(t//3.75)
    for b in bars:
        x,offset,vel,seed,ch = b
        if phase == 0:
            offset = 0
        elif phase == 1:
            offset = math.sin(t*20+seed*10)*10
        elif phase == 2:
            vel += math.sin(seed*50+t*5)*0.5
            offset+=vel
        else:
            vel+=random.uniform(-5,5)
            offset += vel*dt*60
        b[1],b[2] = offset,vel
        height = H
        width = W/40
        col = PRIMARY if random.random() > 0.05 else ACCENT
        pygame.draw.rect(s,col,(x + offset, 0, width, height))
        if random.random() < 0.2:
            size = 20 + abs(math.sin(t*8 + seed))*15
            surf = pygame.font.SysFont("Consolas", int(size),bold = True).render(ch,True,ACCENT)
            s.blit(surf,(x + offset + width/2-size/2,H/2-size/2))
        pygame.display.flip()