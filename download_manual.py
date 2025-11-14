import urllib.request
import ssl

# Bypass SSL verification for this download
ssl._create_default_https_context = ssl._create_unverified_context

url = "https://www.native-instruments.com/fileadmin/ni_media/downloads/manuals/maschine_276/MASCHINE_2.0_MK3_2.7.6_0518_Manual_English.pdf?srsltid=AfmBOooHycjM2wHfxqYX0YSgPtPGxmzU8lcUUBsQ4DsxlkUYf63K8IkT"
output_file = "MASCHINE_Manual.pdf"

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
}

req = urllib.request.Request(url, headers=headers)

try:
    print(f"Downloading from: {url}")
    with urllib.request.urlopen(req) as response:
        with open(output_file, 'wb') as out_file:
            out_file.write(response.read())
    print(f"Successfully downloaded to: {output_file}")
except Exception as e:
    print(f"Error: {e}")
