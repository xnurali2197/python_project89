class ImageProcessor:
    def __init__(self, image_path):
        self.image_path = image_path

    def load_image(self):
        from PIL import Image
        self.image = Image.open(self.image_path)
        return self.image

    def display_image(self):
        self.image.show()

    def resize_image(self, new_size):
        self.image = self.image.resize(new_size)
        return self.image

    def save_image(self, new_path):
        self.image.save(new_path)

    def crop_image(self, box):
        self.image = self.image.crop(box)
        return self.image

    def rotate_image(self, angle):
        self.image = self.image.rotate(angle)
        return self.image

    def flip_image(self, direction):
        if direction == 'horizontal':
            self.image = self.image.transpose(Image.FLIP_LEFT_RIGHT)
        elif direction == 'vertical':
            self.image = self.image.transpose(Image.FLIP_TOP_BOTTOM)
        return self.image

    def apply_filter(self, filter_name):
        from PIL import ImageFilter
        if filter_name == 'blur':
            self.image = self.image.filter(ImageFilter.GaussianBlur)
        elif filter_name == 'contour':
            self.image = self.image.filter(ImageFilter.CONTOUR)
        return self.image

    def convert_to_grayscale(self):
        self.image = self.image.convert('L')
        return self.image

    def convert_to_rgb(self):
        self.image = self.image.convert('RGB')
        return self.image

    def get_image_size(self):
        return self.image.size

    def get_image_mode(self):
        return self.image.mode

def main():
    image_processor = ImageProcessor('image.jpg')
    image = image_processor.load_image()
    image_processor.display_image()
    resized_image = image_processor.resize_image((800, 600))
    image_processor.save_image('resized_image.jpg')
    cropped_image = image_processor.crop_image((100, 100, 300, 300))
    image_processor.save_image('cropped_image.jpg')
    rotated_image = image_processor.rotate_image(45)
    image_processor.save_image('rotated_image.jpg')
    flipped_image = image_processor.flip_image('horizontal')
    image_processor.save_image('flipped_image.jpg')
    blurred_image = image_processor.apply_filter('blur')
    image_processor.save_image('blurred_image.jpg')
    grayscale_image = image_processor.convert_to_grayscale()
    image_processor.save_image('grayscale_image.jpg')
    rgb_image = image_processor.convert_to_rgb()
    image_processor.save_image('rgb_image.jpg')
    print(image_processor.get_image_size())
    print(image_processor.get_image_mode())

if __name__ == '__main__':
    main()