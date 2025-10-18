import time
import sys
import random

def type_lyric(line, speed=0.03):
    """Prints each character one by one like real typing"""
    for char in line:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(speed + random.uniform(0.005, 0.015))  # randomize typing speed a bit
    print()  # move to next line

def print_lyrics():
    lyrics = [
        "Mein ab kyun hosh may aata nahi?",
        "Sukoon yeh dil kyun paata nahi?",
        "Kyun torun khud se jo thay waaday",
        "Ke ab yeh ishq nibhaana nahi",
        "Mein morrun tum se jo yeh chehra",
        "Dobara nazar milana nahi",
        "Yeh duniya jaanay mera dard",
        "Tujhe yeh nazar kyun aata nahi?"
    ]

    delays = [2.0, 1.8, 2.1, 2.4, 1.7, 2.0, 1.9, 2.2]

    print("\nOne last message to you 💔\n")
    time.sleep(1.2)

    for i, line in enumerate(lyrics):
        type_lyric(line)
        time.sleep(delays[i])

print_lyrics()
