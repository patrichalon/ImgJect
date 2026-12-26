from PIL import Image


def hide_bytes_in_image(image_path, text_path, output_path):
    #opening image and getting its pixels
    img = Image.open(image_path).convert("RGBA")
    pixels = list(img.getdata())

    # reading the texts bytes.
    with open(text_path, "rb") as f:
        text_bytes = f.read()

    # checking if there are enough pixels to fit the text
    if len(text_bytes) * 2 + 8 > len(pixels) :
        raise ValueError(
            "text file is to big to fit inside picture alpha"
        )

    bit_index = 0
    new_pixels = []
    for index , pixel in enumerate(pixels):
        #we only swap the channel LSB meaning 111X in each channel
        channels = list(pixel)   # [r, g, b, a]
        for c in range(4):
            if bit_index < len(text_bytes) * 8:
                byte = text_bytes[bit_index // 8]
                bit = (byte >> (7 - (bit_index % 8))) & 1
                channels[c] = (channels[c] & 0xFE) | bit
                bit_index += 1
        new_pixels.append(tuple(channels))

    #to insert the size we temper with new_pixels 8 last bytes lsb's
    bit_index = 0
    length = len(text_bytes)
    length_in_bytes = length.to_bytes(4, "big")
    for index in range(len(new_pixels) - 8  , len(new_pixels)):
        pixel = list(new_pixels[index])
        # pixel = (r,g,b,a)
        for chan in range(4):
            byte = length_in_bytes[bit_index // 8]
            bit = (byte >> (7 - (bit_index % 8))) & 1
            pixel[chan] = (pixel[chan] & 0xFE) | bit
            bit_index += 1
        new_pixels[index] = tuple(pixel)


    # keep the new image 
    new_img = Image.new("RGBA", img.size)
    new_img.putdata(new_pixels)
    new_img.save(output_path, "PNG")
    print(f"the picture is saved in {output_path}")

def show_bytes_in_image(image_path, output_path):
    img = Image.open(image_path).convert("RGBA")
    pixels = list(img.getdata())

    # read the length from the last 8 pixels (32 LSBs)
    length = 0
    for index in range(len(pixels) - 8, len(pixels)):
        for chan in range(4):
            bit = pixels[index][chan] & 1
            length = (length << 1) | bit

    # read length bytes from the start of the image
    data = bytearray()
    value = 0
    bit_count = 0
    for index in range(length * 2):
        for chan in range(4):
            bit = pixels[index][chan] & 1
            value = (value << 1) | bit
            bit_count += 1
            if bit_count == 8:
                data.append(value)
                value = 0
                bit_count = 0

    with open(output_path, "wb") as f:
        f.write(bytes(data))
    print(f"extracted {length} bytes to {output_path}")





