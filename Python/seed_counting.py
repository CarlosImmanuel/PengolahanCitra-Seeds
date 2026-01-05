import cv2
import numpy as np
import os # 1. Wajib import ini buat ngurusin path file

def count_seeds(filename):
    # 2. Cari tahu lokasi script ini ada dimana (folder Python)
    current_folder = os.path.dirname(os.path.abspath(__file__))
    
    # 3. Mundur satu folder ke belakang (..), lalu masuk ke folder 'Images', lalu ambil filenya
    # Jadinya: .../Project/Images/kopi.jpg
    image_path = os.path.join(current_folder, '..', 'Images', filename)
    
    # Print path-nya biar abang yakin dia nyari kemana
    print(f"Mencari gambar di: {image_path}")

    img = cv2.imread(image_path)
    if img is None:
        print("Error: Gambar tidak ditemukan! Cek nama file atau folder.")
        return

    # --- (Kode pemrosesan gambar tetap sama kayak sebelumnya) ---
    output_img = img.copy()
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    blurred = cv2.GaussianBlur(gray, (15, 15), 0)
    _, thresh = cv2.threshold(blurred, 127, 255, cv2.THRESH_BINARY_INV)
    
    kernel = np.ones((5,5), np.uint8)
    thresh = cv2.erode(thresh, kernel, iterations=5) # Ingat settingan erosi tadi
    
    contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    
    min_area = 2000
    final_contours = [cnt for cnt in contours if cv2.contourArea(cnt) > min_area]
    count = len(final_contours)
    
    cv2.drawContours(output_img, final_contours, -1, (0, 255, 0), 2)
    cv2.putText(output_img, f"Jumlah: {count}", (30, 50), 
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
    
    print(f"Total Objects Detected: {count}")
    
    cv2.imshow("Result", output_img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

# 4. Panggilnya cukup nama filenya aja
count_seeds('seed.jpeg')