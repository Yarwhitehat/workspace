from PIL import Image, ImageOps
from io import BytesIO
from uuid import uuid4
from django.core.files.base import ContentFile

ALLOWED_FORMATS = {'JPEG', 'PNG', 'GIF', 'WEBP', 'JPG'}
def detect_image_format(file):
    try:
        file.seek(0)
        with Image.open(file) as image:
            image_format = image.format()
            image.verify()
        file.seek(0)
        if image_format in ALLOWED_FORMATS:
            return image_format
        return None
    except: 
        file.seek(0)
        return None

def create_thumbnail(file):
    with file.file.open('rb') as original:
        with Image.open(original) as image:
            if image.format not in ALLOWED_FORMATS:
                return False
            
            image.seek(0)
            image = ImageOps.exif_transpose(image)
            image.thumbnail((400, 400), Image.Resampling.LANCZOS)
            has_alpha = 'A' in image.getbands() or 'tramsparency' in image.info
            image = image.convert('RGBA' if has_alpha else 'RGB')
            buffer = BytesIO()
            image.save(buffer, format = 'WebP', quality = 82)
    
    filename = f'{uuid4().hex}.webp'
    file.thumbnail.save(filename, ContentFile(buffer.getvalue()), save=False)
    file.save(update_fields = ['thumbnail'])
    return True











            


    

