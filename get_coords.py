import matplotlib.pyplot as plt
import matplotlib.image as mpimg

img_path = 'template_bmkg.png' 

def onclick(event):
    if event.xdata is not None and event.ydata is not None:
        print(f"Koordinat: ({int(event.xdata)}, {int(event.ydata)})")

img = mpimg.imread(img_path)
fig, ax = plt.subplots()
ax.imshow(img)
cid = fig.canvas.mpl_connect('button_press_event', onclick)

print("Klik pada bagian tengah kotak merah/kuning di gambar...")
plt.show()