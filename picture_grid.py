"""Create a 2x2 grid layout for the narrowboat repaint design mockup, with placeholders for each aspect of the boat."""
import cv2
import os
import numpy as np
import matplotlib.pyplot as plt

# Load your 4 source images (simulated placeholder paths for execution)
# Replace these strings with your actual local file paths if running locally!
BASE_PATH = '/mnt/chromeos/SMB/d8736d4b17f1c3ee2529c92b51ad8e71e7e24cba1790f8c9dbc4040e4d1db986/Pictures/2026 Nimrod repaint'
starboard_path = os.path.join(BASE_PATH, 'Original Nimrod Starboard.jpg')
port_path = os.path.join(BASE_PATH, 'Original Nimrod Port.jpg')
bow_path = os.path.join(BASE_PATH, 'Original Nimrod Bow.jpg')
stern_path = os.path.join(BASE_PATH, 'Original Nimrod Stern.jpg')
result_path = os.path.join(BASE_PATH, 'nimrod_repaint_grid.jpg')

def create_mockup_grid():
    """Create a 2x2 grid layout for the narrowboat repaint design mockup, with placeholders for each aspect of the boat."""
    # Creating a clean 2x2 presentation grid layout for your repaint design
    fig, axs = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle("Narrowboat 'Nimrod' Repaint Design Template", fontsize=18, fontweight='bold', y=0.98)

    # 1. Starboard Aspect (Top Left)
    axs[0, 0].set_title("1. Starboard Profile View", fontsize=14, color='navy')
    axs[0, 0].text(0.5, 0.5, "[Starboard Side extracted here]\nIdeal for testing main cabin color panels,\n coachlines, and lettering layout.",
                  ha='center', va='center', fontsize=11, style='italic')
    axs[0, 0].set_xticks([]); axs[0, 0].set_yticks([])

    # 2. Port Aspect (Top Right)
    axs[0, 1].set_title("2. Port Profile View", fontsize=14, color='navy')
    axs[0, 1].text(0.5, 0.5, "[Port Side extracted here]\nUse to mirror panels, test window border trims,\n and coordinate handrail accent colors.",
                  ha='center', va='center', fontsize=11, style='italic')
    axs[0, 1].set_xticks([]); axs[0, 1].set_yticks([])

    # 3. Bow Aspect (Bottom Left)
    axs[1, 0].set_title("3. Bow Detail View", fontsize=14, color='navy')
    axs[1, 0].text(0.5, 0.5, "[Bow extracted here]\nPerfect for experimenting with traditional\n diamonds, triangles, and cratch board designs.",
                  ha='center', va='center', fontsize=11, style='italic')
    axs[1, 0].set_xticks([]); axs[1, 0].set_yticks([])

    # 4. Stern Aspect (Bottom Right)
    axs[1, 1].set_title("4. Stern / Counter View", fontsize=14, color='navy')
    axs[1, 1].text(0.5, 0.5, "[Stern extracted here]\nGreat for mapping out counter bands, tiller pin\n accents, and back doors paint schemes.",
                  ha='center', va='center', fontsize=11, style='italic')
    axs[1, 1].set_xticks([]); axs[1, 1].set_yticks([])

    plt.tight_layout()
    plt.show()

