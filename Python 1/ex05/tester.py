import matplotlib.pyplot as plt
from load_image import ft_load
from pimp_image import ft_invert, ft_red, ft_green, ft_blue, ft_grey

array = ft_load("../landscape.jpg")

images = {
    "Figure VIII.1: Original": array,
    "Figure VIII.2: Invert": ft_invert(array),
    "Figure VIII.3: Red": ft_red(array),
    "Figure VIII.4: Green": ft_green(array),
    "Figure VIII.5: Blue": ft_blue(array),
    "Figure VIII.6: Grey": ft_grey(array)
}

fig, axes = plt.subplots(2, 3, figsize=(10, 5))

for ax, (title, img) in zip(axes.flat, images.items()):
    ax.imshow(img)
    ax.set_title(title)
    ax.axis("off")

plt.tight_layout()
plt.show()

print(ft_invert.__doc__)
