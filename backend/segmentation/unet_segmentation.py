import os
import numpy as np
from utils.raster_utils import extract_raster_data, extract_image_features

def segment_fire(region):
    raster_path = f"data/{region}.tif"
    image_path = f"data/{region}.jpg"

    # Extract input data
    if os.path.exists(raster_path):
        data = extract_raster_data(raster_path)
    elif os.path.exists(image_path):
        data = extract_image_features(image_path)
    else:
        return {"error": "No image or raster data found for segmentation."}

    # Placeholder segmentation logic
    fire_pixels = np.where(data > 180)[0]  # thresholding dummy logic
    lat_lon_regions = [f"lat:{12 + i*0.01:.2f}, lon:{78 + i*0.01:.2f}" for i in range(min(5, len(fire_pixels)))]

    return {
        "segmented_regions": lat_lon_regions,
        "total_pixels_analyzed": len(data),
        "fire_pixel_count": len(fire_pixels)
    }
