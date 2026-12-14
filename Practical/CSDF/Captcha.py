import random
import string
from captcha.image import ImageCaptcha
from PIL import Image


def generate_captcha_text(length=6):
    # Pool of 62 characters: a-z, A-Z, 0-9
    characters = string.ascii_letters + string.digits
    captcha_text = ""
    for _ in range(length):
        index = random.randint(0, len(characters) - 1)
        captcha_text += characters[index]
    return captcha_text


def verify_captcha(actual_captcha, user_input):
    return actual_captcha == user_input


if __name__ == "__main__":
    # 1. Initialize ImageCaptcha generator (width=280, height=90)
    image_generator = ImageCaptcha(width=280, height=90)

    # 2. Generate random 6-character CAPTCHA text
    captcha_text = generate_captcha_text(6)

    # 3. Save distorted CAPTCHA as PNG image and display it
    image_file = "CAPTCHA.png"
    image_generator.write(captcha_text, image_file)
    print(f"CAPTCHA image saved as '{image_file}'. Opening image...")

    img = Image.open(image_file)
    img.show()

    # 4. Ask user to enter text shown in the image and verify
    user_input = input("Enter the characters shown in the CAPTCHA image: ").strip()

    if verify_captcha(captcha_text, user_input):
        print("Output: CAPTCHA Matched! Human Verified.")
    else:
        print(f"Output: CAPTCHA Not Matched! (Expected: {captcha_text})")
