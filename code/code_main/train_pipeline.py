import os
import tensorflow as tf
from tensorflow.keras.callbacks import ModelCheckpoint, TensorBoard
from model_cnn import build_baseline_cnn
from datetime import datetime

def train_model(train_gen, val_gen, epochs=10, checkpoint_path='checkpoints/baseline_cnn.h5'):
    # --- Tạo thư mục lưu checkpoint nếu chưa có ---
    os.makedirs(os.path.dirname(checkpoint_path), exist_ok=True)

    # ---  Kiểm tra xem có checkpoint cũ để resume không ---
    if os.path.exists(checkpoint_path):
        print(f" Phát hiện checkpoint cũ, tải lại từ: {checkpoint_path}")
        model = tf.keras.models.load_model(checkpoint_path)
    else:
        print(" Khởi tạo mô hình mới...")
        model = build_baseline_cnn(input_shape=(64, 64, 3))

    # --- Biên dịch mô hình ---
    model.compile(
        optimizer='adam',
        loss='binary_crossentropy',
        metrics=['accuracy']
    )

    # --- Callback ---
    checkpoint_cb = ModelCheckpoint(
        filepath=checkpoint_path,
        save_best_only=True,       # lưu mô hình tốt nhất (val_loss thấp nhất)
        monitor='val_loss',
        verbose=1
    )

    # TensorBoard log mỗi epoch
    log_dir = "logs"
    tensorboard_cb = TensorBoard(log_dir="logs_safe")
    log_dir = f"logs_safe/{datetime.now().strftime('%Y%m%d-%H%M%S')}"
    tensorboard_cb = TensorBoard(
        log_dir=log_dir,
        histogram_freq=1,
        write_graph=True,
        write_images=False
    )
    
    # --- Huấn luyện ---
    print("\n Bắt đầu quá trình huấn luyện...\n")
    history = model.fit(
        train_gen,                       # tập train
        validation_data=val_gen,         # tập validation
        epochs=epochs,
        callbacks=[checkpoint_cb, tensorboard_cb],
        verbose=1
    )

    # --- Trả kết quả ---
    return model, history
