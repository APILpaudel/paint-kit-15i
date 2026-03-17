import os
import sys
from PIL import Image

def resize_image(input_path, output_path, size):
    """Resize the image to the specified size and save it."""
    try:
        with Image.open(input_path) as img:
            img = img.resize(size, Image.Resampling.LANCZOS)
            img.save(output_path)
            print(f"Resized {input_path} and saved to {output_path}")
    except Exception as e:
        print(f"Error processing {input_path}: {e}")

def batch_resize_images(input_directory, output_directory, size):
    """Resize all images in the input directory and save to the output directory."""
    if not os.path.exists(input_directory):
        print(f"Error: Input directory '{input_directory}' does not exist.")
        sys.exit(1)
    
    if not os.path.exists(output_directory):
        os.makedirs(output_directory)

    for filename in os.listdir(input_directory):
        if filename.lower().endswith(('.png', '.jpg', '.jpeg', '.gif', '.bmp')):
            input_path = os.path.join(input_directory, filename)
            output_path = os.path.join(output_directory, filename)
            resize_image(input_path, output_path, size)
        else:
            print(f"Skipping {filename}, not an image.")

def main():
    if len(sys.argv) != 4:
        print("Usage: python resize_images.py <input_directory> <output_directory> <width,height>")
        sys.exit(1)

    input_directory = sys.argv[1]
    output_directory = sys.argv[2]
    size_str = sys.argv[3]

    try:
        if ',' not in size_str or size_str.count(',') != 1:
            raise ValueError("Size must contain exactly one comma")
        width, height = map(int, size_str.split(','))
        if width <= 0 or height <= 0:
            raise ValueError("Width and height must be positive integers")
        size = (width, height)
    except ValueError as e:
        print(f"Error: Size must be in the format width,height (e.g., 800,600). {e}")
        sys.exit(1)

    batch_resize_images(input_directory, output_directory, size)

if __name__ == "__main__":
    main()

# TODO: Add support for more image formats and options for maintaining aspect ratio.
# TODO: Consider adding a progress bar for large batches of images.
