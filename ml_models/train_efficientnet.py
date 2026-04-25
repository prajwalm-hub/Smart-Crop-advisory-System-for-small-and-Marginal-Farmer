import os
import tensorflow as tf
from tensorflow.keras import layers, models, applications
import json
import collections

# ====== CONFIGURATION ======
# Point this to your new dataset directory (e.g., PlantDoc or RoCoLe + Plantvillage)
# Structure should be:
# dataset/
# ├── Apple___Apple_scab/
# ├── Apple___Black_rot/
# └── ...
DATASET_DIR = "dataset/" 
BATCH_SIZE = 32
IMG_SIZE = 224 # EfficientNetB0 default size
EPOCHS = 20

def create_dataset(directory):
    """Loads the dataset from the directory tree, with an 80/20 train/validation split."""
    print(f"Loading data from {directory}...")
    
    train_ds = tf.keras.utils.image_dataset_from_directory(
        directory,
        validation_split=0.2,
        subset="training",
        seed=123,
        image_size=(IMG_SIZE, IMG_SIZE),
        batch_size=BATCH_SIZE,
        label_mode='categorical'
    )
    
    val_ds = tf.keras.utils.image_dataset_from_directory(
        directory,
        validation_split=0.2,
        subset="validation",
        seed=123,
        image_size=(IMG_SIZE, IMG_SIZE),
        batch_size=BATCH_SIZE,
        label_mode='categorical'
    )
    class_names = train_ds.class_names
    print(f"Found {len(class_names)} classes: {class_names}")
    
    # Save classes to JSON 
    with open('efficientnet_classes.json', 'w') as f:
        json.dump(class_names, f, indent=4)
        
    return train_ds, val_ds, class_names

def calculate_class_weights(dataset_dir):
    """Calculates class weights for heavily imbalanced real-world datasets."""
    counts = {}
    for class_name in os.listdir(dataset_dir):
        class_path = os.path.join(dataset_dir, class_name)
        if os.path.isdir(class_path):
            counts[class_name] = len(os.listdir(class_path))
            
    total = sum(counts.values())
    num_classes = len(counts)
    
    class_weights = {}
    # order by sorted directory names (keras default)
    sorted_classes = sorted(counts.keys())
    for i, cls in enumerate(sorted_classes):
        # Weight formula: N / (C * n_i)
        class_weights[i] = total / (num_classes * counts[cls])
        
    return class_weights

def build_model(num_classes):
    """Builds an EfficientNetV2B0 model with Data Augmentation baked into the graph."""
    
    # Data Augmentation Block (Runs on GPU, active only during training)
    data_augmentation = tf.keras.Sequential([
        layers.RandomFlip("horizontal_and_vertical"),
        layers.RandomRotation(0.2), # 20% rotation
        layers.RandomZoom(0.15),
        layers.RandomContrast(0.1),
    ], name="data_augmentation")
    
    # EfficientNetV2 (Built-in rescaling, unlike MobileNetV2 which needed manual rescale)
    base_model = applications.EfficientNetV2B0(
        include_top=False,
        weights='imagenet',
        input_shape=(IMG_SIZE, IMG_SIZE, 3)
    )
    
    # Freeze the base model for initial training phase
    base_model.trainable = False

    inputs = tf.keras.Input(shape=(IMG_SIZE, IMG_SIZE, 3))
    x = data_augmentation(inputs)
    x = base_model(x, training=False)
    x = layers.GlobalAveragePooling2D()(x)
    x = layers.Dense(256, activation='relu')(x)
    x = layers.Dropout(0.4)(x)
    outputs = layers.Dense(num_classes, activation='softmax')(x)

    model = tf.keras.Model(inputs, outputs)
    
    model.compile(
        optimizer=tf.keras.optimizers.Adam(learning_rate=0.001),
        loss='categorical_crossentropy',
        metrics=['accuracy']
    )
    
    return model, base_model

def main():
    if not os.path.exists(DATASET_DIR):
        print(f"ERROR: Dataset directory '{DATASET_DIR}' not found.")
        print("Please place your training images in this folder and try again.")
        return

    train_ds, val_ds, class_names = create_dataset(DATASET_DIR)
    
    # Optimization for data loading speed
    AUTOTUNE = tf.data.AUTOTUNE
    train_ds = train_ds.prefetch(buffer_size=AUTOTUNE)
    val_ds = val_ds.prefetch(buffer_size=AUTOTUNE)
    
    class_weights = calculate_class_weights(DATASET_DIR)
    
    model, base_model = build_model(len(class_names))
    
    # Callbacks
    # Early stopping prevents overtraining on false patterns
    early_stop = tf.keras.callbacks.EarlyStopping(patience=5, restore_best_weights=True)
    # Learning rate decay
    reduce_lr = tf.keras.callbacks.ReduceLROnPlateau(factor=0.5, patience=3)

    print("--- Phase 1: Training HEAD ONLY ---")
    model.fit(
        train_ds,
        validation_data=val_ds,
        epochs=EPOCHS,
        class_weight=class_weights, # Handles imbalanced datasets
        callbacks=[early_stop, reduce_lr]
    )
    
    print("--- Phase 2: FINE TUNING (Unfreezing top 20 layers) ---")
    base_model.trainable = True
    for layer in base_model.layers[:-20]:
        layer.trainable = False
        
    model.compile(
        optimizer=tf.keras.optimizers.Adam(learning_rate=1e-5), # Very small learning rate!
        loss='categorical_crossentropy',
        metrics=['accuracy']
    )
    
    model.fit(
        train_ds,
        validation_data=val_ds,
        epochs=10, # Fine tune for 10 more epochs
        class_weight=class_weights,
        callbacks=[early_stop]
    )

    # Save cleanly as Keras 3 native format - Goodbye to H5 weight bugs!
    save_path = 'efficientnet_model.keras'
    model.save(save_path)
    print(f"Model successfully saved to {save_path}")

if __name__ == '__main__':
    main()
