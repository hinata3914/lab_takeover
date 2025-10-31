import matplotlib.pyplot as plt
import numpy as np
import pywt
import cv2
import glob

#フォルダ内の画像ファイルの任意のピクセルの解像値を取得する
# x = np.arange(0, 350, 1)
# y = np.sin(2 * np.pi * 1 * x) * 2 + np.sin(2 * np.pi * 2 * x) * 2  + np.cos(2 * np.pi * 10 * x)   
gray = np.array([])
files = glob.glob('./tmp/*.png')
for tmp in files:
    img = cv2.imread(tmp,0)
    gray =np.append(gray,np.mean(img[0,0]) )

# image = np.array(Image.open('ronnbunn.jpg'))
# print(image.shape)

#スケール1～31の範囲でウェーブレット変換、ウェーブレット係数をcsvファイルに出力
widths = np.arange(1, 31)
cwtmatr, freqs = pywt.cwt(gray, widths, 'mexh')
np.savetxt('smoplu5-2.csv',cwtmatr,delimiter=',')
# np.savetxt('smofra3_resize-1.csv',gray,delimiter=',')
# print(cwtmatr)
# plt.imshow(cwtmatr, extent=[-1, 1, 1, 31], cmap='PRGn', aspect='auto',
            # vmax=abs(cwtmatr).max(), vmin=-abs(cwtmatr).max())  

#ウェーブレット係数の分配関数を計算、一般化次元を計算しグラフにプロットする、結果は出るが要改善
q = np.array([0,2,3,4,5,6])
tau = np.array([])
Zq = np.array([])
for j in range(-6,7):
    for i in range(0,30):
        cwtct = cwtmatr[i,1:1800]
        sqsum = np.sum(cwtct ** j)
        Zq = np.append(Zq,sqsum)
    # print(Zq)
    logx = np.log(widths)
    logy = np.log(Zq)
    linear = np.polyfit(logx,logy,1)/(j-1)
    # q = np.append(q,j)
    tau = np.append(tau,linear[0])
    # if math.isnan(tau):
    #     q.remove(j)
    Zq = np.array([])
tau = tau[~np.isnan(tau)]
fig = plt.figure()
print(len(tau))
print(len(q))
ax = fig.add_subplot(1,1,1)
ax.scatter(q,tau)
plt.show()
a = np.polyfit(q,tau,1)
print(a)
print(np.corrcoef(q,tau))

#q=2のときの一般化次元を計算(相関次元、近似曲線を累乗近似にする)
q = 2
Zq = np.array([])
for i in range(0,30):
    sqsum = np.sum(cwtmatr ** q)
    Zq = np.append(Zq,sqsum)
fig = plt.figure()
ax = fig.add_subplot(1,1,1)
ax.scatter(widths,Zq)
plt.show()
a = np.polyfit(widths,Zq,1)
print(a)
print(np.corrcoef(widths,Zq))