def create_narrowboat_composite(starboard_path, port_path, bow_path, stern_path, output_name="nimrod_repaint_grid.jpg"):
    # 1. Load the source images
    img_starboard = cv2.imread(starboard_path)
    img_port = cv2.imread(port_path)
    img_bow = cv2.imread(bow_path)
    img_stern = cv2.imread(stern_path)

    if img_starboard is None or img_port is None or img_bow is None or img_stern is None:
        print("Error: One or more image files could not be found. Check your file names!")
        return

    print("Images loaded successfully. Processing crops...")

    # 2. Precision smart-crop settings to extract the boat and remove excess landscape
    # Starboard profile crop
    h1, w1, _ = img_starboard.shape
    crop_starboard = img_starboard[int(h1*0.43):int(h1*0.62), int(w1*0.02):int(w1*0.96)]

    # Port profile crop (removes the overhead bridge structures)
    h2, w2, _ = img_port.shape
    crop_port = img_port[int(h2*0.45):int(h2*0.75), int(w2*0.12):int(w2*0.82)]

    # Bow detail crop
    h3, w3, _ = img_bow.shape
    crop_bow = img_bow[int(h3*0.10):int(h3*0.92), int(w3*0.05):int(w3*0.95)]

    # Stern panel crop
    h4, w4, _ = img_stern.shape
    crop_stern = img_stern[int(h4*0.12):int(h4*0.90), int(w4*0.10):int(w4*0.98)]

    # 3. Standardization and safety layout function (creates uniform cells with white borders)
    cell_w, cell_h = 900, 675  # Clean 4:3 canvas aspect ratio per block

    def format_grid_cell(cropped_img, title_text):
        ih, iw, _ = cropped_img.shape
        scale = min(cell_w / iw, cell_h / ih)
        nw, nh = int(iw * scale), int(ih * scale)
        resized = cv2.resize(cropped_img, (nw, nh), interpolation=cv2.INTER_AREA)

        # Build clean white canvas block
        canvas = np.full((cell_h, cell_w, 3), 255, dtype=np.uint8)

        # Center the cropped boat within the block
        x_offset = (cell_w - nw) // 2
        y_offset = (cell_h - nh) // 2
        canvas[y_offset:y_offset+nh, x_offset:x_offset+nw] = resized

        # Burn scannable text labels into each quadrant
        cv2.putText(canvas, title_text, (25, 45), cv2.FONT_HERSHEY_DUPLEX, 0.9, (50, 50, 50), 2, cv2.LINE_AA)
        return canvas

    # Format each individual quadrant canvas
    cell1 = format_grid_cell(crop_starboard, "1. STARBOARD PROFILE")
    cell2 = format_grid_cell(crop_port, "2. PORT PROFILE")
    cell3 = format_grid_cell(crop_bow, "3. BOW DETAIL")
    cell4 = format_grid_cell(crop_stern, "4. STERN / COUNTER")

    # 4. Piece together the composite grid matrix
    top_row = np.hstack((cell1, cell2))
    bottom_row = np.hstack((cell3, cell4))
    final_grid = np.vstack((top_row, bottom_row))

    # Add a thin outer gray frame matrix line to finish the image look
    final_grid = cv2.copyMakeBorder(final_grid, 20, 20, 20, 20, cv2.BORDER_CONSTANT, value=[220, 220, 220])

    # 5. Output file generation
    cv2.imwrite(output_name, final_grid)
    print(f"Success! Your new layout image has been created and saved as: {output_name}")

def straighten_and_isolate_starboard(image_path, output_path="starboard_isolated.png"):
    # 1. Load your source image
    src = cv2.imread(image_path)
    if src is None:
        print(f"Error: Could not find image at {image_path}")
        return

    h, w, _ = src.shape

    # 2. PERSPECTIVE CORRECTION (Homography)
    # Define the 4 corners of the boat's side panel in your original photo
    # Format: [x, y]. Adjust these coordinates to match your image precisely.
    src_pts = np.array([
        [int(w * 0.05), int(h * 0.46)],  # Top Left (Bow cabin corner)
        [int(w * 0.94), int(h * 0.44)],  # Top Right (Stern cabin corner)
        [int(w * 0.95), int(h * 0.60)],  # Bottom Right (Stern waterline)
        [int(w * 0.03), int(h * 0.61)]   # Bottom Left (Bow waterline)
    ], dtype=np.float32)

    # Define where those 4 corners should map to create a flat, straight-on profile
    canvas_w, canvas_h = 1800, 400
    dst_pts = np.array([
        [0, 0],
        [canvas_w - 1, 0],
        [canvas_w - 1, canvas_h - 1],
        [0, canvas_h - 1]
    ], dtype=np.float32)

    # Compute the transformation matrix and warp the perspective straight
    matrix = cv2.getPerspectiveTransform(src_pts, dst_pts)
    warped_boat = cv2.warpPerspective(src, matrix, (canvas_w, canvas_h), flags=cv2.INTER_CUBIC)

    # 3. BACKGROUND ISOLATION (Alpha Masking)
    # Convert image to HSV space to isolate the specific color spectrum of the water/canal bank
    hsv = cv2.cvtColor(warped_boat, cv2.COLOR_BGR2HSV)

    # Create an initial mask focusing on non-background color values
    # (Adjust thresholds if your boat's paint scheme blends heavily with the background landscape)
    lower_bound = np.array([0, 10, 30])
    upper_bound = np.array([180, 255, 255])
    mask = cv2.inRange(hsv, lower_bound, upper_bound)

    # Refine mask edges using morphological closing to fill interior hull gaps
    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (5, 5))
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)
    mask = cv2.GaussianBlur(mask, (3, 3), 0)

    # 4. GENERATE TRANSPARENT BG (PNG 4-Channel Matrix)
    # Split out blue, green, and red channels
    b, g, r = cv2.split(warped_boat)

    # Merge channels with our clean mask acting as the Alpha (Transparency) layer
    final_rgba = cv2.merge([b, g, r, mask])

    # 5. Output transparent file
    cv2.imwrite(output_path, final_rgba)
    print(f"Success! Straightened, background-free profile saved as: {output_path}")

# Execute script with your specific layout images
# create_narrowboat_composite(starboard_path, port_path, bow_path, stern_path, output_name=result_path)

# create_mockup_grid()

# Run transformation
straighten_and_isolate_starboard(starboard_path, output_path=os.path.join(BASE_PATH, "starboard_isolated.png"))
