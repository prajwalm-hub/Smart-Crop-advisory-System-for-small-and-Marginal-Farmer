"""
Train CNN soil classifier using MobileNetV2 transfer learning.
Dataset classes: Alluvial soil, Black Soil, Clay soil, Red soil

Usage:
    python train_soil_model.py
    python train_soil_model.py --data "C:/path/to/Dataset" --epochs 20
"""
import argparse
import os
import sys

import numpy as np
import tensorflow as tf
from tensorflow.keras import layers, Model
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.callbacks import EarlyStopping, ModelCheckpoint, ReduceLROnPlateau
from tensorflow.keras.preprocessing.image import ImageDataGenerator

# ── Config ───────────────────────────────────────────────────────────────────
IMG_SIZE    = 224
BATCH_SIZE  = 32
EPOCHS      = 20
MODEL_PATH  = os.path.join(os.path.dirname(__file__), "models", "soil_model.h5")

DEFAULT_DATASET = r"C:\Users\prajwal m\Downloads\archive (2)\Dataset"

CLASSES = ["Alluvial soil", "Black Soil", "Clay soil", "Red soil"]


def build_model(num_classes: int) -> Model:
    base = MobileNetV2(
        input_shape=(IMG_SIZE, IMG_SIZE, 3),
        include_top=False,
        weights="imagenet",
    )
    # Freeze base, fine-tune last 30 layers
    base.trainable = True
    for layer in base.layers[:-30]:
        layer.trainable = False

    inputs = tf.keras.Input(shape=(IMG_SIZE, IMG_SIZE, 3))
    x = base(inputs, training=False)
    x = layers.GlobalAveragePooling2D()(x)
    x = layers.BatchNormalization()(x)
    x = layers.Dense(256, activation="relu")(x)
    x = layers.Dropout(0.4)(x)
    x = layers.Dense(128, activation="relu")(x)
    x = layers.Dropout(0.3)(x)
    outputs = layers.Dense(num_classes, activation="softmax")(x)

    model = Model(inputs, outputs)
    model.compile(
        optimizer=tf.keras.optimizers.Adam(1e-4),
        loss="categorical_crossentropy",
        metrics=["accuracy"],
    )
    return model


def get_generators(dataset_dir: str):
    train_dir = os.path.join(dataset_dir, "Train")
    test_dir  = os.path.join(dataset_dir, "test")

    if not os.path.isdir(train_dir):
        sys.exit(f"[ERROR] Train folder not found: {train_dir}")

    train_gen = ImageDataGenerator(
        rescale=1.0 / 255,
        rotation_range=30,
        width_shift_range=0.2,
        height_shift_range=0.2,
        shear_range=0.1,
        zoom_range=0.2,
        horizontal_flip=True,
        brightness_range=[0.8, 1.2],
        fill_mode="nearest",
        validation_split=0.15,
    )

    train_data = train_gen.flow_from_directory(
        train_dir,
        target_size=(IMG_SIZE, IMG_SIZE),
        batch_size=BATCH_SIZE,
        class_mode="categorical",
        subset="training",
        shuffle=True,
    )

    val_data = train_gen.flow_from_directory(
        train_dir,
        target_size=(IMG_SIZE, IMG_SIZE),
        batch_size=BATCH_SIZE,
        class_mode="categorical",
        subset="validation",
        shuffle=False,
    )

    test_data = None
    if os.path.isdir(test_dir):
        test_gen = ImageDataGenerator(rescale=1.0 / 255)
        test_data = test_gen.flow_from_directory(
            test_dir,
            target_size=(IMG_SIZE, IMG_SIZE),
            batch_size=BATCH_SIZE,
            class_mode="categorical",
            shuffle=False,
        )

    return train_data, val_data, test_data


def train(dataset_dir: str, epochs: int):
    os.makedirs(os.path.dirname(MODEL_PATH), exist_ok=True)

    print(f"\n[INFO] Dataset  : {dataset_dir}")
    print(f"[INFO] Model    : {MODEL_PATH}")
    print(f"[INFO] Epochs   : {epochs}\n")

    train_data, val_data, test_data = get_generators(dataset_dir)

    print("[INFO] Class indices:", train_data.class_indices)

    model = build_model(num_classes=train_data.num_classes)
    model.summary()

    # Compute class weights to fix imbalanced dataset (Alluvial >> others)
    from sklearn.utils.class_weight import compute_class_weight
    classes_arr = np.array(sorted(train_data.class_indices.values()))
    cw = compute_class_weight(
        class_weight="balanced",
        classes=classes_arr,
        y=train_data.classes,
    )
    class_weights = {int(c): float(w) for c, w in zip(classes_arr, cw)}
    print("[INFO] Class weights (balancing imbalance):", class_weights)

    callbacks = [
        EarlyStopping(monitor="val_accuracy", patience=5, restore_best_weights=True, verbose=1),
        ModelCheckpoint(MODEL_PATH, monitor="val_accuracy", save_best_only=True, verbose=1),
        ReduceLROnPlateau(monitor="val_loss", factor=0.3, patience=3, min_lr=1e-7, verbose=1),
    ]

    print("\n[INFO] Training started ...\n")
    history = model.fit(
        train_data,
        validation_data=val_data,
        epochs=epochs,
        callbacks=callbacks,
        class_weight=class_weights,
    )

    best_val_acc = max(history.history.get("val_accuracy", [0]))
    print(f"\n[INFO] Best validation accuracy: {best_val_acc * 100:.2f}%")

    if test_data:
        loss, acc = model.evaluate(test_data, verbose=0)
        print(f"[INFO] Test accuracy: {acc * 100:.2f}%")

    print(f"[INFO] Model saved -> {MODEL_PATH}")

    # Save class-index mapping
    import json
    mapping = {str(v): k for k, v in train_data.class_indices.items()}
    mapping_path = os.path.join(os.path.dirname(MODEL_PATH), "soil_classes.json")
    with open(mapping_path, "w") as f:
        json.dump(mapping, f, indent=2)
    print(f"[INFO] Class mapping saved -> {mapping_path}")

    return model


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Train soil CNN classifier")
    parser.add_argument("--data",   default=DEFAULT_DATASET, help="Path to Dataset folder")
    parser.add_argument("--epochs", type=int, default=EPOCHS, help="Number of epochs")
    args = parser.parse_args()

    train(args.data, args.epochs)
