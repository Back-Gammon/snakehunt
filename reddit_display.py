import pygame
import time
import sys
import redditwarp.SYNC

client = redditwarp.SYNC.Client()
post = next(client.p.subreddit.pull.top('AskReddit', amount=1, time='hour'))

pygame.init()
screen = pygame.display.set_mode((900,300))
pygame.display.set_caption("Reddit Viewer")
font = pygame.font.Font(None, 32)
clock = pygame.time.Clock()

def main():
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # draw background
        screen.fill((20, 20, 20))

        # header text
        title = font.render("Posts from r/AskReddit:", True, (255, 255, 0))
        screen.blit(title, (20, 20))

        # display each alert
        y = 80
        words = post.title.split()
        line = ""
        for word in words:
            test_line = f"{line} {word}".strip()
            if font.size(test_line)[0] > 860:
                line_surface = font.render(line, True, (255, 255, 255))
                screen.blit(line_surface, (20, y))
                y += 35
                line = word
            else:
                line = test_line
        if line:
            line_surface = font.render(line, True, (255, 255, 255))
            screen.blit(line_surface, (20, y))
            y += 35

        # draw permalink
        link_surface = font.render(f"Link: reddit.com{post.permalink}", True, (100, 150, 255))
        screen.blit(link_surface, (20, y + 20))

        pygame.display.flip()
        clock.tick(30)

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()