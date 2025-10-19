import struct
import zlib
import os

def create_simple_png(filename, width, height, r, g, b):
    """Create a simple solid-color PNG file"""
    img_dir = r'..\Documents\CGA\images'
    filepath = os.path.join(img_dir, filename)
    
    # PNG file signature
    png_signature = b'\x89PNG\r\n\x1a\n'
    
    # IHDR chunk
    ihdr_data = struct.pack('>IIBBBBB', width, height, 8, 2, 0, 0, 0)
    ihdr_crc = zlib.crc32(b'IHDR' + ihdr_data) & 0xffffffff
    ihdr_chunk = struct.pack('>I', 13) + b'IHDR' + ihdr_data + struct.pack('>I', ihdr_crc)
    
    # IDAT chunk (image data) - simple solid color
    raw_data = b''
    for y in range(height):
        raw_data += b'\x00'  # filter type
        for x in range(width):
            raw_data += struct.pack('BBB', r, g, b)
    
    compressed_data = zlib.compress(raw_data)
    idat_crc = zlib.crc32(b'IDAT' + compressed_data) & 0xffffffff
    idat_chunk = struct.pack('>I', len(compressed_data)) + b'IDAT' + compressed_data + struct.pack('>I', idat_crc)
    
    # IEND chunk
    iend_crc = zlib.crc32(b'IEND') & 0xffffffff
    iend_chunk = struct.pack('>I', 0) + b'IEND' + struct.pack('>I', iend_crc)
    
    # Combine all chunks
    png_data = png_signature + ihdr_chunk + idat_chunk + iend_chunk
    
    # Write to file
    with open(filepath, 'wb') as f:
        f.write(png_data)
    print(f"Created: {filename}")

# Create logo (200x60) - Red
create_simple_png('logo.png', 200, 60, 227, 6, 19)

# Create white logo (200x60)
create_simple_png('logo-white.png', 200, 60, 255, 255, 255)

# Create about images (600x400) - Red
create_simple_png('about-image.jpg', 600, 400, 227, 6, 19)
create_simple_png('about-history.jpg', 600, 400, 227, 6, 19)

# Create service images (600x400) - Red
create_simple_png('service-financial.jpg', 600, 400, 227, 6, 19)
create_simple_png('service-visa.jpg', 600, 400, 227, 6, 19)
create_simple_png('service-accounting.jpg', 600, 400, 227, 6, 19)
create_simple_png('service-creation.jpg', 600, 400, 227, 6, 19)
create_simple_png('service-legal.jpg', 600, 400, 227, 6, 19)
create_simple_png('service-training.jpg', 600, 400, 227, 6, 19)

# Create article images (400x250) - Navy
create_simple_png('article-1.jpg', 400, 250, 0, 31, 63)
create_simple_png('article-2.jpg', 400, 250, 0, 31, 63)
create_simple_png('article-3.jpg', 400, 250, 0, 31, 63)
create_simple_png('article-4.jpg', 400, 250, 0, 31, 63)
create_simple_png('article-5.jpg', 400, 250, 0, 31, 63)
create_simple_png('article-6.jpg', 400, 250, 0, 31, 63)

# Create team images (400x400) - Red
create_simple_png('team-1.jpg', 400, 400, 227, 6, 19)
create_simple_png('team-2.jpg', 400, 400, 227, 6, 19)
create_simple_png('team-3.jpg', 400, 400, 227, 6, 19)

# Create hero background (1920x600) - Navy
create_simple_png('hero-bg.jpg', 1920, 600, 0, 31, 63)

print("\nAll placeholder images created successfully!")
