import tensorflow as tf
from tensorflow.keras import layers, models
import numpy as np

# create a tiny model compatible with 38 classes and image size 128x128x3
num_classes = 38
model = models.Sequential([
    layers.Input(shape=(128,128,3)),
    layers.Rescaling(1./255),
    layers.Conv2D(8, 3, activation='relu'),
    layers.MaxPooling2D(),
    layers.Conv2D(16, 3, activation='relu'),
    layers.MaxPooling2D(),
    layers.Flatten(),
    layers.Dense(64, activation='relu'),
    layers.Dense(num_classes, activation='softmax')
])

model.compile(optimizer='adam', loss='sparse_categorical_crossentropy')

# Save the model
model.save('trained_plant_disease_model.keras')
print('Dummy model saved as trained_plant_disease_model.keras')
