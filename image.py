from PIL import Image
import matplotlib.pyplot as plt

# Open image
img = Image.open("puddle_jumper_octodex.jpg")

# Display image
plt.imshow(img)
plt.axis("off")
plt.show()