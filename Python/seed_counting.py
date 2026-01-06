import cv2
import numpy as np
import os  # 1. Wajib import OS buat ngatur jalur folder

def count_seeds(filename):
    # 2. Ambil lokasi script ini berada (di dalam folder 'Python')
    current_folder = os.path.dirname(os.path.abspath(__file__))
    
    # 3. Mundur satu langkah (..), masuk ke folder 'Images', lalu cari filenya
    # Jadinya otomatis: .../Seed Counting/Images/seed.jpeg
    image_path_full = os.path.join(current_folder, '..', 'Images', filename)
    
    # Print path-nya biar ketahuan dia nyari kemana (buat debugging)
    print(f"Mencari gambar di: {image_path_full}")

    # 4. Baca gambar dari path lengkap tadi
    img = cv2.imread(image_path_full)
    
    if img is None:
        print("Error: Gambar tidak ditemukan! Cek nama file atau folder.")
        return

    output_img = img.copy()
    
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    blurred = cv2.GaussianBlur(gray, (7, 7), 0)
    
    _, thresh = cv2.threshold(blurred, 127, 255, cv2.THRESH_BINARY_INV)
    
    contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    
    min_area = 50
    final_contours = [cnt for cnt in contours if cv2.contourArea(cnt) > min_area]
    
    count = len(final_contours)
    
    cv2.drawContours(output_img, final_contours, -1, (0, 255, 0), 2)
    cv2.putText(output_img, f"Jumlah: {count}", (30, 50), 
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
    
    print(f"Total Objects Detected: {count}")
    
    cv2.imshow("Threshold", thresh)
    cv2.imshow("Result", output_img)
    
    cv2.waitKey(0)
    cv2.destroyAllWindows()

# Panggil fungsinya cukup nama filenya aja
count_seeds('congklak2.jpeg')