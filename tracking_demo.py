import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation

# create fake silhouette moving
frames = []
size = 100

for t in range(60):
    img = np.zeros((size, size))

    # moving object
    x = 30 + t
    y = 50

    img[y-5:y+5, x-5:x+5] = 1
    frames.append(img)

# tracking centroid
centroids = []

for frame in frames:
    ys, xs = np.where(frame == 1)
    cx = xs.mean()
    cy = ys.mean()
    centroids.append((cx, cy))

fig, ax = plt.subplots()

def update(i):
    ax.clear()
    ax.imshow(frames[i], cmap="gray")

    cx, cy = centroids[i]
    ax.scatter(cx, cy, color="red", s=50)

    if i > 0:
        xs = [c[0] for c in centroids[:i]]
        ys = [c[1] for c in centroids[:i]]
        ax.plot(xs, ys, "r")

ani = animation.FuncAnimation(fig, update, frames=len(frames), interval=100)

plt.show()