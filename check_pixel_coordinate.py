import cv2

# 画像を読み込む（例: 最初のフレームを指定）
img = cv2.imread('./tmp/0151.png', 0)

# クリック時に呼ばれる関数
def show_xy(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:  # 左クリックしたとき
        print(f"x={x}, y={y}, pixel_value={img[y, x]}")

# ウィンドウ表示
cv2.imshow('image', img)
cv2.setMouseCallback('image', show_xy)  # マウスイベント登録

cv2.waitKey(0)
cv2.destroyAllWindows()

