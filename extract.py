import os
import email
import argparse
from email import policy
from email.parser import BytesParser

def extract_attachments(eml_path):
    # Make sure file exists
    if not os.path.isfile(eml_path):
        print(f"[!] File not found: {eml_path}")
        return

    # Get base filename and construct output folder
    base_name = os.path.basename(eml_path)
    name_only = os.path.splitext(base_name)[0]
    output_folder = f"{name_only}_extracted"
    os.makedirs(output_folder, exist_ok=True)

    # Read and parse the email file
    with open(eml_path, 'rb') as f:
        msg = BytesParser(policy=policy.default).parse(f)

    # Extract attachments
    count = 0
    for part in msg.walk():
        if part.get_content_disposition() == 'attachment':
            filename = part.get_filename()
            if filename:
                filepath = os.path.join(output_folder, filename)
                with open(filepath, 'wb') as out:
                    out.write(part.get_payload(decode=True))
                print(f"[+] Saved: {filepath}")
                count += 1

    if count == 0:
        print("[!] No attachments found.")
    else:
        print(f"[✓] Extracted {count} file(s) to: {output_folder}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Extract attachments from an .eml file.")
    parser.add_argument("eml_file", nargs='?', help="Path to the .eml file")

    args = parser.parse_args()

    if args.eml_file:
        extract_attachments(args.eml_file)
    else:
        try:
            eml_input = input("Enter the path to the .eml file: ").strip()
            extract_attachments(eml_input)
        except KeyboardInterrupt:
            print("\n[!] Cancelled by user.")
