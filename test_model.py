import tensorflow as tf
import numpy as np

print("Loading model...")

model = tf.keras.models.load_model("models/realwaste_classifier.keras")

print("Model Loaded")

dummy = np.random.rand(1,224,224,3).astype("float32")

print("Running prediction...")

pred = model.predict(dummy)

print("Prediction Success!")

print(pred.shape)