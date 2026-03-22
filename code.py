import cv2
import numpy as np
import matplotlib.pyplot as plt

# Define predefined Colours in BGR format
PREDEFINED_COLOURS = {
    "Red": ([0, 0, 150], [80, 80, 255]),
    "Blue": ([150, 0, 0], [255, 80, 80]),
    "Green": ([0, 150, 0], [80, 255, 80]),
    "Yellow": ([0, 180, 180], [100, 255, 255]),
    "Orange": ([0, 90, 200], [80, 170, 255]),
    "Violet": ([100, 0, 100], [255, 50, 255]),
    "Pink": ([150, 50, 150], [255, 150, 255]),
    "Brown": ([10, 40, 80], [50, 80, 150]),
    "Gold": ([0, 180, 200], [60, 220, 255]),
    "Gray": ([50, 50, 50], [180, 180, 180]),
    "Black": ([0, 0, 0], [50, 50, 50]),
    "White": ([200, 200, 200], [255, 255, 255])
}

def detect_Colours(image):
    """
    Detect the percentage of predefined Colours in the image.
    """
    total_pixels = image.shape[0] * image.shape[1]
    Colour_counts = {Colour: 0 for Colour in PREDEFINED_COLOURS}

    for Colour_name, (lower, upper) in PREDEFINED_COLOURS.items():
        lower_bound = np.array(lower, dtype="uint8")
        upper_bound = np.array(upper, dtype="uint8")
        mask = cv2.inRange(image, lower_bound, upper_bound)
        count = cv2.countNonZero(mask)
        Colour_counts[Colour_name] = count

    # Convert counts to percentages, filtering out near-zero values
    Colour_percentages = {Colour: (count / total_pixels) * 100 for Colour, count in Colour_counts.items() if count > 0}
    
    return Colour_percentages

def convert_Colour_format(bgr_Colour, mode="RGB"):
    """
    Convert BGR to other Colour spaces: RGB, BGR, GRB.
    """
    if mode == "RGB":
        return (bgr_Colour[2] / 255.0, bgr_Colour[1] / 255.0, bgr_Colour[0] / 255.0)
    elif mode == "BGR":
        return (bgr_Colour[0] / 255.0, bgr_Colour[1] / 255.0, bgr_Colour[2] / 255.0)
    elif mode == "GRB":
        return (bgr_Colour[1] / 255.0, bgr_Colour[0] / 255.0, bgr_Colour[2] / 255.0)

def show_pie_chart(Colour_percentages):
    """
    Display pie charts for RGB, BGR, and GRB Colour spaces.
    """
    Colour_modes = ["RGB", "BGR", "GRB"]
    
    if not Colour_percentages:  # No Colours detected
        print("No significant Colours detected.")
        return

    fig, axes = plt.subplots(1, 3, figsize=(15, 5))  # 3 Subplots for RGB, BGR, and GRB
    
    for i, mode in enumerate(Colour_modes):
        labels, sizes, Colours = [], [], []
        
        for Colour, percentage in Colour_percentages.items():
            if percentage > 1: 
                labels.append(Colour)
                sizes.append(percentage)
                bgr_Colour = np.array(PREDEFINED_COLOURS[Colour][1])
                Colours.append(convert_Colour_format(bgr_Colour, mode))

        if sizes:
            axes[i].pie(sizes, labels=labels, colors=Colours, autopct='%1.1f%%', startangle=140)
            axes[i].set_title(f"{mode} Colour Space")
        else:
            axes[i].set_title(f"{mode} Colour Space (No Colours Detected)")

    plt.show()

def main():
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Error: Could not open camera.")
        return

    try:
        while True:
            ret, frame = cap.read()
            if not ret:
                print("Error: Failed to capture frame.")
                break

            frame = cv2.flip(frame, 1)  
            cv2.putText(frame, "Press 's' to scan & analyze Colours", (10, 30),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
            cv2.putText(frame, "Press 'q' to quit", (10, 60),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

            cv2.imshow("Live Camera", frame)

            key = cv2.waitKey(1) & 0xFF
            if key == ord('s'):
                print("\nScanning image...")
                Colour_percentages = detect_Colours(frame)
                show_pie_chart(Colour_percentages)

            elif key == ord('q'):  # Press 'q' to exit
                break
    finally:
        cap.release()
        cv2.destroyAllWindows()

if __name__ == '__main__':
    main()
