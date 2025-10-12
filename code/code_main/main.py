import tensorflow as tf
import numpy as np
import random

from data_pipeline import get_data_generators
from train_pipeline import train_model
from visualize_metrics import plot_metrics

# ---  Đặt seed để tái lập kết quả ---
seed = 42
tf.random.set_seed(seed)
np.random.seed(seed)
random.seed(seed)

# --- Load dữ liệu ---
train_gen, val_gen = get_data_generators(data_dir=r"D:\GITHUB\myProject\DFdetection\data\dataset")

# --- Train mô hình ---
model, history = train_model(train_gen, val_gen, epochs=10)

# --- Vẽ biểu đồ ---
plot_metrics(history)

# --- Kiểm tra mô hình hoạt động ổn ---
print("\nHuấn luyện hoàn tất, mô hình baseline_cnn.h5 đã được lưu!")
