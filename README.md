# ✍️ Signature Matching using Python

This project allows you to compare two signature images and determine their similarity using image processing techniques in Python. It uses a simple graphical interface to let users upload two images and returns a similarity percentage based on the **Structural Similarity Index (SSIM)**.

---

## 🚀 Features

* 📂 Upload two signature images via GUI
* 🔍 Automatic image preprocessing
* 📊 Displays similarity score using SSIM
* 🖼 Shows both images side-by-side
* 🧠 Simple and intuitive interface using **Tkinter**

---

## 🧠 How It Works

The core algorithm uses **SSIM (Structural Similarity Index)** from the `skimage` library. This compares luminance, contrast, and structure between the two grayscale images and gives a similarity score between 0 and 1.

---

## 📁 Project Structure

```
Signature-matching-using-python/
│
├── main.py                  # Entry point with GUI
├── signature_matcher.py     # Logic to compare signatures
├── requirements.txt         # Python dependencies
├── assets/
│   └── Signature.mp4        # Demo video of the app
└── README.md                # Documentation (you are here)
```

---

## 📦 Prerequisites

* Python >= 3.6
* OpenCV
* Scipy
* Scikit-image

Install them using:

```bash
pip install -r requirements.txt
```

---

## ▶️ How to Run

Clone the repository:

```bash
git clone https://github.com/cloudmonks-195/Signature-matching-using-python-.git
cd Signature-matching-using-python-
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

Run the app:

```bash
python main.py
```

Use the GUI to upload two signature images and view the similarity percentage.

---

## 📸 Preview

<!-- ![Preview](assets/Signature.gif) -->

[https://user-images.githubusercontent.com/51584907/140640842-b7cd3fe2-493a-469b-b121-5b9f02707bcf.mp4](https://user-images.githubusercontent.com/51584907/140640842-b7cd3fe2-493a-469b-b121-5b9f02707bcf.mp4)

---

## 🧪 Sample Output

* Image 1 and Image 2 loaded
* **SSIM Score: 87.43% Match**

> A popup will show the similarity score after processing.

---

## ✅ Use Cases

* Verifying scanned signature authenticity
* Automating basic document verification
* Personal or academic projects in pattern/image matching

---

## ⚠️ Limitations

* Sensitive to image noise, size, rotation, and background
* Not suitable for professional/legal-grade signature verification
* No deep learning or feature-point matching used

---

## 🔮 Future Enhancements

* Add rotation and scale invariance
* Integrate SIFT/ORB or deep learning (CNN/Siamese Net)
* Support batch processing of signatures
* Add result logging and thresholds for auto-verification

---

## 🧑‍💻 Author

Developed by **CloudMonks** 🚀

GitHub: [cloudmonks-195](https://github.com/cloudmonks-195)

---

## 🙋‍♂️ Please open an issue if:

* You have any suggestions to improve this project
* You noticed any problems or errors
