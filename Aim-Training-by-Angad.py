# Aim Training Game by Angad
import pygame as py
import random
import time
import sys
import json
import os

py.init()

# Load the icon and background music
icon = py.image.load("TARGET.png")
py.display.set_icon(icon)

# Load and play background music
py.mixer.music.load("Background_music.mp3")
py.mixer.music.play(-1) #plays in a loop

#Colors
BG_COLOR=(30,30,30)
WHITE=(255,255,255)
GREEN=(0,255,0)
GREY=(100,100,100)
RED=(255,0,0)

#Score values
SCORE=0
GOTTEN=0
MISSED=0
TIME=60
ACCURACY=((GOTTEN / (GOTTEN + MISSED)) * 100) if (GOTTEN + MISSED) > 0 else 0


#Constants
WIDTH=(900)
HEIGHT=(600)
BOXW=(175)
BOXH=(70)
SPACING=(10)
TOP_Y=(20)
LABELS=["Time:","Missed:","Gotten:","Score:","Accuracy:"]
POSITIONS=[(20,20),(200,20),(380,20),(560,20),(740,20)]
GAME_AREA_RECT=py.Rect(30,110,840,460)
SCORE_FILE = "scores.json"
score_saved = False
game_over = False

#Target variables
TARGET_COLOR=WHITE
MAX_RADIUS=(30)
MIN_RADIUS=(5)
TARGET_SPEED=(3)
RADIUS_STEP=(0.8)
RADIUS_DELAY=(1000)

#Initializes the target
sound_on=True
Visible=True
growing=True
target_radius=MIN_RADIUS
x=random.randint(GAME_AREA_RECT.left+30,GAME_AREA_RECT.right-30)
y=random.randint(GAME_AREA_RECT.top+30,GAME_AREA_RECT.bottom-30)

#sets the screen size and title(captions)
Screen=py.display.set_mode((WIDTH,HEIGHT))
py.display.set_caption("Aim-Trainer-By-Angad")

#Event constants
SPAWN_EVENT=py.USEREVENT+1
TIMER_EVENT = py.USEREVENT + 2
py.time.set_timer(TIMER_EVENT, 1000)  # Every second

#Generatting Labels 
def HUD():
    TOTAL_CLICKS= GOTTEN + MISSED
    ACCURACY= round((GOTTEN / TOTAL_CLICKS) * 100, 1) if TOTAL_CLICKS > 0 else 0
    values = [TIME, MISSED, GOTTEN, SCORE, f"{ACCURACY}%"]
    for i,Label in enumerate(LABELS):
        X=SPACING+i*(BOXW+SPACING)
        py.draw.rect(Screen, GREY, (X,TOP_Y,BOXW-40,BOXH))#draws the boxes
        font=py.font.SysFont("Arial",17,bold=True)
        FONT=font.render(f"{Label}{values[i]}", True, "Black")
        Screen.blit(FONT,(X+10,TOP_Y+10))

#draws the Rectangular space
def GAME_AREA():
    py.draw.rect(Screen,RED,(GAME_AREA_RECT),3)

# Function to load scores from the JSON file
def load_scores():
    if os.path.exists(SCORE_FILE):
        with open(SCORE_FILE, "r") as f:
            return json.load(f)
    return []

# Function to save the score
def save_score(score, gotten, missed,accuracy):
    scores = load_scores()
    scores.append({"score": score, "gotten": gotten, "missed": missed, "accuracy": accuracy})
    scores = sorted(scores, key=lambda x: x["score"], reverse=True)[:10]
    with open(SCORE_FILE, "w") as f:
        json.dump(scores, f, indent=4)

