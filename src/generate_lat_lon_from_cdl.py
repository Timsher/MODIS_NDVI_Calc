# Generates LAT-LON coordinates of contiguous crop fields of a specified crop and size
# Author: Jon Starr (jstarr@ucar.edu)
# Creation Date: 2025-10-29
# Last Update:

import netCDF4
import numpy as np


def load_modis_sin_coordinates(modis_sin_file):
    pass


def load_cdl_data(cdl_file):
    pass


def find_contiguous_crop_fields(cdl_raster, lat_coords, lon_coords, grid_cell_size):
    pass


def write_output_file(output_file, lat_arr, lon_arr, crop_arr, year):
    pass


def main():

    # Inputs
    modis_sin_file = ""  # Modis file containing sinusoidal grid info
    cdl_file = ""  # CDL file for specified year
    year = 2022  # Year of interest
    grid_cell_size = 9  # Pixels, multiply by 30 m to get size of single side
    output_file = ""

    # Load MODIS Gridded coordinates
    lat_coords, lon_coords = load_modis_sin_coordinates(modis_sin_file)
    # Load CDL data
    cdl_raster = load_cdl_data(cdl_file)
    # Check each grid cell for specified crop type
    lat_arr, lon_arr, crop_arr = find_contiguous_crop_fields(cdl_raster, lat_coords, lon_coords, grid_cell_size)
    # Write results to output file
    write_output_file(output_file, lat_arr, lon_arr, crop_arr, year)
    
    pass


if __name__ == "__main__":
    main()