from PIL import Image, ImageDraw

# create home_page.jpeg
img = Image.new('RGB', (800, 400), (200, 230, 200))
d = ImageDraw.Draw(img)
d.text((30, 170), "Plant Disease Recognition", fill=(10, 70, 10))
img.save('home_page.jpeg', 'JPEG')

# create a sample test image
img2 = Image.new('RGB', (256, 256), (245, 255, 245))
d2 = ImageDraw.Draw(img2)
d2.rectangle([(10, 10), (246, 246)], outline=(0, 120, 0), width=4)
d2.text((40, 110), "Sample Leaf", fill=(0, 100, 0))
img2.save('test_sample.jpg', 'JPEG')

print('Placeholder images created: home_page.jpeg, test_sample.jpg')
