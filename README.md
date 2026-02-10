# 📱 QR Code Generator

![Python](https://img.shields.io/badge/Python-3.x-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

A robust and customizable Command Line Interface (CLI) tool for generating QR codes. Built with Python, this tool allows you to create QR codes for URLs, text, and more, with options to customize colors and output paths.

## 🚀 Features

-   **Simple CLI**: Easy-to-use command-line arguments.
-   **Customizable**: Change the fill color and background color of your QR codes.
-   **Error Handling**: graceful handling of invalid paths and inputs.
-   **Automated Directory Creation**: Automatically creates output directories if they don't exist.

## 🛠️ Prerequisites

-   Python 3.x installed on your system.

## 📦 Installation

1.  **Clone the repository:**

    ```bash
    git clone https://github.com/dev-sahil-bharti/gen-qr-code.git
    cd gen-qr-code
    ```

2.  **Install dependencies:**

    ```bash
    pip install -r requirements.txt
    ```

## 💻 Usage

Run the `main.py` script with the following arguments:

### Basic Usage

Generate a standard black-and-white QR code:

```bash
python main.py --url "https://github.com/dev-sahil-bharti"
```
*This will create a `qrcode.png` in the current directory.*

### Custom Output Path

Specify where to save the file:

```bash
python main.py --url "https://linkedin.com/in/sahil-bharti" --output "my_codes/linkedin.png"
```

### Custom Colors

Generate a QR code with custom colors (e.g., Blue on Yellow):

```bash
python main.py --url "https://google.com" --fill-color "blue" --back-color "yellow" --output "colorful_qr.png"
```

### Help

View all available options:

```bash
python main.py --help
```

## 📂 Project Structure

```
gen Qr/
├── main.py            # Main application logic
├── requirements.txt   # Project dependencies
└── README.md          # Project documentation
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1.  Fork the project
2.  Create your feature branch (`git checkout -b feature/AmazingFeature`)
3.  Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4.  Push to the branch (`git push origin feature/AmazingFeature`)
5.  Open a Pull Request

## 👤 Author

**Sahil Bharti**

-   GitHub: [@dev-sahil-bharti](https://github.com/dev-sahil-bharti)

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.
