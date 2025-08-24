import time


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
    ("I wanna da-", 0.06),
    ("I wanna dance in the lights", 0.05),
    ("I wanna ro-", 0.07),
    ("I wanna rock your body", 0.08),
    ("I wanna go", 0.08),
    ("I wanna go for a ride", 0.068),
    ("Hop in the music and", 0.07),
    ("Rock your body", 0.08),
    ("All night", 0.09),
    ("I wanna da-", 0.06),
    ("I wanna dance in the lights", 0.05),
    ("I wanna ro-", 0.07),
    ("I wanna rock your body", 0.08),
    ("I wanna go", 0.08),
    ("I wanna go for a ride", 0.068),
    ("Hop in the music and", 0.07),
    ("Rock your body", 0.08),
    ("All night", 0.09),
]

print_lyrics_with_effect(song_lyrics)
