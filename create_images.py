from PIL import Image, ImageDraw
import os

# Create images directory path
img_dir = r'..\Documents\CGA\images'

# Create logo (200x60) - Red and Gold design
logo = Image.new('RGBA', (200, 60), (255, 255, 255, 0))
draw = ImageDraw.Draw(logo)

# Red rectangle
draw.rectangle([0, 0, 30, 60], fill=(227, 6, 19))
# Gold rectangle
draw.rectangle([15, 0, 30, 60], fill=(245, 166, 35))

logo.save(os.path.join(img_dir, 'logo.png'))
print("Created: logo.png")

# Create white version for footer
logo_white = Image.new('RGBA', (200, 60), (255, 255, 255, 0))
draw_white = ImageDraw.Draw(logo_white)
draw_white.rectangle([0, 0, 30, 60], fill=(255, 255, 255))
draw_white.rectangle([15, 0, 30, 60], fill=(200, 200, 200))
logo_white.save(os.path.join(img_dir, 'logo-white.png'))
print("Created: logo-white.png")

# Create placeholder images (600x400)
for i, name in enumerate(['about-image.jpg', 'about-history.jpg', 'service-financial.jpg', 
                          'service-visa.jpg', 'service-accounting.jpg', 'service-creation.jpg',
                          'service-legal.jpg', 'service-training.jpg']):
    img = Image.new('RGB', (600, 400), (227, 6, 19))
    draw = ImageDraw.Draw(img)
    draw.rectangle([0, 0, 600, 400], outline=(245, 166, 35), width=5)
    img.save(os.path.join(img_dir, name))
    print(f"Created: {name}")

# Create article images (400x250)
for i in range(1, 7):
    img = Image.new('RGB', (400, 250), (0, 31, 63))
    img.save(os.path.join(img_dir, f'article-{i}.jpg'))
    print(f"Created: article-{i}.jpg")

# Create team member images (400x400)
for i in range(1, 4):
    img = Image.new('RGB', (400, 400), (227, 6, 19))
    img.save(os.path.join(img_dir, f'team-{i}.jpg'))
    print(f"Created: team-{i}.jpg")

# Create hero background (1920x600)
hero_bg = Image.new('RGB', (1920, 600), (0, 31, 63))
hero_bg.save(os.path.join(img_dir, 'hero-bg.jpg'))
print("Created: hero-bg.jpg")

print("\nAll placeholder images created successfully!")
