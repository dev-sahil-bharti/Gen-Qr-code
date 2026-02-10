import qrcode
import argparse
import sys
import os

def generate_qr(url, output_path, fill_color="black", back_color="white"):
    """
    Generates a QR code for the given URL and saves it to the output path.
    """
    try:
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=10,
            border=4,
        )
        qr.add_data(url)
        qr.make(fit=True)

        img = qr.make_image(fill_color=fill_color, back_color=back_color)
        
        # Ensure the directory exists
        output_dir = os.path.dirname(output_path)
        if output_dir and not os.path.exists(output_dir):
            os.makedirs(output_dir)

        img.save(output_path)
        print(f"Success: QR code generated and saved to '{output_path}'")
    except Exception as e:
        print(f"Error: Failed to generate QR code. {e}", file=sys.stderr)
        sys.exit(1)

def main():
    parser = argparse.ArgumentParser(description="Generate a custom QR code.")
    parser.add_argument("--url", required=True, help="The URL or text to encode.")
    parser.add_argument("--output", default="qrcode.png", help="The output file path (default: qrcode.png).")
    parser.add_argument("--fill-color", default="black", help="The color of the QR code modules (default: black).")
    parser.add_argument("--back-color", default="white", help="The background color (default: white).")

    args = parser.parse_args()

    generate_qr(args.url, args.output, args.fill_color, args.back_color)

if __name__ == "__main__":
    main()