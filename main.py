import os

ENTRY = (
    "FORMULA: Studio product photo of [product, material, color], [key "
    "detail] facing camera, centered on [matte surface], [seamless "
    "background], [45-degree / eye-level / top-down] angle, 85mm lens, "
    "f/8, softbox key light camera-left, white fill card camera-right, "
    "soft contact shadow, true color, crisp label and texture, no hands, "
    "props, reflections or added text, square crop, premium e-commerce "
    "style.\n"
    "EXAMPLE: Studio product photo of a matte sage ceramic mug, handle "
    "angled to camera-right, centered on pale oak, warm off-white "
    "seamless background, 45-degree angle, 85mm lens, f/8, softbox key "
    "light camera-left, white fill card camera-right, soft contact "
    "shadow, true color, crisp glaze texture, no hands, props, "
    "reflections or added text, square crop, premium e-commerce style."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
