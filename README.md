# 🎨 Real-Time Colour Detection using OpenCV

A Python-based real-time colour detection system that captures live video from your webcam, identifies predefined colours in the frame, and visualizes their distribution using pie charts in multiple colour spaces (RGB, BGR, GRB).

---

## 📌 Features

* 📷 Live webcam feed using OpenCV
* 🎯 Detection of predefined colours (Red, Blue, Green, Yellow, etc.)
* 📊 Percentage-based colour analysis
* 🥧 Visualization using pie charts
* 🎨 Supports multiple colour formats:

  * RGB
  * BGR
  * GRB
* ⌨️ Interactive controls:

  * Press **'s'** to scan colours
  * Press **'q'** to quit

---

## 🧠 How It Works

1. Captures live frames from the webcam
2. Applies colour thresholding using predefined BGR ranges
3. Counts pixels matching each colour
4. Calculates percentage distribution
5. Displays results in pie charts

---

## 📂 Project Structure

```
📁 Colour-Detection
│── main.py          # Main application script
│── README.md        # Project documentation
```

---

## ⚙️ Requirements

Make sure you have Python installed (>=3.7 recommended)

Install required libraries:

```bash
pip install opencv-python numpy matplotlib
```

---

## 🚀 Usage

Run the script:

```bash
python main.py
```

### Controls:

* Press **`s`** → Scan and analyze colours
* Press **`q`** → Exit the application

---

## 🎨 Predefined Colours

The system detects the following colours:

* Red
* Blue
* Green
* Yellow
* Orange
* Violet
* Pink
* Brown
* Gold
* Gray
* Black
* White

---

## 📊 Output

After pressing **'s'**, the program displays:

* Pie chart of detected colours
* Representation in:

  * RGB Colour Space
  * BGR Colour Space
  * GRB Colour Space

---

## ⚠️ Notes

* Lighting conditions may affect detection accuracy
* Colour ranges are predefined and can be adjusted for better precision
* Works best with solid and well-lit colours

---

## 🔧 Future Improvements

* HSV colour space support (more accurate detection)
* Dynamic colour learning
* GUI-based interface
* Saving analysis results
* Support for image file input

---

## 🤝 Contributing

Contributions are welcome!

1. Fork the repository
2. Create your feature branch
3. Commit your changes
4. Push to the branch
5. Open a Pull Request

---

## 📜 License

This project is licensed under the MIT License.

---

## 🙌 Acknowledgements

* OpenCV for real-time computer vision
* Matplotlib for visualization
* NumPy for numerical operations

---

## 💡 Author

**Pavan Gopi Nadh Ganapathi**

Feel free to connect and contribute!

---
