from PIL import Image
from io import BytesIO
import requests
from helpers.strings_magnifier import *


def jpeg_to_webp(jpeg_url, is_local=False):
    if is_local:
        with open(jpeg_url, "rb") as image_file:
            with Image.open(image_file) as img:
                # Convert the image to WebP format and save it in memory
                output_img = BytesIO()
                img.save(output_img, "WebP", lossless=False)
                return output_img.getvalue()

    else:
        response = requests.get(jpeg_url)
        if response.status_code == 200:
            with Image.open(BytesIO(response.content)) as img:
                # Convert the image to WebP format and save it in memory
                output_img = BytesIO()
                img.save(output_img, "WebP", lossless=False)
                return output_img.getvalue()
        else:
            raise ValueError("Failed to download the JPEG image.")
        

def createAltTxtFromImageName(imageName):
    altTxt = getMainSlugFromURL(imageName)
    altTxt = remove_newline_beginCharacters(altTxt)
    altTxt.replace("-", " ")
    altTxt.replace("_", " ")
    altTxt.replace(".jpg", "")
    altTxt.replace(".webp", "")
    altTxt.replace(".png", "")
    try:
        while altTxt[-1].isdigit():
            altTxt = altTxt[:-1]
    except IndexError:
        altTxt = "LPDB image"
    altTxt.replace("_", " ")
    return altTxt
