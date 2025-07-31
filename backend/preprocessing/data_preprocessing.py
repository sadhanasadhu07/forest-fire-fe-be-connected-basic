import os
import numpy as np
from sklearn.preprocessing import MinMaxScaler
from utils.raster_utils import extract_raster_data, extract_image_features

def preprocess_data(region_name):
    raster_path = f"data/{region_name}.tif"
    image_path = f"data/{region_name}.jpg"

    features = []

    # Try loading raster data
    if os.path.exists(raster_path):
        raster_data = extract_raster_data(raster_path)
        features.append(raster_data)
    
    # Try loading image data
    if os.path.exists(image_path):
        image_data = extract_image_features(image_path)
        features.append(image_data)

    # Combine and scale features
    combined = np.concatenate(features, axis=None).reshape(1, -1)
    scaler = MinMaxScaler()
    scaled = scaler.fit_transform(combined)

    return {
        "input_sources": {
            "raster_used": os.path.exists(raster_path),
            "image_used": os.path.exists(image_path)
        },
        "original_shape": combined.shape,
        "scaled_sample": scaled.tolist()
    }
