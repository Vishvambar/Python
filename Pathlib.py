from pathlib import Path 

path = Path("README.md")


print(path.name)
print(path.stem)
print(path.suffix)
print(path.parent)
print(path.exists())
print(path.is_file())
print(path.resolve())
print(str(path))

# Joining Paths 

folder = Path("output")

image_path = folder / "images" / "product.img"

print(image_path)



