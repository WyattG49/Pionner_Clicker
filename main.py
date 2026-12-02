# Pioneer Clicker, Step 2: Put Pete on the Screen
# Replace EVERYTHING in main.py with this whole program.
# Lines ending in NEW or CHANGED are different from Step 1.

import os
import pygame

# === SETUP ===
# Make Python look for files (images, sounds, music) in the SAME folder as this .py file.
# Without this line, you can get "FileNotFoundError: No file 'pete.png' found"
# when VS Code runs your game from a different folder.
os.chdir(os.path.dirname(os.path.abspath(__file__)))

pygame.init()                                  # Start PyGame so we can use it
screen = pygame.display.set_mode((600, 700))   # Create a 600 by 700 pixel window
pygame.display.set_caption("Pioneer Clicker")  # Text shown in the window's title bar
font = pygame.font.Font(None, 48)              # Default font, size 48   # NEW
clock = pygame.time.Clock()                    # Controls how fast the loop runs

# Load Pete's picture. The file is 535 x 466 pixels, too big for the window,
# so we shrink it to 300 x 261 (same shape, just smaller).
click_img = pygame.image.load("pete.png")                       # NEW
click_img = pygame.transform.scale(click_img, (400, 300))         # NEW

# A "rect" is a rectangle that holds the position and size of an image.
# We use rects to know where to draw images and to detect mouse clicks.
click_rect = click_img.get_rect(topleft=(100, 30))    # NEW: Pete sits near the top

# === MAIN GAME LOOP ===
# This loop runs over and over until the player closes the window.
# Each pass through the loop is called a "frame".
running = True
while running:

    # --- Handle events (clicks, keys, closing the window) ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False                  # Player clicked the X to close the window

    # --- Draw everything to the screen ---
    # Always fill the background first, otherwise old frames stay visible.
    screen.fill((255, 255, 255))             # White. Colors are (Red, Green, Blue).

    # blit means "paste this image onto the screen at this position".
    screen.blit(click_img, click_rect)                   # NEW

    # font.render turns a string into a text image. Then we blit it onto the screen.
    # The True means "smooth the edges". (0, 0, 0) is black.
    screen.blit(font.render("Score: 0", True, (0, 0, 0)), (200, 360))   # NEW

    # Tell PyGame to actually show everything we just drew this frame.
    pygame.display.flip()

    # Wait so the loop runs at most 60 frames per second.
    # Without this, the game runs as fast as your computer allows.
    clock.tick(60)

# When the loop ends, shut PyGame down cleanly.
pygame.quit()

# ----- end of Step 2 -----