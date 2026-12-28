"""Web assets for the dashboard: orthomosaics and habitat maps warped to Web Mercator, and site vectors in WGS84.

Run from anywhere: python docs/build_assets.py  (all sites), python docs/build_assets.py patches  (patch layers only).
Needs the orthomosaics and maps on disk (not in git), and rasterio, scipy and Pillow.
"""
import json
import os
import sys

import colorsys

import numpy as np
import rasterio
from rasterio.warp import reproject, calculate_default_transform
from scipy import ndimage
from PIL import Image
from rasterio.enums import Resampling
from rasterio.features import geometry_mask
from rasterio.vrt import WarpedVRT
from rasterio.warp import transform_bounds, transform_geom

docs = os.path.dirname(os.path.abspath(__file__))
repo = os.path.dirname(docs)
out_dir = os.path.join(docs, 'assets')
mosaic_res = 0.013          # m per pixel on the ground (about 4 x the native 3.25 mm)
mercator_scale = 1.27       # Web Mercator metres per ground metre at about 38.3 N

sites = {'20231031_VIRGEN_AUV': 'VI_SHARP_C', '20230329_FRAILE_AUV': 'FR_SHARP_I',
         '20231017_TABARCA_AUV': 'TA_SHADED_C', '20231018_ALICANTE_AUV': 'AL_SHADED_I'}

# colours of the habitat map (RGBA)
seagrass_rgba = (0, 122, 77, 200)
other_rgba = (240, 200, 60, 110)


def read_vector(site, suffix):
    """GeoJSON of one site layer, reprojected to WGS84."""
    with open(os.path.join(repo, '1_input_data', f'{site}_{suffix}.geojson'), encoding='utf-8') as file:
        layer = json.load(file)
    features = [{'type': 'Feature', 'properties': {k: v for k, v in f['properties'].items() if k in ('marker', 'transect', 'Id', 'id', 'name')},
                 'geometry': transform_geom('EPSG:25830', 'EPSG:4326', f['geometry'], precision=7)} for f in layer['features']]
    collection = {'type': 'FeatureCollection', 'features': features}
    return collection


def warp_to_image(path, res_ground, resampling):
    """Read a raster warped to Web Mercator at a ground resolution; return array, mask transform data and WGS84 bounds."""
    with rasterio.open(path) as src, WarpedVRT(src, crs='EPSG:3857', resampling=resampling) as vrt:
        scale = vrt.res[0] / (res_ground * mercator_scale)
        width, height = int(vrt.width * scale), int(vrt.height * scale)
        array = vrt.read(out_shape=(vrt.count, height, width), resampling=resampling)
        transform = vrt.transform * vrt.transform.scale(vrt.width / width, vrt.height / height)
        bounds = transform_bounds('EPSG:3857', 'EPSG:4326', *vrt.bounds)
    result = (array, transform, (height, width), bounds)
    return result


def build_site(site):
    """Write the orthomosaic, the habitat map and the vectors of one site."""
    site_id = sites[site]
    mask_4326 = read_vector(site, '1_mask')
    mask_3857 = [transform_geom('EPSG:4326', 'EPSG:3857', f['geometry']) for f in mask_4326['features']]

    rgb, transform, shape, bounds = warp_to_image(os.path.join(repo, '1_input_data', f'{site}_2_mosaic.tif'), mosaic_res, Resampling.average)
    outside = geometry_mask(mask_3857, out_shape=shape, transform=transform)
    alpha = np.where(outside, 0, 255).astype('uint8')
    Image.fromarray(np.dstack([rgb[0], rgb[1], rgb[2], alpha])).save(os.path.join(out_dir, f'{site_id}_mosaic.webp'), quality=80, method=4)

    habitat, h_transform, h_shape, h_bounds = warp_to_image(os.path.join(repo, '5_results_maps', f'{site}_full_bin_sieved.tif'), 0.01625, Resampling.nearest)
    rgba = np.zeros(h_shape + (4,), dtype='uint8')
    rgba[habitat[0] == 1] = seagrass_rgba
    rgba[habitat[0] == 0] = other_rgba
    Image.fromarray(rgba).save(os.path.join(out_dir, f'{site_id}_map.png'), optimize=True)

    info = {'site': site, 'site_id': site_id, 'mosaic_bounds': [[bounds[1], bounds[0]], [bounds[3], bounds[2]]],
            'map_bounds': [[h_bounds[1], h_bounds[0]], [h_bounds[3], h_bounds[2]]],
            'mask': mask_4326, 'limit500': read_vector(site, '5_landscape500'), 'regions50': read_vector(site, '6_landscape50'),
            'transects': read_vector(site, '8_landscape_divers'), 'markers': read_vector(site, '9_landscape_markers')}
    with open(os.path.join(out_dir, f'{site_id}.json'), 'w', encoding='utf-8') as file:
        json.dump(info, file, separators=(',', ':'))
    print(site_id, 'done', flush=True)
    return info


def build_patches(site):
    """Patches of the 500 m2 limit region (8-neighbour connectivity), each in a random colour, the largest in purple."""
    site_id = sites[site]
    path = os.path.join(repo, '5_results_maps', f'{site}_full_bin_sieved_landscape500.tif')
    with rasterio.open(path) as src:
        habitat = src.read(1)
        labels, n_patches = ndimage.label(habitat == 1, structure=np.ones((3, 3)))
        sizes = np.bincount(labels.ravel())
        sizes[0] = 0
        largest = int(np.argmax(sizes))
        rng = np.random.default_rng(42)
        colours = np.zeros((n_patches + 1, 4), dtype='uint8')
        for label in range(1, n_patches + 1):
            r, g, b = colorsys.hsv_to_rgb(rng.uniform(0, 1), rng.uniform(0.55, 0.9), rng.uniform(0.75, 1.0))
            colours[label] = (int(255 * r), int(255 * g), int(255 * b), 235)
        colours[largest] = (106, 76, 226, 235)
        rgba = colours[labels]
        rgba[(habitat == 0)] = (255, 255, 255, 70)          # non-P. oceanica inside the region, faint white
        dst_transform, width, height = calculate_default_transform(src.crs, 'EPSG:3857', src.width, src.height, *src.bounds)
        warped = np.zeros((4, height, width), dtype='uint8')
        for band in range(4):
            reproject(rgba[:, :, band], warped[band], src_transform=src.transform, src_crs=src.crs,
                      dst_transform=dst_transform, dst_crs='EPSG:3857', resampling=Resampling.nearest)
        left, top = dst_transform * (0, 0)
        right, bottom = dst_transform * (width, height)
        bounds = transform_bounds('EPSG:3857', 'EPSG:4326', left, bottom, right, top)
    Image.fromarray(np.moveaxis(warped, 0, -1)).save(os.path.join(out_dir, f'{site_id}_patches.png'), optimize=True)
    info_path = os.path.join(out_dir, f'{site_id}.json')
    with open(info_path, encoding='utf-8') as file:
        info = json.load(file)
    info['patch_bounds'] = [[bounds[1], bounds[0]], [bounds[3], bounds[2]]]
    info['n_patches'] = n_patches
    with open(info_path, 'w', encoding='utf-8') as file:
        json.dump(info, file, separators=(',', ':'))
    print(site_id, n_patches, 'patches', flush=True)
    return n_patches


if __name__ == '__main__':
    if sys.argv[1:] == ['patches']:
        for site in sites:
            build_patches(site)
    else:
        for site in (sys.argv[1:] or sites):
            build_site(site)
            build_patches(site)
