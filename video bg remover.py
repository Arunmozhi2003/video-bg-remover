import cv2
import numpy as np
from rembg import remove
from PIL import Image
import os

def remove_video_background(input_path, output_video_path):
    cap = cv2.VideoCapture(input_path)

    if not cap.isOpened():
        print("❌ Cannot open input video")
        return

    fps = int(cap.get(cv2.CAP_PROP_FPS))
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter(output_video_path, fourcc, fps, (width, height))

    if not out.isOpened():
        print("❌ VideoWriter failed")
        return

    print(f"Processing {total_frames} frames...")

    frame_count = 0

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        frame_count += 1

        # BGR → RGB
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        pil_img = Image.fromarray(rgb)

        # Background removal
        output = remove(pil_img)
        rgba = np.array(output)

        # Alpha blending on white background
        alpha = rgba[:, :, 3] / 255.0
        foreground = rgba[:, :, :3]

        white_bg = np.ones_like(foreground) * 255
        blended = (foreground * alpha[..., None] +
                   white_bg * (1 - alpha[..., None])).astype(np.uint8)

        # RGB → BGR
        final_frame = cv2.cvtColor(blended, cv2.COLOR_RGB2BGR)

        out.write(final_frame)

        if frame_count % 30 == 0:
            print(f"{frame_count}/{total_frames}")

    cap.release()
    out.release()
    print("✅ Done")


# RUN
input_video = r"C:\Users\u\Downloads\Aruntest.mov"
output_video = r"C:\Users\u\Downloads\Aruntest_no_bg.mp4"

remove_video_background(input_video, output_video)
  