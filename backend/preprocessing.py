import cv2
import numpy as np
import os

def preprocess_image(image_path):
    img = cv2.imread(image_path)

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # 🔍 Analyze image
    contrast = np.std(gray)
    sharpness = cv2.Laplacian(gray, cv2.CV_64F).var()

    print(f"Contrast: {contrast}, Sharpness: {sharpness}")

    # 🧠 DECISION
    if contrast > 50 and sharpness > 50:
        print("✅ GOOD IMAGE → NO preprocessing")

        # 🔥 IMPORTANT: return original image
        return image_path

    else:
        print("⚠️ BAD IMAGE → APPLY preprocessing")

        # Light enhancement only
        gray = cv2.equalizeHist(gray)

        processed = cv2.adaptiveThreshold(
            gray,
            255,
            cv2.ADAPTIVE_THRESH_MEAN_C,
            cv2.THRESH_BINARY,
            15,
            5
        )

        base, ext = os.path.splitext(image_path)
        processed_path = base + "_processed" + ext

        cv2.imwrite(processed_path, processed)

        return processed_path