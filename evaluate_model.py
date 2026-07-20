import tensorflow as tf
import numpy as np
import json
from sklearn.metrics import classification_report, confusion_matrix

# -----------------------------
# Load model
# -----------------------------
model = tf.keras.models.load_model("models/realwaste_classifier.keras")

with open("models/class_names.json", "r") as f:
    class_names = json.load(f)

# -----------------------------
# Load TEST dataset only
# -----------------------------
test_dataset = tf.keras.utils.image_dataset_from_directory(
    "dataset_split/test",
    image_size=(224, 224),
    batch_size=32,
    shuffle=False
)

test_dataset = test_dataset.map(
    lambda x, y: (
        tf.keras.applications.mobilenet_v2.preprocess_input(
            tf.cast(x, tf.float32)
        ),
        y
    )
)

# -----------------------------
# Prediction
# -----------------------------
predictions = model.predict(test_dataset, verbose=1)

y_pred = np.argmax(predictions, axis=1)
y_true = np.concatenate([y.numpy() for _, y in test_dataset])

# -----------------------------
# Accuracy
# -----------------------------
accuracy = np.mean(y_true == y_pred)

print("\n==========================")
print(f"Test Accuracy : {accuracy*100:.2f}%")
print("==========================")

# -----------------------------
# Report
# -----------------------------
print("\nClassification Report\n")

print(
    classification_report(
        y_true,
        y_pred,
        target_names=class_names,
        zero_division=0
    )
)

# -----------------------------
# Confusion Matrix
# -----------------------------
print("\nConfusion Matrix\n")
print(confusion_matrix(y_true, y_pred))