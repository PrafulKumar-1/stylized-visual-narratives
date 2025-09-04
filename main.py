import numpy as np
import tensorflow as tf
import tensorflow_hub as hub
from PIL import Image
import matplotlib.pyplot as plt

# Function to load an image
def load_image(image_path, max_dim=512):
    img = tf.io.read_file(image_path)
    img = tf.image.decode_image(img, channels=3)
    img = tf.image.convert_image_dtype(img, tf.float32)

    shape = tf.cast(tf.shape(img)[:-1], tf.float32)
    long_dim = max(shape)
    scale = max_dim / long_dim

    new_shape = tf.cast(shape * scale, tf.int32)

    img = tf.image.resize(img, new_shape)
    img = img[tf.newaxis, :]
    return img

# Function to display an image
def imshow(image, title=None):
    if len(image.shape) > 3:
        image = tf.squeeze(image, axis=0)

    plt.imshow(image)
    if title:
        plt.title(title)
    plt.axis('off')

# Load the style transfer model from TensorFlow Hub
hub_model = hub.load('https://tfhub.dev/google/magenta/arbitrary-image-stylization-v1-256/2')

# Synthetic image data (replace with actual image loading later)
# Create dummy images as numpy arrays
def create_dummy_image(width, height, color):
    return np.full((height, width, 3), color, dtype=np.float32)

# Story Images (replace with actual image paths)
content_images = [
    create_dummy_image(256, 256, [0.8, 0.2, 0.2]),  # Reddish
    create_dummy_image(256, 256, [0.2, 0.8, 0.2]),  # Greenish
    create_dummy_image(256, 256, [0.2, 0.2, 0.8])   # Blueish
]

# Style Image (replace with actual image path)
style_image = create_dummy_image(256, 256, [0.6, 0.4, 0.1]) # Brownish

# Convert numpy arrays to TensorFlow tensors
content_images = [tf.convert_to_tensor(img[np.newaxis, ...]) for img in content_images]
style_image = tf.convert_to_tensor(style_image[np.newaxis, ...])

# Apply style transfer to each content image
stylized_images = []
for content_image in content_images:
    stylized_image = hub_model(tf.constant(content_image), tf.constant(style_image))[0]
    stylized_images.append(stylized_image)

# Display the results (first 3 images)
plt.figure(figsize=(15, 5))
for i in range(min(3, len(stylized_images))):
    plt.subplot(1, 3, i+1)
    imshow(stylized_images[i], title=f'Stylized Image {i+1}')
plt.show()