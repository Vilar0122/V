# 导入必要的库
import numpy as np
import joblib
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error
import matplotlib.pyplot as plt

# 生成示例数据（100个样本，1个特征）
np.random.seed(42)
X = 2 * np.random.rand(100, 1)  # 特征（0-2之间的随机值）
y = 4 + 3 * X + np.random.randn(100, 1)  # 目标值（带噪声的线性关系）

# 划分训练集和测试集（80%训练，20%测试）
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 创建并训练线性回归模型
model = LinearRegression()
model.fit(X_train, y_train)

joblib.dump(model, 'linear_regression_model1.joblib')

# 进行预测
y_pred = model.predict(X_test)

# 评估模型性能
mse = mean_squared_error(y_test, y_pred)
print(f"模型参数：截距 = {model.intercept_[0]:.2f}, 斜率 = {model.coef_[0][0]:.2f}")
print(f"均方误差(MSE) = {mse:.2f}")

x
