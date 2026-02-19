from PIL import Image

filenames = ['team-pic1.png', 'team-pic2.png']
images = []

for filename in filenames:
    img = Image.open(filename)
    images.append(img)

images[0].save(
    'team.gif',
    save_all=True,
    append_images=images[1:],
    duration=500,
    loop=0
)

print("GIF created successfully! 🎉")
