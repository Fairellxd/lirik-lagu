import time

lyrics = [
    "look me in my hunter eyes",
    "i want you to be mine",
    "can't escape, i'm paralyzed",
    "lost in shadow,terrified",
    "look me in my hunter eyes",
    "i want you to be mine",
    "mirror lies, i feel alone",
    "trapped inside this broken zone"
    
]

def typing_animation(text, delay=0.05):
    for char in text:
        print(char, end="", flush=True)
        time.sleep(delay)
    print()

def show_lyrics(lyrics):
    print("")
    for line in lyrics:
        typing_animation(line)
        time.sleep(0.3)
    print("")

if __name__ == "__main__":
    show_lyrics(lyrics)