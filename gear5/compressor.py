from PIL import Image

def compress(input_path, output_path, quality=50):
    with Image.open(input_path) as img:
        img = img.convert("RGB")
        img.save(output_path, format="JPEG",
                 quality=quality, optimize=True)

    print("Image compressed successfully!")