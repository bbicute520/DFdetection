
from tensorflow.keras import layers, models

# --- Hàm xây dựng mô hình CNN ---
def build_baseline_cnn(input_shape=(64, 64, 3)):
    model = models.Sequential([
        layers.Input(shape=input_shape),

        # --- Tầng 1 ( Conv(32,3x3) -> ReLU -> MaxPool(2x2)) ---
        layers.Conv2D(32, (3,3), activation='relu', padding='same'),
        layers.MaxPooling2D(pool_size=(2,2)),

        # --- Tầng 2 (Conv(64,3x3) -> ReLU -> MaxPool(2x2)) ---
        layers.Conv2D(64, (3,3), activation='relu', padding='same'),
        layers.MaxPooling2D(pool_size=(2,2)),

        # Conv(128,3x3) -> ReLU -> Flatten -> Dense(128, ReLU) -> Dense(1, Sigmoid)

        # --- Tầng 3 ---
        layers.Conv2D(128, (3,3), activation='relu', padding='valid'),

        # --- Chuyển sang fully-connected ---
        layers.Flatten(),
        layers.Dense(128, activation='relu'),

        # --- Output layer ---
        layers.Dense(1, activation='sigmoid')
    ])

    return model

# model = build_baseline_cnn(input_shape=(64,64,3))

# model.compile(
#     optimizer='adam',
#     loss='binary_crossentropy',
#     metrics=['accuracy']
# )

# model.summary();