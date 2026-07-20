import os
import random
import shutil

# -----------------------------
# Configuration
# -----------------------------

SOURCE_DIR = "dataset"
OUTPUT_DIR = "dataset_split"

TRAIN_RATIO = 0.70
VAL_RATIO = 0.15
TEST_RATIO = 0.15

random.seed(42)

# -----------------------------
# Create folders
# -----------------------------

for split in ["train", "val", "test"]:
    os.makedirs(os.path.join(OUTPUT_DIR, split), exist_ok=True)

# -----------------------------
# Process each class
# -----------------------------

classes = [
    d for d in os.listdir(SOURCE_DIR)
    if os.path.isdir(os.path.join(SOURCE_DIR, d))
]

print("\nFound Classes:")
print(classes)

for cls in classes:

    src = os.path.join(SOURCE_DIR, cls)

    images = [
        f for f in os.listdir(src)
        if f.lower().endswith((".jpg", ".jpeg", ".png"))
    ]

    random.shuffle(images)

    total = len(images)

    train_end = int(total * TRAIN_RATIO)
    val_end = train_end + int(total * VAL_RATIO)

    train_imgs = images[:train_end]
    val_imgs = images[train_end:val_end]
    test_imgs = images[val_end:]

    for split_name, split_imgs in zip(
        ["train", "val", "test"],
        [train_imgs, val_imgs, test_imgs]
    ):

        dst_folder = os.path.join(OUTPUT_DIR, split_name, cls)

        os.makedirs(dst_folder, exist_ok=True)

        for img in split_imgs:

            shutil.copy2(
                os.path.join(src, img),
                os.path.join(dst_folder, img)
            )

    print(
        f"{cls:25s}"
        f" Train:{len(train_imgs):4d}"
        f" Val:{len(val_imgs):4d}"
        f" Test:{len(test_imgs):4d}"
    )

print("\nDataset Split Completed Successfully!")