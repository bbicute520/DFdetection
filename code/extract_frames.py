# file này của tôi tự làm để trích xuất ảnh từ video không đụng vào 
import cv2
import os
import csv
#  Đường dẫn gốc đến dataset
base_dir = r"D:\GITHUB\myProject\DFdetection\data\prepare"

#  Các tập dữ liệu (train, val, test)
splits = ["train", "val", "test"]

#  Hai loại video (real và fake)
categories = ["real", "fake"]

#  Thư mục đầu ra (nơi lưu ảnh frame)
output_root = r"D:\GITHUB\myProject\DFdetection\data\dataset"

#  Số lượng frame cần lấy từ mỗi video
num_frames = 10

# Tạo thư mục đích nếu chưa có
os.makedirs(output_root, exist_ok=True)

# 🧠 Vòng lặp chính
for split in splits:
    for category in categories:
        input_dir = os.path.join(base_dir, split, category)
        output_dir = os.path.join(output_root, split, category)
        os.makedirs(output_dir, exist_ok=True)

        if not os.path.exists(input_dir):
            print(f"Không tìm thấy thư mục: {input_dir}")
            continue

        # Lặp qua từng video trong thư mục
        for filename in os.listdir(input_dir):
            if not filename.lower().endswith(".mp4"):
                continue

            video_path = os.path.join(input_dir, filename)
            cap = cv2.VideoCapture(video_path)
            total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

            if total_frames <= 0:
                print(f"Không đọc được video: {filename}")
                continue

            step = max(total_frames // num_frames, 1)
             
            for i in range(num_frames):
                frame_id = i * step
                cap.set(cv2.CAP_PROP_POS_FRAMES, frame_id)
                success, frame = cap.read()
                if not success:
                    break

                # Lưu frame dưới dạng ảnh .jpg
                frame_name = f"{os.path.splitext(filename)[0]}_frame{i+1}.jpg"
                frame_path = os.path.join(output_dir, frame_name)
                cv2.imwrite(frame_path, frame)

            cap.release()
            print(f"✅ Done: {split}/{category}/{filename}")

print("\n🎉 Hoàn tất trích xuất frame! Ảnh được lưu trong:", output_root)


# File CSV để lưu đường dẫn ảnh và nhãn
csv_path = os.path.join(output_root, "labels.csv")

# Mở file CSV để ghi
with open(csv_path, mode='w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(["file_path", "label", "source_dataset"])  # tiêu đề cột

    for split in splits:
        for category in categories:
            img_dir = os.path.join(output_root, split, category)
            
            # Nếu thư mục ảnh tồn tại
            if not os.path.exists(img_dir):
                continue

            for img_name in os.listdir(img_dir):
                if img_name.lower().endswith(".jpg"):
                    # Đường dẫn tương đối giống ví dụ
                    img_path = os.path.join("dataset", split, category, img_name)
                    writer.writerow([img_path, category])

print(f"\n✅ Đã tạo file nhãn CSV tại: {csv_path}")