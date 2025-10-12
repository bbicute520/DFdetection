from tensorflow.keras.preprocessing.image import ImageDataGenerator

def get_data_generators(data_dir=r"D:\GITHUB\myProject\DFdetection\data\dataset", img_size=(64, 64), batch_size=32):
    # --- Augmentation & normalization cho train ---
    train_datagen = ImageDataGenerator(
        rescale=1./255,
        rotation_range=15,
        width_shift_range=0.1,
        height_shift_range=0.1,
        horizontal_flip=True
    )

    # --- Chỉ normalization cho validation ---
    val_datagen = ImageDataGenerator(rescale=1./255)
    
    # --- Tập train ---
    train_gen = train_datagen.flow_from_directory(
        directory=f'{data_dir}/train',
        target_size=img_size,
        batch_size=batch_size,
        class_mode='binary'
    )

    # --- Tập val ---
    val_gen = val_datagen.flow_from_directory(
        directory=f'{data_dir}/val',
        target_size=img_size,
        batch_size=batch_size,
        class_mode='binary'
    )

    return train_gen, val_gen
