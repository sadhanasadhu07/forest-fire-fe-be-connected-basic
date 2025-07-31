import rasterio
import numpy as np
from PIL import Image

def load_raster(path):
    with rasterio.open(path) as src:
        return {
            "width": src.width,
            "height": src.height,
            "crs": str(src.crs),
            "count": src.count,
            "dtype": str(src.dtypes[0])
        }

def extract_raster_data(path):
    with rasterio.open(path) as src:
        data = src.read(1)  # Read the first band
        flattened = data.flatten()
        return flattened

def extract_image_features(path):
    with Image.open(path) as img:
        img = img.convert("L")  # convert to grayscale
        resized = img.resize((64, 64))  # resize for uniformity
        array = np.array(resized).flatten()
        return array
