import cv2

# 画像を読み込む（例: 最初のフレームを指定）
img = cv2.imread('frames_gray/frame_0000.png', 0)

# クリック時に呼ばれる関数
def show_xy(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:  # 左クリックしたとき
        print(f"x={x}, y={y}, pixel_value={img[y, x]}")

# ウィンドウを「サイズ変更可能」に設定
cv2.namedWindow('image', cv2.WINDOW_NORMAL)

# 画面サイズに合わせて自動調整（オプション）
screen_res = (1280, 720)
scale_width = screen_res[0] / img.shape[1]
scale_height = screen_res[1] / img.shape[0]
scale = min(scale_width, scale_height)
window_width = int(img.shape[1] * scale)
window_height = int(img.shape[0] * scale)
cv2.resizeWindow('image', window_width, window_height)

# ウィンドウ表示
cv2.imshow('image', img)
cv2.setMouseCallback('image', show_xy)  # マウスイベント登録

cv2.waitKey(0)
cv2.destroyAllWindows()

