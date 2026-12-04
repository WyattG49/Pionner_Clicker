# Pioneer Clicker, Step 5: Prices That Grow (the Finished Game)
# Replace EVERYTHING in main.py with this whole program.
# Lines ending in NEW or CHANGED are different from Step 4.

import os
import random
import pygame

# === SETUP ===
# Make Python look for files (images, sounds, music) in the SAME folder as this .py file.
# Without this line, you can get "FileNotFoundError: No file 'pete.png' found"
# when VS Code runs your game from a different folder.
os.chdir(os.path.dirname(os.path.abspath(__file__)))

pygame.init()                                  # Start PyGame so we can use it
screen = pygame.display.set_mode((600, 700))   # Create a 600 by 700 pixel window
pygame.display.set_caption("Pet Petter")       # Text shown in the window's title bar
font = pygame.font.Font(None, 48)              # Default font, size 48
card_title_font = pygame.font.Font(None, 34)
card_cost_font = pygame.font.Font(None, 30)
card_icon_font = pygame.font.Font(None, 44)
clock = pygame.time.Clock()                    # Controls how fast the loop runs

# Load the dog picture and the finger image.
# Dog's file is larger than the game area, so we shrink it.
click_img = pygame.image.load("dog.png")
finger_img = pygame.image.load("finger.png")
click_img = pygame.transform.scale(click_img, (300, 261))
finger_img = pygame.transform.scale(finger_img, (150, 100))
mini_finger_img = pygame.transform.scale(finger_img, (90, 60))

# A "rect" is a rectangle that holds the position and size of an image.
# We use rects to know where to draw images and to detect mouse clicks.
click_rect = click_img.get_rect(topleft=(150, 30))    # Pete sits near the top
ppc_upgrade_rect = pygame.Rect(30, 545, 250, 130)
finger_upgrade_rect = pygame.Rect(320, 545, 250, 130)

# === GAME VARIABLES ===
score = 0     # How many points the player has earned
ppc = 1       # Points Per Click, how much each click is worth
cost = 100    # How much the next upgrade costs
cps = 0       # Clicks Per Second from finger auto-clickers
finger_cost = 250
auto_timer = 0
finger_anim_timer = 0
bite_timer = 0
base_bite_chance = 0.00001
bite_chance_per_finger = 0.000002

