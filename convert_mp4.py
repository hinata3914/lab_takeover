import cv2
import os

# 入力ファイル（変換したい動画）
input_path = "smoke.mov"   # 例: avi, mov, mkv など
# 出力ファイル
output_path = "output_smoke.mp4"

# 動画読み込み
cap = cv2.VideoCapture(input_path)

# 動画情報を取得
fps = cap.get(cv2.CAP_PROP_FPS)
width  = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

# 出力設定（MP4形式: codec = 'mp4v'）
fourcc = cv2.VideoWriter_fourcc(*'mp4v')
out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))

frame_count = 0
while True:
    ret, frame = cap.read()
    if not ret:
        break
    out.write(frame)
    frame_count += 1

cap.release()
out.release()

print(f"変換完了！ {frame_count} フレームを {output_path} に保存しました。")
