import tensorflow as tf 

from tensorflow.keras.models import Sequential

from tensorflow.keras.layers import (Conv2D, MaxPooling2D, Flatten, Dense, Dropout)

from tensorflow.keras.preprocessing.image import ImageDataGenerator

datagen = ImageDataGenerator(
    rescale=1./255,
    validation_split=0.2
)

train_data = datagen.flow_from_directory(
    directory="PlantVillage",
    target_size=(128,128),
    batch_size=32,
    class_mode="categorical",
    subset="training",
    shuffle=True
)

validate_data = datagen.flow_from_directory(
    directory="PlantVillage",
    target_size=(128,128),
    batch_size=32,
    class_mode="categorical",
    subset="validation",
    shuffle=True
)


print("\nClass Labels:")
print(train_data.class_indices)

model = Sequential([
    Conv2D(
        filters=32,
        kernel_size=(3,3),
        activation='relu',
        input_shape=(128,128,3)
    ),

    MaxPooling2D(pool_size=(2,2)),

    Conv2D(
        filters=64,
        kernel_size=(3,3),
        activation='relu'
    ),

    MaxPooling2D(pool_size=(2,2)),

    Conv2D(
        filters=128,
        kernel_size=(3,3),
        activation='relu'
    ),

    MaxPooling2D(pool_size=(2,2)),

    Flatten(),

    Dense(
        units=128,
        activation='relu'
    ),

    
    Dropout(0.5),


    
    Dense(
        units=train_data.num_classes,
        activation='softmax'
    )

])

model.summary()

model.compile(
    optimizer='adam',
    loss='categorical_crossentropy',
    metrics=['accuracy']
)

history = model.fit(
    train_data,
    validation_data=validate_data,
    epochs=10
)

loss,accuracy = model.evaluate(validate_data)
print("\n==========================")
print("MODEL PERFORMANCE")
print("==========================")
print(f"Loss: {loss:.4f}")
print(f"Accuracy: {accuracy * 100:.2f}%")
print("==========================\n")

model.save("plant_disease_model.h5")

print("Model Saved Succesfully")