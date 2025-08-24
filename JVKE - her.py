import time

# link do viddeo: https://youtu.be/mpxEUex3dek?si=gAq7-qHUnd9ovgxW&t=60
# Letra da música: https://www.letras.mus.br/jvke/her/

def print_lyrics_with_effect(lyrics_data):
    """
    Imprime uma lista de letras com um efeito de digitação.
    Cada item na lista deve ser uma tupla (texto_da_linha, atraso_por_caractere).
    """
    for line, delay in lyrics_data:
        for char in line:
            print(char, end='', flush=True)
            time.sleep(delay)
        print()


# --- ÁREA DE CUSTOMIZAÇÃO ---
song_lyrics = [
    ("I've run for many miles trying to find love", 0.05),#1
    ("From a woman that could love me and never leave my side", 0.07),#2
    ("And I've run for many miles trying to get away from", 0.07),#3
    ("The things I'm afraid of and everything INSIDE (INSIDE)", 0.06),#4
    ("You say that we're already done (done)", 0.04),#5
    ("But what does that even mean?", 0.05),#6
    ("You tell me to open my eyes", 0.05),#7
    ("Thank God it was just a dream", 0.06),#8
    ("I guess that's how you know that it's love", 0.06),#9
    ("When you're scared to death they'll leave", 0.04),#10
    ("Just say that you'll never leave, ", 0.06),
    ("never leave ", 0.05),
    ("look me dead in my eyes", 0.1),
    ("(Dead in my) 'til the day that I die", 0.1),
    ("(Dead inside) I just wanna feel alive", 0.1),
    ("(With you, I'm alive) with you, I'm a-, uh", 0.1),
    ("Fell in love, but it left me lonely", 0.07),
    ("Tried to trust, but it burned me slowly", 0.1),
    ("I didn't know what I was looking for", 0.09),
    ("'Til I found heeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeer", 0.18),
    ("I found heeeeeeeeeeeeeeeeeeeeeeeer", 0.15),
    ("Whithout heeeeeeeeeeeeeeeeeeeeeeeer", 0.14),
]

# Executa a função passando a letra da música como um argumento
print_lyrics_with_effect(song_lyrics)
