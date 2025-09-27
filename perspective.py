import cv2
import numpy as np
import matplotlib.pyplot as plt

# Görseli oku
img = cv2.imread('C:/Users/ozgea/Downloads/images (1).jpeg')
img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

# Kaynak noktalar (orijinal görselde seçilen 4 köşe)
pts1 = np.float32([[40, 40], [150, 40], [40, 120], [150, 120]])

# Hedef boyutlar (çıktının genişliği ve yüksekliği)
width, height = 400, 300

# Hedef noktalar (dikdörtgen)
pts2 = np.float32([[0, 0], [width, 0], [0, height], [width, height]])

# Dönüşüm matrisini hesapla
M = cv2.getPerspectiveTransform(pts1, pts2)

# Perspektif dönüşümünü uygula
dst = cv2.warpPerspective(img, M, (width, height))
dst_rgb = cv2.cvtColor(dst, cv2.COLOR_BGR2RGB)

# Görselleri karşılaştırmalı göster
plt.subplot(121), plt.imshow(img_rgb), plt.title('Input')
plt.subplot(122), plt.imshow(dst_rgb), plt.title('Warped (Perspective)')
plt.show()
