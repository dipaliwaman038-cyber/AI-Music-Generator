
import numpy as np
import tensorflow as tf
import os

# Load processed MIDI data
data = np.load("dataset/processed/music_data.npy")

print("Dataset loaded:", data.shape)

# Use pitch and velocity as input features
X = data[:-1, :2]

# Predict the next note's pitch and velocity
y = data[1:, :2]

# Normalize input and output
X = X.astype("float32")
y = y.astype("float32")

X[:, 0] = X[:, 0] / 127.0
X[:, 1] = X[:, 1] / 127.0

y[:, 0] = y[:, 0] / 127.0
y[:, 1] = y[:, 1] / 127.0

# Create neural network
model = tf.keras.Sequential([
    tf.keras.layers.Input(shape=(2,)),
    tf.keras.layers.Dense(128, activation="relu"),
    tf.keras.layers.Dense(128, activation="relu"),
    tf.keras.layers.Dense(2, activation="sigmoid")
])

# Compile model
model.compile(
    optimizer="adam",
    loss="mse",
    metrics=["mae"]
)

# Train model
model.fit(
    X,
    y,
    epochs=10,
    batch_size=256,
    validation_split=0.1
)

# Save trained model
os.makedirs("models", exist_ok=True)
model.save("models/music_generator.keras")

print("Model training completed!")
print("Model saved successfully!")
