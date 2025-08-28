import os
from PIL import Image

def image_to_pdf(image_path, output_path):
    img = Image.open(image_path)

   
    if img.mode in ("RGBA", "P"):
        img = img.convert("RGB")

   
    page_width, page_height = 595, 842
    margin = 5
    available_width = page_width - 2 * margin
    available_height = page_height - 2 * margin

    
    img.thumbnail((available_width, available_height), Image.Resampling.LANCZOS)

    
    pdf_page = Image.new("RGB", (page_width, page_height), "white")

   
    x = (page_width - img.width) // 2
    y = (page_height - img.height) // 2
    pdf_page.paste(img, (x, y))

    pdf_page.save(output_path, "PDF")

input_folder = "input-images"
output_folder = "output"
os.makedirs(output_folder, exist_ok=True)

image_files = [f for f in os.listdir(input_folder) if f.lower().endswith((".png", ".jpg", ".jpeg"))]


for i, image_file in enumerate(sorted(image_files), start=1):
    image_path = os.path.join(input_folder, image_file)
    output_path = os.path.join(output_folder, f"{i}.pdf")
    image_to_pdf(image_path, output_path)
    print(f"Converted {image_file} -> {i}.pdf")

print("✅ All images converted to numbered PDFs!")
