import Metashape
import sys

"""
Metashape Sparse Point Cloud Filter and Camera Optimization Script
Fernando Garcia-Gonzalez, Insituto Español de Oceanografía, September 2024.
"""


def_recunc = 25 # USGS Standards are 10
def_projacc = 10 # USGS Standards are 3
def_reperr = 0.3 # USGS Standards are 10 % of tie points or 0.3
def_imgcount = 1 # Not used

paramNo = len(sys.argv)

recunc = float(sys.argv[1] if paramNo == 5 else def_recunc)
projacc = float(sys.argv[2] if paramNo == 5 else def_projacc)
reperr = float(sys.argv[3] if paramNo == 5 else def_reperr)
imgcount = float(sys.argv[4] if paramNo == 5 else def_imgcount)

# Initialize total points removed counter
total_points_removed = 0

# Initialize list to store information for each filter step
filter_summary = []

# Define a function to optimize camera parameters
def optimize_cameras(chunk):
    chunk.optimizeCameras(
        fit_f=True,      # Optimize Focal length
        fit_cx=True,     # Optimize Principal point X
        fit_cy=True,     # Optimize Principal point Y
        fit_b1=True,     # Optimize Aspect ratio
        fit_b2=True,     # Optimize Skew
        fit_k1=True,     # Optimize Radial distortion k1
        fit_k2=True,     # Optimize Radial distortion k2
        fit_k3=True,     # Optimize Radial distortion k3
        fit_p1=True,     # Optimize Tangential distortion p1
        fit_p2=True,     # Optimize Tangential distortion p2
        adaptive_fitting=False  # Disable adaptive fitting
    )
    print("Camera optimization complete for chunk: " + chunk.label + "\n")

# Function to apply a filter and collect points removed information
def apply_filter_and_optimize(chunk, filter_type, threshold, filter_name):
    global total_points_removed  # Use the global variable to track total points removed
    tie_points = chunk.tie_points

    initial_point_count = len([p for p in tie_points.points if p.valid])  # Get the initial point count

    # Print the filtering process taking place
    print(f"Applying {filter_name} filter with threshold {threshold}...")

    f = Metashape.TiePoints.Filter()
    f.init(chunk, filter_type)
    f.removePoints(threshold)

    final_point_count = len([p for p in tie_points.points if p.valid])  # Get the point count after filtering

    points_removed = initial_point_count - final_point_count  # Calculate points removed
    total_points_removed += points_removed  # Accumulate the total points removed

    # Store filter name, points removed, threshold level, and remaining percentage
    filter_summary.append({
        "filter_name": filter_name,
        "points_removed": points_removed,
        "points_remaining": final_point_count,
        "threshold": threshold  # Store the threshold value
    })

    # Optimize cameras after filtering
    optimize_cameras(chunk)

# Apply filters and track initial and final point counts
for chunk in Metashape.app.document.chunks:
    # Store the original point count before any filters are applied
    original_point_count = len([p for p in chunk.tie_points.points if p.valid])

    # Apply Reconstruction Uncertainty filter and optimize cameras
    apply_filter_and_optimize(chunk, Metashape.TiePoints.Filter.ReconstructionUncertainty, recunc, "Reconstruction Uncertainty")

    # Apply Projection Accuracy filter and optimize cameras
    apply_filter_and_optimize(chunk, Metashape.TiePoints.Filter.ProjectionAccuracy, projacc, "Projection Accuracy")

    # Apply Reprojection Error filter and optimize cameras
    apply_filter_and_optimize(chunk, Metashape.TiePoints.Filter.ReprojectionError, reperr, "Reprojection Error")

    # Apply Image Count filter and optimize cameras
    apply_filter_and_optimize(chunk, Metashape.TiePoints.Filter.ImageCount, imgcount, "Image Count")


    # Final point count after all filters
    final_point_count = len([p for p in chunk.tie_points.points if p.valid])

    # Calculate percentage of points remaining
    points_remaining_percentage = (final_point_count / original_point_count) * 100

    # Display the initial number of tie points
    print(f"\nInitial number of tie points: {original_point_count}\n")

    # Summarize the points removed, threshold levels, and remaining percentage
    print(f"Summary of points removed by each filter step:")
    for step in filter_summary:
        points_removed = step["points_removed"]
        remaining = step["points_remaining"]
        remaining_percentage = (remaining / original_point_count) * 100
        threshold = step["threshold"]
        print(f"- {step['filter_name']}: Removed {points_removed} points, {remaining_percentage:.2f}% remaining, threshold: {threshold}")

    # Display total points removed and final percentage of points remaining
    print(f"\nTotal tie points removed: {total_points_removed}")
    print(f"Final percentage of points remaining: {points_remaining_percentage:.2f}%\n")

if paramNo == 5:
    print("Number of entered arguments: " + str(paramNo - 1) + ". Used values:")
else:
    print("Number of entered arguments: " + str(paramNo - 1) + ". Default values were used:")