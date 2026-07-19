import os
import random
from rich import print
from rich.panel import Panel

data = [
  {
    "book": "John",
    "chapter": 3,
    "verse": 16,
    "text": "For God so loved the world, that he gave his only Son, that whoever believes in him should not perish but have eternal life."
  },
  {
    "book": "Jeremiah",
    "chapter": 29,
    "verse": 11,
    "text": "For I know the plans I have for you, declares the Lord, plans for welfare and not for evil, to give you a future and a hope."
  },
  {
    "book": "Philippians",
    "chapter": 4,
    "verse": 13,
    "text": "I can do all things through him who strengthens me."
  },
  {
    "book": "Proverbs",
    "chapter": 3,
    "verse": 5,
    "text": "Trust in the Lord with all your heart, and do not lean on your own understanding."
  },
  {
    "book": "Isaiah",
    "chapter": 41,
    "verse": 10,
    "text": "Fear not, for I am with you; be not dismayed, for I am your God; I will strengthen you, I will help you, I will uphold you with my righteous right hand."
  },
  {
    "book": "Joshua",
    "chapter": 1,
    "verse": 9,
    "text": "Have I not commanded you? Be strong and courageous. Do not be frightened, and do not be dismayed, for the Lord your God is with you wherever you go."
  },
  {
    "book": "Romans",
    "chapter": 8,
    "verse": 28,
    "text": "And we know that for those who love God all things work together for good, for those who are called according to his purpose."
  },
  {
    "book": "Psalms",
    "chapter": 23,
    "verse": 1,
    "text": "The Lord is my shepherd; I shall not want."
  },
  {
    "book": "Matthew",
    "chapter": 6,
    "verse": 33,
    "text": "But seek first the kingdom of God and his righteousness, and all these things will be added to you."
  },
  {
    "book": "1 Corinthians",
    "chapter": 16,
    "verse": 14,
    "text": "Let all that you do be done in love."
  }
]


while True:
    match os.name:
        case "posix": os.system("clear")
        case "nt": os.system("cls")
    
    print("""[white]
       ,||,                             ▓▓▓▓▓▓    ▓▓▓▓▓▓
       ||||                           ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
   _ _ |||| _ _                      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
  (============)                     ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
   `"" |||| ""`                       ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
       ||||                             ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
       ||||                               ▓▓▓▓▓▓▓▓▓▓▓▓
       ||||                                 ▓▓▓▓▓▓▓▓
       ||||                                   ▓▓▓▓
       ||||                                    ▓▓
      /||||\\
     [======]


    """)

    verse = random.choice(data)
    content = (
        f"[bold green]{verse["book"]} {verse["chapter"]}:{verse["verse"]}\n"
        f"[bold white]{verse["text"]}"
    )

    print(Panel(content, title="[bold yellow]Verse of the day", expand=False, width=80, border_style="yellow"))
    break