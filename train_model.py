import tensorflow as tf
import numpy as np
import json
import matplotlib.pyplot as plt

# ==========================================
# SETTINGS
# ==========================================

IMG_SIZE = (224, 224)
BATCH_SIZE = 32
EPOCHS = 15

# ==========================================
# LOAD DATASETS
# ==========================================

train_dataset = tf.keras.utils.image_dataset_from_directory(
    "dataset_split/train",
    image_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    shuffle=True
)

val_dataset = tf.keras.utils.image_dataset_from_directory(
    "dataset_split/val",
    image_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    shuffle=False
)

class_names = train_dataset.class_names

print("\nDetected Classes:")
for i, cls in enumerate(class_names):
    print(f"{i}: {cls}")

# ==========================================
# PREPROCESS
# ==========================================

AUTOTUNE = tf.data.AUTOTUNE

train_dataset = train_dataset.map(
    lambda x, y: (
        tf.keras.applications.mobilenet_v2.preprocess_input(
            tf.cast(x, tf.float32)
        ),
        y
    )
).prefetch(AUTOTUNE)

val_dataset = val_dataset.map(
    lambda x, y: (
        tf.keras.applications.mobilenet_v2.preprocess_input(
            tf.cast(x, tf.float32)
        ),
        y
    )
).prefetch(AUTOTUNE)

# ==========================================
# BUILD MODEL
# ==========================================

base_model = tf.keras.applications.MobileNetV2(
    weights="imagenet",
    include_top=False,
    input_shape=(224, 224, 3)
)

base_model.trainable = False

model = tf.keras.Sequential([
    base_model,
    tf.keras.layers.GlobalAveragePooling2D(),
    tf.keras.layers.Dropout(0.3),
    tf.keras.layers.Dense(
        len(class_names),
        activation="softmax"
    )
])

model.compile(
    optimizer="adam",
    loss="sparse_categorical_crossentropy",
    metrics=["accuracy"]
)

# ==========================================
# TRAIN
# ==========================================

history = model.fit(
    train_dataset,
    validation_data=val_dataset,
    epochs=EPOCHS
)

# ==========================================
# SAVE MODEL
# ==========================================

model.save("models/realwaste_classifier.keras")

with open("models/class_names.json", "w") as f:
    json.dump(class_names, f)

print("\nTraining Completed!")
print("Model saved to models/realwaste_classifier.keras")
print("Class names saved to models/class_names.json")

# ==========================================
# PLOT RESULTS
# ==========================================

plt.figure(figsize=(10,5))

plt.plot(history.history["accuracy"], label="Train Accuracy")
plt.plot(history.history["val_accuracy"], label="Validation Accuracy")

plt.xlabel("Epoch")
plt.ylabel("Accuracy")
plt.title("Training Accuracy")

plt.legend()

plt.savefig("reports/training_results.png")

print("Training graph saved to reports/training_results.png")