# === MAIN GAME LOOP ===
# This loop runs over and over until the player closes the window.
# Each pass through the loop is called a "frame".
running = True
while running:
    # dt is milliseconds since last frame. We use it for the 1 CPS timer.
    dt = clock.tick(60)
    bite_chance = min(0.25, base_bite_chance + (cps * bite_chance_per_finger))

    # Finger auto-clickers add score once per second.
    auto_timer = auto_timer + dt
    while auto_timer >= 1000:
        auto_timer = auto_timer - 1000
        if cps > 0:
            score = score + cps
            finger_anim_timer = 14

    if finger_anim_timer > 0:
        finger_anim_timer = finger_anim_timer - 1
    if bite_timer > 0:
        bite_timer = bite_timer - 1

    # --- Handle events (clicks, keys, closing the window) ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False                  # Player clicked the X to close the window

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            # Did the player click on the dog?
            # collidepoint checks if the mouse position is inside the rect.
            if click_rect.collidepoint(event.pos):
                # Bite chance grows as you buy more fingers.
                if random.random() < bite_chance:
                    score = 0
                    ppc = 1
                    cost = 100
                    cps = 0
                    finger_cost = 250
                    auto_timer = 0
                    finger_anim_timer = 0
                    bite_timer = 180
                else:
                    score = score + ppc      # Reward the player with ppc points

            # Did the player click the PPC upgrade card and afford it?
            if ppc_upgrade_rect.collidepoint(event.pos) and score >= cost:
                score = score - cost         # Pay the cost
                ppc = ppc + 1                # Each click is now worth one more point
                cost = int(cost * 1.5)       # NEW: next upgrade costs 50 percent more

            # Finger auto-clicker: costs score, adds +1 CPS
            if finger_upgrade_rect.collidepoint(event.pos) and score >= finger_cost:
                score = score - finger_cost
                cps = cps + 1
                finger_cost = int(finger_cost * 1.6)

    # --- Draw everything to the screen ---
    # Always fill the background first, otherwise old frames stay visible.
    screen.fill((255, 255, 255))             # White. Colors are (Red, Green, Blue).

    # blit means "paste this image onto the screen at this position".
    if cps > 0:
        for ring_index in range(cps):
            radius = 150 + (ring_index * 9)
            ring_color = (70, 180, 90) if ring_index % 2 == 0 else (120, 210, 135)
            pygame.draw.circle(screen, ring_color, click_rect.center, radius, 2)

    screen.blit(click_img, click_rect)

    # font.render turns a string into a text image. Then we blit it onto the screen.
    # The True means "smooth the edges". (0, 0, 0) is black.
    screen.blit(font.render(f"Score: {score}", True, (0, 0, 0)), (170, 335))
    screen.blit(font.render(f"PPC: {ppc}", True, (0, 0, 0)), (170, 385))
    screen.blit(font.render(f"CPS: {cps}", True, (0, 0, 0)), (170, 435))
    bite_percent = bite_chance * 100
    screen.blit(card_cost_font.render(f"Bite chance: {bite_percent:.3f}%", True, (130, 30, 30)), (170, 485))

    # Upgrade card backgrounds so each upgrade has its own area.
    pygame.draw.rect(screen, (232, 241, 255), ppc_upgrade_rect, border_radius=18)
    pygame.draw.rect(screen, (225, 247, 232), finger_upgrade_rect, border_radius=18)
    pygame.draw.rect(screen, (90, 120, 185), ppc_upgrade_rect, 3, border_radius=18)
    pygame.draw.rect(screen, (76, 158, 95), finger_upgrade_rect, 3, border_radius=18)

    # PPC upgrade card content.
    pygame.draw.circle(screen, (90, 120, 185), (68, 576), 22)
    screen.blit(card_icon_font.render("+", True, (255, 255, 255)), (58, 556))
    screen.blit(card_title_font.render("PPC +1", True, (25, 45, 80)), (98, 592))
    ppc_color = (25, 45, 80) if score >= cost else (110, 110, 110)
    screen.blit(card_cost_font.render(f"Cost: {cost}", True, ppc_color), (98, 628))

    # Finger upgrade card content.
    screen.blit(mini_finger_img, (335, 555))
    screen.blit(card_title_font.render("Finger +1 CPS", True, (23, 80, 36)), (398, 592))
    finger_color = (23, 80, 36) if score >= finger_cost else (110, 110, 110)
    screen.blit(card_cost_font.render(f"Cost: {finger_cost}", True, finger_color), (398, 628))

    # Finger tap animation over dog each time auto-click happens.
    if cps > 0:
        finger_x = click_rect.centerx + 40
        finger_y = click_rect.top + 52
        if finger_anim_timer > 0:
            finger_y = finger_y + 10
            pygame.draw.circle(screen, (255, 215, 0), (click_rect.centerx + 95, click_rect.top + 155), 10)
            pygame.draw.circle(screen, (255, 255, 255), (click_rect.centerx + 95, click_rect.top + 155), 4)
        screen.blit(finger_img, (finger_x, finger_y))

    if bite_timer > 0:
        screen.blit(font.render("The dog bit you! Reset!", True, (210, 20, 20)), (95, 490))

    # Tell PyGame to actually show everything we just drew this frame.
    pygame.display.flip()

    # Wait so the loop runs at most 60 frames per second.
    # Without this, the game runs as fast as your computer allows.
    # (Handled at top of loop so we can use dt.)

# When the loop ends, shut PyGame down cleanly.
pygame.quit()

# ----- end of Step 5 -----