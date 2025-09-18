from PIL import Image, ImageDraw


font_3x5 = {
    'A': ["XXX",
          "X X",
          "XXX",
          "X X",
          "X X"],
    'B': ["XXX",
          "X X",
          "XX ",
          "X X",
          "XXX"],
    'C': [" XX",
          "X  ",
          "X  ",
          "X  ",
          " XX"],
    'D': ["XX ",
          "X X",
          "X X",
          "X X",
          "XX "],
    'E': ["XXX",
          "X  ",
          "XX ",
          "X  ",
          "XXX"],
    'F': ["XXX",
          "X  ",
          "XX ",
          "X  ",
          "X  "],
    'G': [" XX",
          "X  ",
          "X X",
          "X X",
          " XX"],
    'H': ["X X",
          "X X",
          "XXX",
          "X X",
          "X X"],
    'I': ["XXX",
          " X ",
          " X ",
          " X ",
          "XXX"],
    'J': ["  X",
          "  X",
          "  X",
          "X X",
          "XXX"],
    'K': ["X X",
          "X X",
          "XX ",
          "X X",
          "X X"],
    'L': ["X  ",
          "X  ",
          "X  ",
          "X  ",
          "XXX"],
    'M': ["X X",
          "XXX",
          "XXX",
          "X X",
          "X X"],
    'N': ["X X",
          "XXX",
          "XXX",
          "XXX",
          "X X"],
    'O': ["XXX",
          "X X",
          "X X",
          "X X",
          "XXX"],
    'P': ["XXX",
          "X X",
          "XXX",
          "X  ",
          "X  "],
    'Q': ["XXX",
          "X X",
          "X X",
          "XXX",
          "XXX"],
    'R': ["XX ",
          "X X",
          "XX ",
          "X X",
          "X X"],
    'S': ["XXX",
          "X  ",
          "XXX",
          "  X",
          "XXX"],
    'T': ["XXX",
          " X ",
          " X ",
          " X ",
          " X "],
    'U': ["X X",
          "X X",
          "X X",
          "X X",
          "XXX"],
    'V': ["X X",
          "X X",
          "X X",
          "X X",
          " X "],
    'W': ["X X",
          "X X",
          "XXX",
          "XXX",
          "X X"],
    'X': ["X X",
          "X X",
          " X ",
          "X X",
          "X X"],
    'Y': ["X X",
          "X X",
          " X ",
          " X ",
          " X "],
    'Z': ["XXX",
          "  X",
          " X ",
          "X  ",
          "XXX"],

    '0': ["XXX",
          "X X",
          "X X",
          "X X",
          "XXX"],
    '1': [" X ",
          "XX ",
          " X ",
          " X ",
          "XXX"],
    '2': ["XXX",
          "  X",
          "XXX",
          "X  ",
          "XXX"],
    '3': ["XXX",
          "  X",
          " XX",
          "  X",
          "XXX"],
    '4': ["X X",
          "X X",
          "XXX",
          "  X",
          "  X"],
    '5': ["XXX",
          "X  ",
          "XXX",
          "  X",
          "XXX"],
    '6': ["XXX",
          "X  ",
          "XXX",
          "X X",
          "XXX"],
    '7': ["XXX",
          "  X",
          "  X",
          "  X",
          "  X"],
    '8': ["XXX",
          "X X",
          "XXX",
          "X X",
          "XXX"],
    '9': ["XXX",
          "X X",
          "XXX",
          "  X",
          "XXX"],

    '!': [" X ",
          " X ",
          " X ",
          "   ",
          " X "],
    '?': ["XXX",
          "  X",
          " XX",
          "   ",
          " X "],
    '.': ["   ",
          "   ",
          "   ",
          "   ",
          " X "],
    ',': ["   ",
          "   ",
          "   ",
          " X ",
          "X  "],
    ':': ["   ",
          " X ",
          "   ",
          " X ",
          "   "],
    '-': ["   ",
          "   ",
          "XXX",
          "   ",
          "   "],
    ' ': ["   ",
          "   ",
          "   ",
          "   ",
          "   "]
}


font_5x5 = {
    'N': [
        "X  X",
        "XX X",
        "X XX",
        "X  X",
        "X  X"
    ],
    'W': [
        "X   X",
        "X   X",
        "X X X",
        "X X X",
        " X X "
    ],
    'M': [
        " X X ",
        "X X X",
        "X X X",
        "X   X",
        "X   X"
    ],
    'Q': [
        "XXXXX",
        "X   X",
        "X   X",
        "X  X ",
        "XXX X"
    ]
}

def get_font_for_letter(letter: str):

    letter = letter.upper()
    if letter in font_5x5:
        return font_5x5[letter]
    return font_3x5.get(letter, font_3x5[' '])

def create_letter_image(letter: str, scale: int = 5) -> Image.Image:

    grid = get_font_for_letter(letter)
    char_width = len(grid[0])
    char_height = len(grid)


    img = Image.new('1', ((char_width + 1) * scale, char_height * scale), color=1)
    draw = ImageDraw.Draw(img)

    for y, row in enumerate(grid):
        for x, pixel in enumerate(row):
            if pixel.upper() == 'X':
                draw.rectangle(
                    [x * scale, y * scale, (x + 1) * scale - 1, (y + 1) * scale - 1],
                    fill=0
                )
    return img

def create_text_gif(text: str, output_filename="output.gif", scale=5, frame_duration=200):

    frames = []

    letter_images = [create_letter_image(c, scale=scale) for c in text]

    total_width = sum(img.width for img in letter_images)
    char_height = letter_images[0].height if letter_images else 0

    canvas = Image.new('1', (total_width, char_height), color=1)

    x_offset = 0
    for img in letter_images:
        canvas.paste(img, (x_offset, 0))
        frames.append(canvas.copy())
        x_offset += img.width


    frames[0].save(output_filename, save_all=True, append_images=frames[1:], loop=0, duration=frame_duration)
    print(f"GIF saved as {output_filename}")


if __name__ == "__main__":
    create_text_gif(
        text="SKILL ISSUE",
        output_filename="1test.gif",
        scale=6,
        frame_duration=150
    )
