import cv2
import os

# 入力動画のパス
video_path = "output_smoke.mp4"
# 出力先ディレクトリ
output_dir = "frames_gray"
os.makedirs(output_dir, exist_ok=True)

# 動画を読み込む
cap = cv2.VideoCapture(video_path)

frame_count = 0
while True:
    ret, frame = cap.read()
    if not ret:
        break

    # グレースケール変換
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # 画像を保存
    filename = os.path.join(output_dir, f"frame_{frame_count:04d}.png")
    cv2.imwrite(filename, gray)

    frame_count += 1

cap.release()
print(f"{frame_count} 枚のフレームを保存しました。")
