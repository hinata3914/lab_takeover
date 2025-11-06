import matplotlib.pyplot as plt
import numpy as np
import pywt
import cv2
import glob

# ======== 設定部分 ========
# 1. 解析する画像フォルダ
folder = './frames_gray/*.png'

# 2. 計算したいピクセル位置(y,xの順)（煙が多く入る位置を指定）
target_pixel = (1200, 723)  # ←ユーザーがここを変更する

# 3. 出力ファイル名
output_csv = 'frames_gray_wavelet.csv'

# ===========================

# --- グレースケール画像から指定ピクセルの時系列を取得 ---
gray_series = []
files = sorted(glob.glob(folder))
if not files:
    raise FileNotFoundError(f"{folder} に画像が見つかりません")

for tmp in files:
    img = cv2.imread(tmp, 0)
    if img is None:
        print(f"読み込み失敗: {tmp}")
        continue
    h, w = img.shape
    y, x = target_pixel
    if y >= h or x >= w:
        raise ValueError(f"指定ピクセル {target_pixel} が画像サイズ {img.shape} の範囲外です。")
    gray_series.append(img[y, x])

gray = np.array(gray_series)
print(f"画像数: {len(gray)} フレーム, ピクセル時系列の例: {gray[:5]}")

# --- ウェーブレット変換 ---
widths = np.arange(1, 31)
cwtmatr, freqs = pywt.cwt(gray, widths, 'mexh')

# --- CSV保存 ---
np.savetxt(output_csv, cwtmatr, delimiter=',')
print(f"ウェーブレット係数を '{output_csv}' に保存しました。")

# --- 各行の二乗和 (仕様書ステップ5に相当) ---
sum_sq = np.sum(cwtmatr ** 2, axis=1)

# --- 両対数プロット (仕様書ステップ6) ---
plt.figure()
plt.scatter(widths, sum_sq)
plt.xscale('log')
plt.yscale('log')
plt.xlabel('Scale (width)')
plt.ylabel('Sum of squares')
plt.title('Correlation Dimension (q=2)')
plt.show()

# --- 累乗近似（仕様書ステップ7：相関次元の算出） ---
logx = np.log(widths)
logy = np.log(sum_sq)
valid = np.isfinite(logx) & np.isfinite(logy)
coef = np.polyfit(logx[valid], logy[valid], 1)
corr = np.corrcoef(logx[valid], logy[valid])[0, 1]

print(f"相関次元 D2 ≈ {coef[0]:.4f}")
print(f"相関係数 r = {corr:.4f}")

# --- 一般化次元の算出部分（仕様書後半） ---
q_values = np.array([-5, -2, 0, 2, 3, 4, 5, 6])
tau = []

for q in q_values:
    if q == 1:
        continue
    Zq = np.sum(np.abs(cwtmatr) ** q, axis=1)
    valid = (Zq > 0) & np.isfinite(Zq)
    logx = np.log(widths[valid])
    logy = np.log(Zq[valid])
    if len(logx) > 2:
        slope, _ = np.polyfit(logx, logy, 1)
        tau.append(slope / (q - 1))
    else:
        tau.append(np.nan)

# --- τ(q)プロット ---
plt.figure()
plt.scatter(q_values, tau)
plt.xlabel("q")
plt.ylabel("τ(q)")
plt.title("Generalized Dimension Spectrum")
plt.show()
