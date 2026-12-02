import gear5
import os

gear5.compress("photo.jpg", "compressed.jpg", quality=50)

original = os.path.getsize("photo.jpg")
compressed = os.path.getsize("compressed.jpg")

print("Original size:", original / 1024, "KB")
print("Compressed size:", compressed / 1024, "KB")

reduction = (1 - compressed / original) * 100

print(f"Size reduction: {reduction:.2f}%")