from pathlib import Path
import random
import shutil

# -----------------------------
# Configuration
# -----------------------------

SOURCE_DIR = Path("app/ml/datasets/plant_disease")

TRAIN_DIR = SOURCE_DIR / "train"
VAL_DIR = SOURCE_DIR / "val"

TRAIN_RATIO = 0.8
RANDOM_SEED = 42

random.seed(RANDOM_SEED)

IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".JPG", ".JPEG", ".PNG"}

print("=" * 60)
print("Preparing Plant Disease Dataset")
print("=" * 60)

# Remove previous split if it exists
for folder in [TRAIN_DIR, VAL_DIR]:
    if folder.exists():
        print(f"Removing existing folder: {folder}")
        shutil.rmtree(folder)

TRAIN_DIR.mkdir(parents=True, exist_ok=True)
VAL_DIR.mkdir(parents=True, exist_ok=True)

# Read disease folders
class_folders = [
    folder
    for folder in SOURCE_DIR.iterdir()
    if folder.is_dir()
    and folder.name not in ["train", "val"]
]

print(f"\nFound {len(class_folders)} disease classes.\n")

total_images = 0

for class_folder in sorted(class_folders):

    images = [
        img
        for img in class_folder.iterdir()
        if img.suffix in IMAGE_EXTENSIONS
    ]

    random.shuffle(images)

    split = int(len(images) * TRAIN_RATIO)

    train_images = images[:split]
    val_images = images[split:]

    train_class = TRAIN_DIR / class_folder.name
    val_class = VAL_DIR / class_folder.name

    train_class.mkdir(parents=True, exist_ok=True)
    val_class.mkdir(parents=True, exist_ok=True)

    for image in train_images:
        shutil.copy2(image, train_class / image.name)

    for image in val_images:
        shutil.copy2(image, val_class / image.name)

    total_images += len(images)

    print(
        f"{class_folder.name:<45}"
        f"Train: {len(train_images):4}   "
        f"Val: {len(val_images):4}"
    )

print("\n" + "=" * 60)
print(f"Dataset Ready!")
print(f"Classes : {len(class_folders)}")
print(f"Images  : {total_images}")
print("=" * 60)