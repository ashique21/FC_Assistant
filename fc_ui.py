import pygame
import threading
import time

pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.RESIZABLE)
pygame.display.set_caption("FC Assistant - Advanced UI")

BLACK = (10, 10, 20)
NEON_BLUE = (0, 200, 255)
GREEN = (0, 255, 0)
WHITE = (255, 255, 255)

font = pygame.font.Font("font1.ttf", 25)
font.set_bold(True)

listening = False
response_text = ""
chat_history = []
scroll_offset = 0  


CHATBOX_X = WIDTH // 6
CHATBOX_Y = HEIGHT // 6
CHATBOX_WIDTH = WIDTH * 2 // 3
CHATBOX_HEIGHT = HEIGHT * 2 // 3
CHAT_PADDING = 15
CORNER_RADIUS = 20  
MAX_MESSAGES = 15  

def wrap_text(text, font, max_width):
    """Wrap text so it doesn't exceed max_width."""
    words = text.split(' ')
    lines = []
    current_line = ""
    
    for word in words:
        test_line = current_line + word + " "
        if font.size(test_line)[0] < max_width:
            current_line = test_line
        else:
            lines.append(current_line.strip())
            current_line = word + " "
    
    lines.append(current_line.strip())
    return lines

def update_ui(state, text=""):
    """Update UI state dynamically and enable live scrolling."""
    global listening, response_text, chat_history, scroll_offset
    listening = state
    if text and (not chat_history or chat_history[-1] != text):
        chat_history.append(text)
        if len(chat_history) > MAX_MESSAGES:
            chat_history.pop(0)  
        
        
        if scroll_offset == len(chat_history) - MAX_MESSAGES or scroll_offset == 0:
            scroll_offset = max(0, len(chat_history) - MAX_MESSAGES) 
    
    response_text = text

def draw_ui():
    """Draw UI elements."""
    screen.fill(BLACK)
    
    
    chatbox_color = GREEN if listening else NEON_BLUE
    pygame.draw.rect(screen, chatbox_color, (CHATBOX_X, CHATBOX_Y, CHATBOX_WIDTH, CHATBOX_HEIGHT), border_radius=CORNER_RADIUS, width=3)
    
    
    y_offset = CHATBOX_Y + CHAT_PADDING
    visible_lines = []
    
    for chat in chat_history:
        wrapped_lines = wrap_text(chat, font, CHATBOX_WIDTH - 2 * CHAT_PADDING)
        visible_lines.extend(wrapped_lines)
    
    
    start_index = max(0, len(visible_lines) - MAX_MESSAGES + scroll_offset)
    visible_lines = visible_lines[start_index:start_index + MAX_MESSAGES]
    
    for line in visible_lines:
        if y_offset + font.get_height() <= CHATBOX_Y + CHATBOX_HEIGHT - CHAT_PADDING: 
            text_surface = font.render(line, True, WHITE)
            screen.blit(text_surface, (CHATBOX_X + CHAT_PADDING, y_offset))
        y_offset += font.get_height() + 2  
    
    pygame.display.flip()

def handle_events():
    """Handle user input for manual scrolling."""
    global scroll_offset
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            return False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                scroll_offset = max(0, scroll_offset - 1)  
            elif event.key == pygame.K_DOWN:
                scroll_offset = min(len(chat_history) - MAX_MESSAGES, scroll_offset + 1) 
    return True

def run_ui():
    """Main UI loop."""
    global running
    running = True
    while running:
        running = handle_events()
        draw_ui()
        pygame.display.update()
        time.sleep(0.05)  
    pygame.quit()

if __name__ == "__main__":
    ui_thread = threading.Thread(target=run_ui)
    ui_thread.start()
