import os
from PIL import Image

def scan_image_sequence(folder_path):
        files = sorted([f for f in os.listdir(folder_path) if f.lower().endswith(('.exr','.dpx','.png','.jpg'))])
        if not files:
            print("No image sequence found.")
            return

        print(f"Found {len(files)} frames.")
        first_frame = os.path.join(folder_path, file[0])
        try:
            with Image.open(first_frame) as img:
                print(f"Resolution: {img.width}x{img.height}")
        except Exception as e:
            print("Could not read resolution:", e)


        total_size = sum(os.path.getsize(os.path.join(folder_path, f)) for f in files)
        print(f"Total size: {total_size / (1024 * 1024):.2f} MB")
        

if __name__ == "__main__":
    folder = input("Enter path to image sequence: ")
    scan_image_sequence(folder)	
