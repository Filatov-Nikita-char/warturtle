from PIL import Image
import os

def shift_image_center(input_path, output_path, n, direction="down", fill_color=(0, 0, 0, 0)):
    """
    Добавляет пустое пространство сверху или снизу изображения,
    смещая тем самым визуальный центр.

    :param input_path: путь к исходному изображению
    :param output_path: путь для сохранения результата
    :param n: количество пикселей для добавления
    :param direction: "down" — добавить пустоту внизу (центр сместится вниз),
                      "up"   — добавить пустоту сверху (центр сместится вверх)
    :param fill_color: цвет заливки новой области (RGBA). По умолчанию прозрачный.
    """
    img = Image.open(input_path).convert("RGBA")
    w, h = img.size

    # Новый холст: ширина та же, высота увеличивается на n
    new_img = Image.new("RGBA", (w, h + n), fill_color)

    if direction == "down":
        # Изображение остаётся вверху, пустота добавляется внизу
        new_img.paste(img, (0, 0))
    elif direction == "up":
        # Изображение смещается вниз, пустота добавляется сверху
        new_img.paste(img, (0, n))
    else:
        raise ValueError("direction должен быть 'up' или 'down'")

    # Сохраняем с сохранением прозрачности
    new_img.save(output_path)
    print(f"Готово: {output_path} ({w}x{h} -> {w}x{h + n})")


if __name__ == "__main__":
    # ==== ЗАДАЙТЕ СВОИ ПАРАМЕТРЫ ЗДЕСЬ ====
    INPUT_PATH = "t26tower.png"        # путь к исходной фотографии
    OUTPUT_PATH = "t26_tower.png"  # путь для сохранения
    N = 8                         # на сколько пикселей добавить пустоты
    DIRECTION = "down"              # "down" — пустота внизу, "up" — пустота сверху
    # =====================================

    shift_image_center(INPUT_PATH, OUTPUT_PATH, N, DIRECTION)