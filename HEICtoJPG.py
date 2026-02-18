import os
from PIL import Image
from pillow_heif import register_heif_opener

# ลงทะเบียนเครื่องมืออ่านไฟล์ HEIC เข้ากับ Pillow
register_heif_opener()

def convert_heic_to_jpg(source_folder, output_folder):
    # สร้างโฟลเดอร์ปลายทางถ้ายังไม่มี
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    for filename in os.listdir(source_folder):
        if filename.lower().endswith(".heic"):
            # กำหนดเส้นทางไฟล์
            heic_path = os.path.join(source_folder, filename)
            jpg_path = os.path.join(output_folder, filename.replace(".heic", ".jpg").replace(".HEIC", ".jpg"))

            print(f"กำลังแปลง: {filename}...")

            # เปิดและบันทึกใหม่เป็น JPG
            image = Image.open(heic_path)
            image.save(jpg_path, "JPEG", quality=90)  # quality 1-100 (แนะนำ 90 เพื่อความชัด)

    print("\nเสร็จเรียบร้อย! ไฟล์ทั้งหมดถูกเก็บไว้ที่:", output_folder)

# --- เรียกใช้งาน ---
source_dir = "input_photos"  # ชื่อโฟลเดอร์ที่มีไฟล์ HEIC
output_dir = "converted_jpgs" # ชื่อโฟลเดอร์ที่จะเก็บไฟล์ JPG

convert_heic_to_jpg(source_dir, output_dir)