# Function to display top scores
def display_top_scores():
    scores = load_scores()
    font = py.font.SysFont("Arial", 24)
    header = font.render("Top 10 Scores", True, RED)
    Screen.blit(header, (WIDTH//2 - 100, 50))
    for i, entry in enumerate(scores):
        text = font.render(f"{i+1}. Score: {entry['score']} Got: {entry['gotten']} Missed: {entry['missed']}", True, WHITE)
        Screen.blit(text, (80, 100 + i * 30))

#Main loop
Running=True
clock=py.time.Clock()#Helps with the speed

#Main game loop
while Running:
    Screen.fill(BG_COLOR)#Dark grey
    for event in py.event.get():
        if event.type==py.QUIT:
            Running=False
            break
        elif event.type==SPAWN_EVENT:
            if Visible:
                MISSED += 1
            Visible=True
            growing=True
            target_radius=MIN_RADIUS
            x=random.randint(GAME_AREA_RECT.left+30,GAME_AREA_RECT.right-30)#sets the possitions for the circles
            y=random.randint(GAME_AREA_RECT.top+30,GAME_AREA_RECT.bottom-30)#sets the possitions for the circles
            py.time.set_timer(SPAWN_EVENT,0)
        elif event.type == TIMER_EVENT:
            if TIME > 0:
                TIME -= 1
        if event.type == py.MOUSEBUTTONDOWN:
            if Visible:
                mouse_x, mouse_y = event.pos
                distance = ((mouse_x - x)**2 + (mouse_y - y)**2)**0.5
                if GAME_AREA_RECT.collidepoint(event.pos):
                    if distance <= target_radius:
                            SCORE+=10
                            GOTTEN+=1
                            Visible=False
                            py.time.set_timer(SPAWN_EVENT,RADIUS_DELAY)
                    else:
                        MISSED+=1
            else:
                MISSED+=1

        # Reset the game if time is up
        if TIME <= 0:
            if event.type == py.KEYDOWN:
                if event.key == py.K_p:
                    SCORE = 0
                    GOTTEN = 0
                    MISSED = 0
                    TIME = 60
                    ACCURACY=((GOTTEN / (GOTTEN + MISSED)) * 100) if (GOTTEN + MISSED) > 0 else 0
                    Visible = True
                    growing = True
                    target_radius = MIN_RADIUS
                    score_saved = False
                    game_over = False
                    save_score(SCORE, GOTTEN, MISSED)
                    x = random.randint(GAME_AREA_RECT.left + 30, GAME_AREA_RECT.right - 30)
                    y = random.randint(GAME_AREA_RECT.top + 30, GAME_AREA_RECT.bottom - 30)
                    py.time.set_timer(SPAWN_EVENT, RADIUS_DELAY)
                    py.time.set_timer(TIMER_EVENT, 1000)
                elif event.key == py.K_q:
                    Running = False
                elif event.key == py.K_s:
                    Screen.fill((0, 0, 0))  # clear screen
                    display_top_scores()
                    py.display.update()
                    py.time.delay(4000)
        if event.type == py.KEYDOWN:
            if event.key == py.K_m:
                sound_on = not sound_on
                if sound_on:
                    py.mixer.music.unpause()
                else:
                    py.mixer.music.pause()
            elif event.key == py.K_ESCAPE:
                Running = False

    if not game_over:
        HUD()
        GAME_AREA()

    #Target Coding
    if Visible:
        py.draw.circle(Screen,GREEN,(x,y), int(target_radius))#draws the circles
        if growing:#grows the circle
            target_radius += RADIUS_STEP
            if target_radius >= MAX_RADIUS:
                growing = False
        else:
            target_radius -= RADIUS_STEP
            if target_radius <= MIN_RADIUS:
                Visible=False
                MISSED += 1
                py.time.set_timer(SPAWN_EVENT,RADIUS_DELAY)# wait 1 second

    # Check if time is up   
    if TIME <= 0:
        font = py.font.SysFont("Arial", 40)
        text = font.render(f"Time's up! Final Score: {SCORE}", True, RED)
        text2 = font.render("Press 'P' to play again", True, RED)
        text3 = font.render("and 'Q' to Quit", True, RED)
        Screen.blit(text, (225, 300))
        Screen.blit(text2, (250, 350))
        Screen.blit(text3, (325, 400))
        total_clicks = GOTTEN + MISSED
        accuracy = round((GOTTEN / total_clicks) * 100, 1) if total_clicks > 0 else 0
        accuracy_text = font.render(f"Accuracy: {accuracy}%", True, RED)
        Screen.blit(accuracy_text, (325, 250))
        game_over = True
        py.display.update()
        py.time.delay(1000)

    # Example Task Message
    if TIME <= 0 and not score_saved:
        save_score(SCORE, GOTTEN, MISSED,ACCURACY)
        score_saved = True
        game_over = True
    
        # Check if player reached a target accuracy
        if accuracy >= 80:
            font2 = py.font.SysFont("Arial", 30)
            congrats_text = font2.render("Great Job! You hit over 80% accuracy!", True, GREEN)
            Screen.blit(congrats_text, (180, 450))
            py.display.update()
            py.time.delay(2000)
    
    py.display.update()
    clock.tick(60)#sets the speed

py.quit()
# End of the game