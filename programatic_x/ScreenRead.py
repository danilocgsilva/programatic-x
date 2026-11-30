import mss
import pytesseract
from PIL import Image, ImageOps
from programatic_x.typed_dict.RegionSpanSize import RegionSpanSize
from programatic_x.ScreenHint import ScreenHint

class ScreenRead:
    def readByDirectValues(self, left=380, top=285, width=100, height=30, lang="eng") -> str:
        region_dict = RegionSpanSize({
            "left": left,
            "top": top,
            "width": width,
            "height": height
        })
        
        return self.readByRegionSpanSize(region_dict, lang)
    
    def readByRegionSpanSize(self, regionSpanSize: RegionSpanSize, lang="eng", scale=4):
        pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
        
        with mss.mss() as sct:           
            screen_hint = ScreenHint()
            screen_hint.showRectangularRegion(regionSpanSize)
            
            left, top, width, height = \
                regionSpanSize["left"], regionSpanSize["top"], regionSpanSize["width"], regionSpanSize["height"]
            
            shot = sct.grab({
                "left": left,
                "top": top,
                "width": width,
                "height": height
            })
            img = Image.frombytes("RGB", shot.size, shot.bgra, "raw", "BGRX")

        img = self._preprocess(img, scale)

        string_read = pytesseract.image_to_string(img, lang=lang)
        return string_read


    def _preprocess(self, img: Image.Image, scale: int) -> Image.Image:
        img = img.convert("L")                                  # grayscale
        img = img.resize((img.width * scale, img.height * scale), Image.LANCZOS)  # upscale
        img = ImageOps.autocontrast(img)

        # Tesseract prefers dark text on light background; invert if the image is mostly dark
        if sum(img.getdata()) / (img.width * img.height) < 128:
            img = ImageOps.invert(img)

        img = img.point(lambda p: 255 if p > 140 else 0)        # binarize
        img = ImageOps.expand(img, border=20, fill=255)         # white padding helps Tesseract
        return img
